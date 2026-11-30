from functools import cache
from os import getenv
from pathlib import Path
from threading import Lock
from typing import Literal

from dotenv import load_dotenv
from groq import APIConnectionError, APIError, APIStatusError, APITimeoutError, Groq

GROQ_MODEL = "openai/gpt-oss-120b"
_client_lock = Lock()

type GroqFailure = Literal[
    "timeout",
    "connection_error",
    "rate_limited",
    "authentication_error",
    "model_unavailable",
    "invalid_json",
    "api_error",
]


class GroqConfigurationError(ValueError):
    pass


def _key() -> str:
    load_dotenv(Path(".env"), override=False)
    key = getenv("GROQ_API_KEY", "").strip()
    if not key or key in {"YOUR_KEY", "YOUR_GROQ_API_KEY"}:
        raise GroqConfigurationError(
            "Configure GROQ_API_KEY in .env or the environment before using Groq."
        )
    if getenv("GROQ_MODEL", GROQ_MODEL) != GROQ_MODEL:
        raise GroqConfigurationError(
            f"Set GROQ_MODEL to {GROQ_MODEL}. Changing models requires approval."
        )
    return key


def groq_configured() -> bool:
    try:
        _key()
    except GroqConfigurationError:
        return False
    return True


@cache
def _client() -> Groq:
    return Groq(api_key=_key(), base_url="https://api.groq.com", timeout=10.0, max_retries=0)


def get_groq_client() -> Groq:
    with _client_lock:
        return _client()


def failure_reason(error: APIError) -> GroqFailure:
    if isinstance(error, APITimeoutError):
        return "timeout"
    if isinstance(error, APIConnectionError):
        return "connection_error"
    if not isinstance(error, APIStatusError):
        return "api_error"
    body = error.body
    details = body.get("error", body) if isinstance(body, dict) else None
    code = details.get("code") if isinstance(details, dict) else None
    if error.status_code == 429:
        return "rate_limited"
    if error.status_code in {401, 403}:
        return "authentication_error"
    if error.status_code in {404, 503} or code in (
        "model_not_found",
        "model_decommissioned",
        "model_unavailable",
    ):
        return "model_unavailable"
    if error.status_code == 408:
        return "timeout"
    if code == "json_validate_failed":
        return "invalid_json"
    return "api_error"
