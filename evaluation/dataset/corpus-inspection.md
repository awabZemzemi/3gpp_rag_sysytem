# Phase 8.1 corpus inspection and draft evaluation dataset

The corpus contains 6,020 chunks from **TS 23.501 V18.12.0** and **TS 24.501 V18.14.0**, both Release 18. The [draft dataset](questions-draft.json) contains 33 English questions. Its references are proposed relevance judgments for review.

## Sources inspected

| Edition | Source Word document | Processed exports |
| --- | --- | --- |
| TS 23.501 V18.12.0 | `data/raw/23501-ic0.docx` | `data/processed/ts-23.501-r18-v18.12.0-{sections,chunks}.json` |
| TS 24.501 V18.14.0 | `data/raw/24501-ie0.docx` | `data/processed/ts-24.501-r18-v18.14.0-{sections,chunks}.json` |

Both original DOCX files were reparsed and chunked in memory. Every generated section and chunk matched its saved export. All exported records validated against the existing Pydantic models. Chunk metadata was joined to the section export by edition, printed section number, and section occurrence. The draft records SHA-256 hashes for both chunk exports.

The parser reads the main Word document body, takes clause numbers from headings, and preserves ordered paragraphs and table blocks. It excludes the table of contents and separate page headers and footers. Chunking uses a 1,800-character target and 200-character prose overlap. It preserves section boundaries and splits tables between rows where possible. Tables are serialized as pipe-delimited rows in chunks. The section export retains table cells, row and column positions, spans, and nested blocks.

The existing six-question retrieval comparison, labeled routing questions and comparison, and four-question answer check were inspected for scope and overlap. They are separate from this draft. The draft labels are based on direct textual evidence. This phase ran no model inference or performance benchmark.

## Inventory

A **section occurrence** is one exported heading, including an unnumbered heading or a repeated printed label with its own occurrence. Counts of numbered labels below exclude the Foreword.

| Measure | TS 23.501 | TS 24.501 |
| --- | ---: | ---: |
| Exported chunks | 2,033 | 3,987 |
| Exported section occurrences | 1,081 | 1,373 |
| Distinct numbered or annex labels in section export | 1,080 | 1,371 |
| Section occurrences with chunks | 862 | 1,127 |
| Distinct numbered or annex labels with chunks | 861 | 1,125 |
| Top-level numbered clauses | 8 | 10 |
| Top-level annexes | 18 | 6 |
| All top-level headings, including Foreword | 27 | 17 |
| Longest heading hierarchy depth | 6 | 7 |
| Top-level body tables | 55 | 542 |
| Nested tables | 0 | 10 |
| Chunks containing a pipe-delimited table row | 269 | 976 |
| Minimum / median / maximum characters per chunk | 46 / 1,530 / 5,144 | 5 / 1,394 / 14,059 |
| Mean characters per chunk | 1,286.1 | 1,069.4 |

### Distribution by top-level heading

Each cell shows section occurrences / chunks under the indicated heading, including its descendants.

| Heading | TS 23.501 | TS 24.501 |
| --- | ---: | ---: |
| Foreword | 1 / 1 | 1 / 1 |
| 1 | 1 / 1 | 1 / 2 |
| 2 | 1 / 12 | 1 / 8 |
| 3 | 3 / 23 | 3 / 30 |
| 4 | 71 / 81 | 129 / 299 |
| 5 | 771 / 1,354 | 288 / 1,112 |
| 6 | 99 / 176 | 147 / 559 |
| 7 | 40 / 74 | 28 / 24 |
| 8 | 25 / 22 | 489 / 496 |
| 9 | — | 210 / 1,012 |
| 10 | — | 5 / 24 |
| Annex A | 1 / 1 | 5 / 9 |
| Annex B | 1 / 1 | 3 / 6 |
| Annex C | 1 / 1 | 3 / 13 |
| Annex D | 10 / 15 | 58 / 118 |
| Annex E | 2 / 3 | 1 / 0 |
| Annex F | 1 / 5 | 1 / 274 |
| Annex G | 11 / 12 | — |
| Annex H | 5 / 6 | — |
| Annex I | 2 / 3 | — |
| Annex J | 1 / 3 | — |
| Annex K | 11 / 34 | — |
| Annex L | 1 / 1 | — |
| Annex M | 3 / 10 | — |
| Annex N | 10 / 11 | — |
| Annex O | 4 / 10 | — |
| Annex P | 3 / 3 | — |
| Annex Q | 1 / 2 | — |
| Annex R | 1 / 168 | — |
| **Total** | **1,081 / 2,033** | **1,373 / 3,987** |

### Distribution by section size

| Chunks in a section occurrence | TS 23.501 occurrences | TS 24.501 occurrences |
| --- | ---: | ---: |
| 0 | 219 | 246 |
| 1 | 454 | 678 |
| 2 | 193 | 114 |
| 3–5 | 171 | 202 |
| 6–10 | 32 | 68 |
| 11–20 | 9 | 38 |
| 21–50 | 2 | 22 |
| 51 or more | 1 | 5 |

The largest single section in each edition is its change history, with 168 chunks in TS 23.501 Annex R and 274 in TS 24.501 Annex F. Outside change history, the largest sections are TS 23.501 §5.6.7.1, *General* under application influence on traffic routing (23 chunks), and TS 24.501 §5.5.1.3.4, *Mobility and periodic registration update accepted by the network* (102 chunks). The zero-chunk occurrences have no body blocks. They include structural headings and empty or void clauses.

### Qdrant coverage

The `3gpp_5g_chunks` collection reported green status and a single unnamed 1,024-dimensional cosine vector. Exact payload-filtered counts were 2,033 for TS 23.501 V18.12.0 Release 18 and 3,987 for TS 24.501 V18.14.0 Release 18. The exact unfiltered count was 6,020.

A read-only scroll of IDs and selected payload metadata matched all 6,020 exported chunk IDs, their deterministic point IDs, and their specification, release, version, printed section number, and section occurrence. There were no missing or unexpected IDs. Qdrant separately reported six segments, an optimizer `indexing_threshold` value of 10,000, and `indexed_vectors_count` of zero. Corpus coverage here is based on the exact point and payload checks.

## Metadata quality and missing data

| Check | TS 23.501 | TS 24.501 |
| --- | ---: | ---: |
| Missing or blank chunk IDs | 0 | 0 |
| Duplicate chunk IDs | 0 | 0 |
| Missing or blank section titles in either export | 0 | 0 |
| Chunks with a null section number | 1 | 1 |
| Chunks without a corresponding section occurrence | 0 | 0 |
| Chunk versus section edition/title metadata mismatches | 0 | 0 |
| Section occurrences with gaps in chunk indices | 0 | 0 |
| Empty or whitespace-only chunks | 0 | 0 |
| Unusually short chunks, fewer than 80 characters | 44 | 328 |
| Chunks above the 1,800-character target | 6 | 14 |
| Chunks above 3,000 characters | 2 | 5 |
| Exact repeated chunk text beyond the first copy within the edition | 0 | 81 |
| Single-line figure-caption chunks, detected by a `Figure` prefix | 0 | 296 |

- Both null section numbers are the unnumbered **Foreword**. The printed clause labels and chunk IDs otherwise resolve to their actual section occurrences.
- The TS 24.501 DOCX prints **8.2.6.35** twice. Occurrence 1 is *Paging restriction* and occurrence 2 is *Service-level-AA container*. The exports retain both. A rating keyed only by clause number would conflate them.
- The same DOCX places a heading printed **8.6.27.1** under §8.2.27 (*Security mode reject*). Its body points to Table 8.2.27.1.1. The parser preserves the printed number, so the derived parent 8.6.27 has no corresponding heading. This draft avoids that ambiguous clause.
- Short text can be substantive, such as `No PDU session exists.` in `ts-24.501-r18-v18.14.0-6.1.3.2.2-s1-c0001`. It can also be a caption, lead-in, or placeholder. The shortest TS 24.501 chunk contains `Void.`. The 81 repeated TS 24.501 texts occur in 54 groups, including repeated information-element instructions. The distinct chunk IDs preserve their separate clause contexts.
- Every chunk above 1,800 characters in these exports contains a table row. The longest TS 23.501 chunk is `ts-23.501-r18-v18.12.0-K.1-s1-c0013` (5,144 characters). The longest TS 24.501 chunk is the QoS-rules table `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0010` (14,059). With the C05 question and citation metadata, this NAS chunk takes 3,931 tokens by itself. The current 2,400-token default excludes it during context construction.
- Embedded figure graphics, Word formatting, and page-level locations are outside these text exports. Captions and layout tables can still appear. Draft references use clauses and chunk IDs as source locators.

## Topic and section coverage

The references below use printed section number and one-based chunk index, such as **§4.2.7 c0001**. Each pointer in these tables is occurrence 1 in the specified edition. The draft gives full chunk IDs and exact excerpts for all question annotations.

| TS 23.501 topic | Verified source chunks and evidence |
| --- | --- |
| 5G system architecture and reference points | §4.2.3 c0001 describes service-based control-plane and non-roaming reference point views. §4.2.7 c0001 describes the endpoints for N1, N2, N3, N4, N6, and N9. |
| Network functions and responsibilities | §6.2.1 c0001 gives AMF control-plane termination and management functions. §6.2.2 c0001 gives SMF session management and IP allocation. §6.2.3 c0001 gives UPF mobility anchoring and packet forwarding. |
| Registration architecture | §5.3.2.2.1 c0001 defines the RM states used in the UE and AMF. §5.3.2.3 c0001 describes allocating the TAI list over 3GPP access. |
| Mobility and reachability | §5.3.3.2.2 c0001 describes the lack of an N1 connection in CM-IDLE and the paging response context. §5.3.4.1.1 c0006 gives the Allowed and Non-Allowed Area rules. |
| PDU sessions and connectivity | §5.6.1 c0001 provides DNN selection when the UE omits it. §5.6.1 c0003 lists PDU session types. §5.6.9.2.3 c0001 describes continuity during an SSC mode 3 anchor change. |
| QoS and traffic forwarding | §5.7.1.1 c0001 defines QFI and the forwarding treatment of packets with the same QFI. §5.7.3.4 c0001 gives the endpoints for Packet Delay Budget. |
| Network slicing | §5.15.2.1 c0001 defines SST and optional SD. §5.15.2.2 c0002 contains standardized SST values. §5.15.5.2.1 c0015 covers availability of the Allowed NSSAI across the chosen Registration Area. |
| ATSSS and local data networks | §5.32.1 c0001 supports simultaneous use of 3GPP and non-3GPP access. §5.6.5 c0001 defines the LADN service area. |

| TS 24.501 topic | Verified source chunks and evidence |
| --- | --- |
| 5GMM and UE–AMF signaling | §1 c0001 gives the mobility management protocol scope and endpoints. §8.2.6.1 c0001 defines the direction of REGISTRATION REQUEST. §8.2.16.1 c0001 describes the purpose of SERVICE REQUEST. |
| 5GSM and UE–SMF signaling | §1 c0001 gives the session management protocol scope and endpoints. §6.4.2.1 c0001 gives UE-requested modification purposes. §8.3.14.1 c0001 and §8.3.16.1 c0001 define RELEASE COMMAND and STATUS. |
| Registration procedures | §5.5.1.2.2 c0001 covers initiation. §5.5.1.2.4 c0001 covers the AMF’s acceptance message. §8.2.7.1 c0002 gives optional IEs in REGISTRATION ACCEPT. |
| Message types and information elements | §9.2 c0001 specifies the EPD location and protected-header value. §9.11.3.7 c0004 gives registration type codes. §8.2.10.1 c0002 lists UL NAS TRANSPORT IEs. |
| NAS security and identity | §8.2.25.1 c0002 identifies the Selected NAS security algorithms IE. §5.4.3.3 c0001 describes the UE’s identity response. |
| Timers | §10.2 c0002 contains the T3510 start, value, and stop events. §10.3 c0002 contains the T3580 row for PDU session establishment. |
| Cause codes | §A.3 c0001 defines 5GMM cause #22 (congestion). §B.1 c0004 defines 5GSM cause #70 (missing or unknown DNN in a slice). |

### Representative corpus content

| Source pointer | Excerpt or table row |
| --- | --- |
| `ts-23.501-r18-v18.12.0-4.2.7-s1-c0001` | “Reference point between the SMF and the UPF.” The line is labeled N4. |
| `ts-23.501-r18-v18.12.0-5.15.2.2-s1-c0002` | The standardized SST table gives URLLC value `2`. |
| `ts-24.501-r18-v18.14.0-8.2.6.1-s1-c0001` | “The REGISTRATION REQUEST message is sent by the UE to the AMF.” |
| `ts-24.501-r18-v18.14.0-10.2-s1-c0002` | The T3510 table row gives `15s` as its normal value and identifies transmission of REGISTRATION REQUEST as the start event. The same row gives separate WB-N1/CE and satellite values. |

### Where the two specifications complement each other

Each transversal question asks for an architectural fact and a distinct NAS fact. This distinction matters where the architecture already names a NAS message. Candidates C05 and C06 ask for exact protocol encoding to make the TS 24.501 evidence necessary.

| Draft ID and topic | TS 23.501 contribution | TS 24.501 contribution |
| --- | --- | --- |
| C01 AMF and initial registration | §6.2.1 c0001 places the AMF at N1 and N2. | §5.5.1.2.2 c0001 gives the initiating NAS message. |
| C02 NAS security | §6.2.1 c0001 assigns ciphering, integrity protection, and the security anchor to the AMF. | §8.2.25.1 c0002 identifies the mandatory selected algorithms field. |
| C03 network slices | §5.15.5.2.1 c0015 gives the Tracking Area coverage rule for Allowed NSSAI. | §8.2.7.1 c0002 gives the optional field and IEI in REGISTRATION ACCEPT. |
| C04 DNN selection | §5.6.1 c0001 gives the subscribed-default and local-fallback rule. | §8.2.10.1 c0002 gives the UL NAS TRANSPORT DNN field and IEI. |
| C05 QoS Flow | §5.7.1.1 c0001 defines how equal QFIs affect forwarding. | §9.11.4.13 c0010 locates QFI within the NAS QoS rule. |
| C06 multi-access | §5.32.1 c0001 describes simultaneous access types. | §6.4.1.2 c0010 names the request type and §9.11.3.47 c0004 gives its bit value. |
| C07 connection state and Service Request | §5.3.3.2.2 c0001 describes N1 before a paging response in CM-IDLE. | §8.2.16.1 c0002 identifies the mandatory 5G-S-TMSI. |
| C08 subscriber identity | §5.9.2a c0001 gives the SUCI/SUPI relationship. §6.2.7 c0001 describes UDM de-concealment support. | §5.4.3.3 c0001 gives the response with a fresh SUCI when T3519 is inactive. |
| C09 local data network | §5.6.5 c0001 defines a service area as a set of Tracking Areas. | §8.2.19.1 c0002 gives the optional CONFIGURATION UPDATE COMMAND field and IEI. |
| C10 anchor continuity | §5.6.9.2.3 c0001 gives the new/old anchor connectivity order. | §9.11.4.16 c0004 gives the SSC mode 3 code. |

## Draft structure and manual review

| Category | IDs | Count |
| --- | --- | ---: |
| Simple TS 23.501 | A01–A10 | 10 |
| Simple TS 24.501 | B01–B10 | 10 |
| Transversal | C01–C10 | 10 |
| Outside the corpus | D01–D03 | 3 |

Each answerable record has a concise reference answer, supporting excerpts, and edition and section metadata for each cited chunk. References are provisional and non-exhaustive. All 43 references and 65 verbatim excerpts were checked against the saved chunks. Supporting excerpt strings preserve the whitespace and escaped cell line breaks in the processed text.

All records are pending review. The following 14 have focused review notes in the JSON.

| IDs | What to verify |
| --- | --- |
| A06 | Keep the tracking-area conclusion within the scope of Service Area Restrictions. |
| B01, B08 | Check normal versus special timer values and review the registration type table’s bit order. |
| C03, C04 | Confirm registration-area scope, optional IE presence, and S-NSSAI-specific DNN selection. |
| C05, C06, C10 | Check bit positions, bit order, and qualifying table notes. C05’s NAS evidence requires a larger context budget or a reviewer-approved alternate reference. |
| C07, C08, C09 | Preserve the applicable paging, T3519, and LADN conditions. |
| D01–D03 | Confirm absence and the exact expected refusal. D01 and D02 require lab-specific records. D03 asks for an ASN.1 definition from a different specification. TS 23.501 mentions Initial UE Message in seven chunks, but the name matches do not supply the definition. |

For all three outside-the-corpus questions, the expected refusal is exactly **“I could not find this information in the documents”**. Their reasons and text checks are stored in the JSON. The draft remains open for review before benchmark use.
