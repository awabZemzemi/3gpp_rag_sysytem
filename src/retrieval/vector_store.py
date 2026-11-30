from collections.abc import Sequence
from dataclasses import dataclass
from uuid import NAMESPACE_URL, uuid5

from qdrant_client import QdrantClient, models
from qdrant_client.http.exceptions import UnexpectedResponse

from src.ingestion.schemas import Chunk

from .embeddings import EMBEDDING_SIGNATURE, embed, embedding_fingerprint, embedding_text

POINT_NAMESPACE = uuid5(NAMESPACE_URL, "urn:5g-rag:chunk")


@dataclass
class IndexStats:
    embedded: int = 0
    metadata_updated: int = 0
    unchanged: int = 0


def point_id(chunk_id: str) -> str:
    return str(uuid5(POINT_NAMESPACE, chunk_id))


def point_payload(chunk: Chunk, fingerprint: str) -> dict:
    return chunk.model_dump(mode="json") | {
        "embedding_signature": EMBEDDING_SIGNATURE,
        "embedding_fingerprint": fingerprint,
    }


def _point_filter(
    specification: str | None = None, release: int | None = None, version: str | None = None
) -> models.Filter:
    fields = {
        "embedding_signature": EMBEDDING_SIGNATURE,
        "specification_id": specification,
        "release": release,
        "version": version,
    }
    return models.Filter(
        must=[
            models.FieldCondition(key=key, match=models.MatchValue(value=value))
            for key, value in fields.items()
            if value is not None
        ]
    )


class CollectionConfigurationError(ValueError):
    pass


class VectorStore:
    def __init__(self, client: QdrantClient, collection: str, dimension: int) -> None:
        self.client = client
        self.collection = collection
        self.dimension = dimension

    def check_collection(self, *, create: bool = False) -> None:
        if not self.client.collection_exists(self.collection):
            if not create:
                raise CollectionConfigurationError(
                    f"Collection {self.collection!r} is missing. Run index first."
                )
            try:
                self.client.create_collection(
                    collection_name=self.collection,
                    vectors_config=models.VectorParams(
                        size=self.dimension, distance=models.Distance.COSINE
                    ),
                )
            except UnexpectedResponse as exc:
                if exc.status_code != 409 or not self.client.collection_exists(self.collection):
                    raise

        vectors = self.client.get_collection(self.collection).config.params.vectors
        if (
            not isinstance(vectors, models.VectorParams)
            or vectors.size != self.dimension
            or vectors.distance != models.Distance.COSINE
        ):
            raise CollectionConfigurationError(
                f"Collection {self.collection!r} requires a single unnamed cosine vector "
                f"of dimension {self.dimension}. Set QDRANT_COLLECTION to a compatible name."
            )

    def index(self, chunks: Sequence[Chunk], batch_size: int) -> IndexStats:
        stats = IndexStats()
        # Group inputs of similar length to reduce padding during embedding.
        chunks = sorted(chunks, key=lambda chunk: len(chunk.section_title) + len(chunk.text))
        for start in range(0, len(chunks), batch_size):
            batch = chunks[start : start + batch_size]
            ids = [point_id(chunk.chunk_id) for chunk in batch]
            stored = self.client.retrieve(
                collection_name=self.collection, ids=ids, with_payload=True, with_vectors=False
            )
            existing = {str(record.id): record.payload or {} for record in stored}
            pending = []
            inputs = []
            for chunk, identifier in zip(batch, ids, strict=True):
                text = embedding_text(chunk.section_title, chunk.text)
                fingerprint = embedding_fingerprint(text)
                payload = point_payload(chunk, fingerprint)
                old = existing.get(identifier, {})
                if (
                    old.get("embedding_signature") != EMBEDDING_SIGNATURE
                    or old.get("embedding_fingerprint") != fingerprint
                ):
                    pending.append((identifier, payload))
                    inputs.append((chunk.chunk_id, text))
                elif not payload.items() <= old.items():
                    self.client.set_payload(
                        collection_name=self.collection,
                        payload=payload,
                        points=[identifier],
                        wait=True,
                    )
                    stats.metadata_updated += 1
                else:
                    stats.unchanged += 1

            if inputs:
                vectors = embed(inputs, batch_size)
                self.client.upsert(
                    collection_name=self.collection,
                    points=[
                        models.PointStruct(id=identifier, vector=vector, payload=payload)
                        for (identifier, payload), vector in zip(pending, vectors, strict=True)
                    ],
                    wait=True,
                )
                stats.embedded += len(inputs)
        return stats

    def count(self, specification: str, release: int, version: str) -> int:
        return self.client.count(
            collection_name=self.collection,
            count_filter=_point_filter(specification, release, version),
            exact=True,
        ).count

    def search(self, question: str, top_k: int, specification: str | None = None) -> list[dict]:
        (query,) = embed([("Question", question)], batch_size=1)
        result = self.client.query_points(
            collection_name=self.collection,
            query=query,
            query_filter=_point_filter(specification),
            limit=top_k,
            with_payload=True,
            with_vectors=False,
        )
        return [
            Chunk.model_validate(point.payload).model_dump(mode="json") | {"score": point.score}
            for point in result.points
        ]
