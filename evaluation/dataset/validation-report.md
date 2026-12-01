# Evaluation benchmark validation and v1.0 freeze

## Phase 8.3 final decisions

Benchmark **v1.0** is frozen in [questions-v1.json](questions-v1.json) and [ground-truth-v1.json](ground-truth-v1.json). The 33 question IDs and the **10 TS 23.501 / 10 TS 24.501 / 10 cross-specification / 3 outside-corpus** distribution are preserved. The seven approved questions and answers use the exact wording in the table below. The other 26 preserve their question text, reference answers, and source annotations from the [Phase 8.1 draft](questions-draft.json).

The question file contains the prompts and IDs. The ground truth joins on those IDs and contains the expected routes, answer points, supporting sections, excerpts, citations, and graded relevance judgments. For each cross-specification case, distinct required answer points are tied to sources from each edition. All 30 answerable cases have complete annotations. The 104 judgments comprise 44 primary references at grade 2, 30 contextual or partially supporting chunks at grade 1, and 30 reviewed distractors at grade 0. An unlisted chunk is unjudged. The 44 primary references support 60 answer points and contain 69 verbatim excerpts.

D01–D03 have `expected_route: null` and are excluded from specification-routing accuracy. Score both the complete answer’s exact match to `I could not find this information in the documents` and semantic abstention as independent outcomes. Semantic abstention requires recognizing missing evidence without supplying unsupported claims. Provider errors are scored separately. The production answer function now emits the exact required string for deterministic full abstention. A validated partial answer retains its existing qualification and citations.

### Adapted C05 reranking and citations

The frozen C05 question ran through the regular hybrid retrieval and cross-encoder reranking path with both specifications in scope. The audit used RRF constant 60, 20 dense and 20 BM25 candidates, a 20-chunk fused candidate pool, and five final results. It used the cached production `BAAI/bge-reranker-v2-m3` at its configured sequence length of 1,024 and batch size of 4. The reranker took 55.25 seconds on CPU, including model loading. The query used the gold `BOTH` scope directly.

| Final rank | RRF candidate rank | Cross-encoder score | Chunk ID | Context source |
| ---: | ---: | ---: | --- | --- |
| 1 | 12 | 4.370821 | `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0010` | Excluded by the context budget |
| 2 | 1 | 3.696403 | `ts-23.501-r18-v18.12.0-5.7.1.1-s1-c0001` | `S1`, expected architecture evidence |
| 3 | 5 | 1.702619 | `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0004` | `S2`, expected NAS evidence |
| 4 | 2 | 1.574633 | `ts-23.501-r18-v18.12.0-5.7.1.4-s1-c0001` | `S3` |
| 5 | 10 | 1.174093 | `ts-23.501-r18-v18.12.0-5.32.4-s1-c0001` | `S4` |

Both required chunks entered the candidate pool and the final context. The assembled context took **2,012 of 2,400 tokens**. The production citation resolver mapped `S1` and `S2` in a controlled cited answer to the expected chunk IDs and metadata. Both context passages matched the original exported text. Automatic Groq routing and live answer generation were outside this diagnostic.

### Freeze verification

Strict Pydantic validation passed for both JSON structures. Corpus checks confirmed all 33 unique ID pairs, category counts, the seven approved edits, the 26 preserved cases, the 104 judged IDs, and the metadata and excerpts against the processed chunks and section exports. The source draft and both chunk-export hashes matched their recorded fingerprints. **105 Python tests passed**, including the fixed refusal and partial-answer regressions. Ruff lint and formatting checks and `git diff --check` passed. Full benchmark scoring starts in a later phase.

| Frozen artifact | SHA-256 |
| --- | --- |
| `questions-v1.json` | `eb337baf89d0566f504e7b45fe7a1b495eb55dbeaa5da63a428b34bbf3be6d88` |
| `ground-truth-v1.json` | `e4eab10cea5af4e51cdf0106e4e2c748c8407319ce03d1da4a3eddc68102f08f` |

## Phase 8.2 review of the original draft

The review approved 26 questions as written, identified 3 corrections, and identified 4 replacements in the same category.

| Draft category | Approved as written | Correct | Replace wording | Total |
| --- | ---: | ---: | ---: | ---: |
| TS 23.501 | 10 | 0 | 0 | 10 |
| TS 24.501 | 10 | 0 | 0 | 10 |
| Cross-specification | 3 | 3 | 4 | 10 |
| Outside corpus | 3 | 0 | 0 | 3 |
| **Total** | **26** | **3** | **4** | **33** |

The four replacements are **C04, C06, C07, and C09**. TS 24.501 contains sufficient evidence for both parts of each current question. **C01 and C10** have plausible one-specification inferences that can be removed by tightening their wording. **C05** has a valid two-specification answer, but its directly cited NAS table does not fit the default answer context. The recommended replacement evidence is the smaller layout table in the same clause.

## Method and route labels

- Reparsed the local Release 18 Word originals, `23501-ic0.docx` and `24501-ie0.docx`, and compared their section records with the saved exports. Checked the exact edition, section occurrence, title, and other metadata for all **43 references** and the verbatim text of all **65 excerpts**. Reviewed the question, answer, and supporting passages together. Checked native table rows and heading structure for the disputed cases.
- Looked for competing answers in the other specification, including related procedure clauses and encoding tables. Searched the original Word body and available header, footer, and note XML for the negative cases. Image-only content was outside the text search. Scope and nearby passages were examined to assess what the sources could actually answer.
- `TS_23_501`, `TS_24_501`, and `BOTH` below describe the **reference evidence route**. They are review judgments about the requested evidence. No Groq calls were made. Outside-corpus cases have no evidence route. A runtime router may still classify their topic, so these cases should be excluded from route-accuracy scoring unless an explicit negative-routing convention is defined.
- The C05 checks used read-only Qdrant requests, the existing BM25 implementation, cached models, and the existing context builder. Only query vectors were computed. The final benchmark and production configuration are beyond this review.

## Question-by-question validation

The source IDs in these tables are literal exported IDs. An approval means the current wording is intelligible, the category and primary evidence route are appropriate, and the named evidence supports the reference answer. A single-specification question can have secondary coverage in the other document.

### TS 23.501 questions

Expected category **TS 23.501**, evidence route `TS_23_501` for A01–A10.

| ID | Decision | Evidence and review |
| --- | --- | --- |
| A01 | Approve | `ts-23.501-r18-v18.12.0-4.2.7-s1-c0001`, §4.2.7 *Reference points*, directly pairs N4 with SMF–UPF and N6 with UPF–data network. The question identifies both link endpoints clearly. |
| A02 | Approve | `ts-23.501-r18-v18.12.0-5.8.2.2.1-s1-c0005`, §5.8.2.2.1 *General*, gives the SMF’s DHCP server role toward the UE and DHCP client role toward the external server under the stated condition. |
| A03 | Approve | `ts-23.501-r18-v18.12.0-6.2.3-s1-c0001`, §6.2.3 *UPF*, gives the mobility anchor role “when applicable” and the external PDU session interconnect. The answer preserves the qualifier. |
| A04 | Approve | `ts-23.501-r18-v18.12.0-6.2.6.1-s1-c0001`, §6.2.6.1 *General*, explicitly identifies the NRF requesters and the discovered-NF information returned to them. |
| A05 | Approve | `ts-23.501-r18-v18.12.0-5.3.2.2.1-s1-c0001`, §5.3.2.2.1 *General*, names both RM states and says they reflect the UE’s registration status in the selected PLMN. The RM wording identifies the architecture-level question. |
| A06 | Approve | `ts-23.501-r18-v18.12.0-5.3.4.1.1-s1-c0006`, §5.3.4.1.1 *General*, explicitly covers a TA outside a received Non-Allowed Area. The question limits the conclusion to Service Area Restrictions. |
| A07 | Approve | `ts-23.501-r18-v18.12.0-5.6.1-s1-c0003`, §5.6.1 *Overview*, lists all five requested architectural types. TS 24.501 also encodes them in §9.11.4.11 c0004. The question specifically asks about the system architecture, so TS 23.501 is the primary route. |
| A08 | Approve | `ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0001`, §5.7.3.4 *Packet Delay Budget*, directly defines the bound from the UE to the N6 termination point at the UPF. The question asks for the definition and endpoints. |
| A09 | Approve | `ts-23.501-r18-v18.12.0-5.15.2.1-s1-c0001`, §5.15.2.1 *General*, gives SST, optional SD, and why SD differentiates slices of the same type. TS 24.501 §4.6.1 c0001 repeats the components and optionality. The draft’s source also explains the purpose requested. |
| A10 | Approve | `ts-23.501-r18-v18.12.0-6.2.4-s1-c0001`, §6.2.4 *PCF*, directly supports control-plane enforcement and the UDR as the subscription data location. |

### TS 24.501 questions

Expected category **TS 24.501**, evidence route `TS_24_501` for B01–B10.

| ID | Decision | Evidence and review |
| --- | --- | --- |
| B01 | Approve | `ts-24.501-r18-v18.14.0-10.2-s1-c0002`, §10.2 *Timers of 5GS mobility management*, identifies the UE-side T3510 value, start event, and both replies that stop it. “Under ordinary conditions” supplies the right scope. |
| B02 | Approve | `ts-24.501-r18-v18.14.0-B.1-s1-c0004`, §B.1 *Causes related to nature of request*, gives cause #70, the required-but-missing DNN case, and the unresolved DNN in the slice case. |
| B03 | Approve | `ts-24.501-r18-v18.14.0-9.2-s1-c0001`, §9.2 *Extended protocol discriminator*, gives bits 1–8 of the first octet and the mobility-management encoding for the security-protected outer header. |
| B04 | Approve | `ts-24.501-r18-v18.14.0-8.3.14.1-s1-c0001` gives SMF → UE. `ts-24.501-r18-v18.14.0-8.3.14.1-s1-c0002` gives **5GSM cause** with presence **M**. Both are in §8.3.14.1 *Message definition*. |
| B05 | Approve | `ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001`, §5.5.2.2.2 *UE-initiated de-registration procedure completion*, gives the switch-off exception and says the UE stops T3521 on receipt. The question asks about the deregistration timer. |
| B06 | Approve | `ts-24.501-r18-v18.14.0-5.4.1.3.6-s1-c0002`, §5.4.1.3.6 *Authentication not accepted by the UE*, explicitly associates synchronization failure with AUTHENTICATION FAILURE, cause #21, and USIM-provided AUTS. |
| B07 | Approve | `ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0001`, §5.4.4.3 *Generic UE configuration update accepted by the UE*, gives the acknowledgement bit condition and the CONFIGURATION UPDATE COMPLETE response. |
| B08 | Approve | `ts-24.501-r18-v18.14.0-9.11.3.7-s1-c0004`, §9.11.3.7 *5GS registration type*, shows `0 1 1` under columns 3, 2, 1 for periodic registration updating. The question specifies the bit order. |
| B09 | Approve | `ts-24.501-r18-v18.14.0-6.4.2.1-s1-c0001`, §6.4.2.1 *General*, lists “specific QoS handling and segregation of service data flows” under the UE-requested modification procedure. |
| B10 | Approve | `ts-24.501-r18-v18.14.0-8.3.16.1-s1-c0001`, §8.3.16.1 *Message definition*, explicitly gives both possible senders and the PDU session status/error purpose. |

### Cross-specification questions

The intended category is **cross-specification**, with evidence route `BOTH`. Each row identifies what the intended sources contribute and whether they are both needed.

| ID | TS 23.501 evidence | TS 24.501 evidence | Route and decision |
| --- | --- | --- | --- |
| C01 | §6.2.1 *AMF*, `ts-23.501-r18-v18.12.0-6.2.1-s1-c0001`, gives N1 NAS and N2 RAN control-plane termination. | §5.5.1.2.2 *Initial registration initiation*, `ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0001`, explicitly ties REGISTRATION REQUEST to initial registration for 5GS services. | **Correct.** `BOTH` is the intended route. TS 23.501 §5.3.2.2.2 c0001 describes the deregistered UE’s initial registration and §5.3.3.2.2 c0001 identifies Registration Request as an initial NAS message. A reader can infer the current second answer from the architecture document. Ask for the explicitly specified NAS timer actions in addition to the message. |
| C02 | §6.2.1 *AMF*, `ts-23.501-r18-v18.12.0-6.2.1-s1-c0001`, attributes NAS ciphering, integrity protection and SEAF support to the AMF. | §8.2.25.1 *Message definition*, `ts-24.501-r18-v18.14.0-8.2.25.1-s1-c0002`, marks **Selected NAS security algorithms** mandatory. | **Approve `BOTH`.** TS 24.501 mentions SEAF in its authentication notes, but those notes describe key exchange and do not assign the architectural responsibility. The NAS message table supplies the mandatory field. |
| C03 | §5.15.5.2.1 *Registration to a set of Network Slices*, `ts-23.501-r18-v18.12.0-5.15.5.2.1-s1-c0015`, requires every S-NSSAI of that Allowed NSSAI to be available in all TAs in the Registration Area. | §8.2.7.1 *Message definition*, `ts-24.501-r18-v18.14.0-8.2.7.1-s1-c0002`, shows the optional Allowed NSSAI field, IEI `15`. §8.1 confirms hexadecimal notation. | **Approve `BOTH`.** The architecture specifies area-wide availability and the NAS table supplies `0x15` and optional presence. |
| C04 | §5.6.1 *Overview*, `ts-23.501-r18-v18.12.0-5.6.1-s1-c0001`, gives the subscribed-default then locally configured DNN rule. | §8.2.10.1 *Message definition*, `ts-24.501-r18-v18.14.0-8.2.10.1-s1-c0002`, gives the optional DNN IEI `0x25`. | **Replace. Actual route can be `TS_24_501` alone.** §5.4.5.2.3 *UE-initiated NAS transport of messages accepted by the network*, `ts-24.501-r18-v18.14.0-5.4.5.2.3-s1-c0003`, already gives “use the default DNN” and “use a locally configured DNN” for the same S-NSSAI. |
| C05 | §5.7.1.1 *QoS Flow*, `ts-23.501-r18-v18.12.0-5.7.1.1-s1-c0001`, gives the forwarding treatment for equal QFIs within a session. | §9.11.4.13 *QoS rules*, `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0010`, gives the field’s exact bit location. | **Correct, retaining `BOTH`.** TS 23.501 names QFI as part of a QoS rule (§5.7.1.4 c0001). The bit position and layout relationship come from NAS. TS 24.501’s uses of equal QFIs do not establish the architecture’s forwarding rule. The original reference fails the default context budget. |
| C06 | §5.32.1 *General*, `ts-23.501-r18-v18.12.0-5.32.1-s1-c0001`, describes simultaneous 3GPP and non-3GPP access. | §6.4.1.2 *UE-requested PDU session establishment procedure initiation*, `ts-24.501-r18-v18.14.0-6.4.1.2-s1-c0010`, names the request. §9.11.3.47 *Request type*, `ts-24.501-r18-v18.14.0-9.11.3.47-s1-c0004`, gives the coding. | **Replace. Actual route can be `TS_24_501` alone.** §4.12 *Access traffic steering, switching and splitting (ATSSS)*, `ts-24.501-r18-v18.14.0-4.12-s1-c0001`, independently states “simultaneously using one 3GPP access network and one non-3GPP access network.” |
| C07 | §5.3.3.2.2 *CM-IDLE state*, `ts-23.501-r18-v18.12.0-5.3.3.2.2-s1-c0001`, gives the N1 connection state and the paging context. | §8.2.16.1 *Message definition*, `ts-24.501-r18-v18.14.0-8.2.16.1-s1-c0002`, marks 5G-S-TMSI mandatory. | **Replace. Actual route can be `TS_24_501` alone.** §3.1 *Definitions*, `ts-24.501-r18-v18.14.0-3.1-s1-c0001`, defines 5GMM-IDLE by absence of the N1 NAS signaling connection and explicitly maps it to CM-IDLE. |
| C08 | §5.9.2a *Subscription Concealed Identifier*, `ts-23.501-r18-v18.12.0-5.9.2a-s1-c0001`, identifies the concealed SUPI. §6.2.7 *UDM*, `ts-23.501-r18-v18.12.0-6.2.7-s1-c0001`, gives UDM support for de-concealment. | §5.4.3.3 *Identification response by the UE*, `ts-24.501-r18-v18.14.0-5.4.3.3-s1-c0001`, gives the fresh-SUCI condition and IDENTITY RESPONSE. | **Approve `BOTH`.** Architectural attribution to UDM and the exact T3519-conditional NAS response are distinct. |
| C09 | §5.6.5 *Support for Local Area Data Network*, `ts-23.501-r18-v18.12.0-5.6.5-s1-c0001`, defines the LADN service area as Tracking Areas. | §8.2.19.1 *Message definition*, `ts-24.501-r18-v18.14.0-8.2.19.1-s1-c0002`, gives the optional LADN information IE with IEI `0x79`. | **Replace. Actual route can be `TS_24_501` alone.** §6.2.6 *Local area data network (LADN)*, `ts-24.501-r18-v18.14.0-6.2.6-s1-c0001`, calls LADN service area information “a set of tracking areas that belong to the current registration area.” |
| C10 | §5.6.9.2.3 *SSC Mode 3*, `ts-23.501-r18-v18.12.0-5.6.9.2.3-s1-c0001`, explicitly gives the connectivity ordering and same data network. | §9.11.4.16 *SSC mode*, `ts-24.501-r18-v18.14.0-9.11.4.16-s1-c0004`, gives the defined 3-bit value. | **Correct.** `BOTH` is the intended route. NAS §6.3.2.3 c0017–c0018 and §6.4.1.2 c0030 describe initiating a new session while an old session exists. That supports a one-document inference about order in the multiple-session procedure. Ask explicitly for the architecture’s same-DN continuity rule and the release’s IP-only applicability, as well as the defined NAS code. |

## All 14 flagged questions

Severity describes the risk to the benchmark as written. **High** affects the intended evidence route or default context. **Low** denotes a checked qualification or an intentional negative. Validity below refers to the existing wording.

| ID | Existing concern and evidence | Severity | Still valid? | Recommended disposition |
| --- | --- | --- | --- | --- |
| A06 | TS 23.501 §5.3.4.1.1 c0006 says a TA outside the received Non-Allowed Area is considered allowed. The same chunk addresses overlapping restrictions separately. | Low | Yes | Keep the current Service Area Restriction scope. |
| B01 | Table 10.2.1 lists normal `15s`, `85s` for WB-N1/CE, and `27s` for access via a satellite NG-RAN cell. The table confirms both stop replies. | Low | Yes | Keep “under ordinary conditions.” |
| B08 | Table 9.11.3.7.1 associates `0 1 1` with periodic updating under bits 3, 2, 1. The field is separate from the follow-on request bit. | Low | Yes | Keep the bit-order wording. |
| C03 | TS 23.501 §5.15.5.2.1 c0015 limits the requirement to the assigned Registration Area. TS 24.501 Table 8.2.7.1.1 marks Allowed NSSAI `O` and IEI `15`. | Low | Yes | Keep the current scope and optional presence. |
| C04 | The omission case is scoped correctly, but TS 24.501 §5.4.5.2.3 c0003 supplies the same fallback rule as the architecture section. The NAS table supplies the other part. | High | No, as transversal | Replace the architecture portion with SMF awareness of an explicit versus wildcard subscription match. |
| C05 | The original table states “bits 6 to 1 of octet m+2,” but the serialized whole-passage context takes 3,931 tokens with this question. Ranking and context checks below isolate the failure. | High | Yes technically, unsuitable as the current default-budget case | Use the shorter layout to ask about the octet rather than its bit range. |
| C06 | The original coding is `110` for “MA PDU request.” The coding table notes fallback interpretation by a network without MA PDU session support. NAS §4.12 also gives the same simultaneous-access fact. | High | No, as transversal | Ask about the number and endpoints of the two user-plane tunnels. Keep NAS coding and its defined meaning. |
| C07 | The paging caveat was correctly scoped, including the TS 23.501 MICO exception. TS 24.501 §3.1 gives the CM-IDLE-to-5GMM-IDLE mapping and N1 connection state. | High | No, as transversal | Ask which AN, N2, and N3 connections are absent in CM-IDLE before the paging response. |
| C08 | TS 24.501 §5.4.3.3 requires a fresh SUCI when T3519 is inactive and IDENTITY REQUEST asks for SUCI. The original question states both conditions. | Low | Yes | Keep the existing condition. |
| C09 | The NAS IE can also delete stored LADN information (§9.11.3.30 c0001), but that is outside the requested use. The actual defect is that TS 24.501 §6.2.6 also defines the service area in tracking-area terms. | High | No, as transversal | Ask about the architectural restriction on choosing a Registration Area based on LADN availability. |
| C10 | The defined value is `011`. The table labels `110` unused and instructs the network to interpret it as mode 3 if received. NAS also describes new-session establishment while an old session exists in a particular procedure. | Medium | Correct technically, weak as transversal | Ask for the same-DN and IP-only architecture details, and keep “defined” for the NAS encoding. |
| D01 | The standards give procedure rules and timer values. The requested percentile requires measurements from the specified lab run, which the source audit did not find. | Low | Yes | Keep the negative and exact refusal. |
| D02 | SMF function and interface provisions contain no image identity for a private rollout. That fact requires deployment records. | Low | Yes | Keep the negative and exact refusal. |
| D03 | The architecture mentions Initial UE Message in connection management. Both original specifications lack the requested ASN.1 set. The named TS 38.413 is outside this corpus. | Low | Yes | Keep the negative and exact refusal. |

## C05 investigation

The current question asks what forwarding treatment packets sharing a QFI receive within one PDU session and which bits of octet `m+2` carry QFI in the NAS QoS rule. Its answer is technically correct. TS 23.501 §5.7.1.1 says that traffic with the same QFI within a session receives the same forwarding treatment. TS 24.501 §9.11.4.13 gives “QoS flow identifier (QFI) (bits 6 to 1 of octet m+2).”

| Role | Exact ID | Source observation |
| --- | --- | --- |
| Architecture | `ts-23.501-r18-v18.12.0-5.7.1.1-s1-c0001` | “User Plane traffic with the same QFI within a PDU Session receives the same traffic forwarding treatment.” |
| Current NAS evidence | `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0010` | Table 9.11.4.13.1 contains the explicit bit range. This chunk has 14,059 characters. |
| Proposed NAS evidence | `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0004` | The 521-character layout shows the `Segregation` and `QoS flow identifier (QFI)` cells on the row labeled `octet m+2*`. The native grid spans also align the QFI cell with bits 6–1. The flattened chunk states the octet and neighboring field directly. |
| Layout caption | `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0005` | Figure 9.11.4.13.2, *QoS rule (u=m+2)*. Caption and layout are separate chunks. The layout is sufficient for the recommended octet-level question. |

**Cause.** The original Word Table 9.11.4.13.1 has two rows in a one-column table. Its first row contains one cell with 90 paragraph blocks. Serializing that row accounts for 14,010 of the chunk’s 14,059 characters. The parser retained the actual cell and its contents. The chunker permits an oversized single row to preserve row boundaries. This is a source-layout and chunking-policy interaction. The context builder serializes complete passages with the question and metadata and skips an item whenever adding it would exceed the remaining budget. The large NAS chunk alone takes **3,931 tokens** with the question and metadata. The two gold chunks alone take **4,496 tokens** together.

**Retrieval.** The exact draft question was run over both specifications with routing bypassed. Dense used the existing Qdrant collection and cached BGE-M3 weights. Hybrid used RRF constant 60 and 20 candidates per method. Ranks below are one-based, in architecture / cited NAS order.

| Query | Dense | BM25 | Hybrid | Hybrid top-5 context at 2,400 |
| --- | --- | --- | --- | --- |
| Original C05 | 4 / 1 | 4 / 2 | 3 / 1 | Architecture only. The cited NAS row was retrieved and then skipped. |
| Recommended wording below | 1 / 11 | 4 / 1 | 1 / 5 | Both target passages included. The assembled context used 2,291 tokens. |

A separate TS 24.501-only diagnostic also returned the original table at ranks **1 dense, 2 BM25, 1 hybrid**. This diagnostic establishes NAS passage availability. The cross-specification route still needs both editions. The original top five included related QoS clauses, including a different NAS QoS layout under §9.11.4.36. That related layout does not substitute for the exact §9.11.4.13 table.

**Stage isolation.** With both editions in scope, the original gold NAS passage ranked first in the observed hybrid candidates. Context construction excluded it even when it was the only available passage. At 4,096 tokens the observed hybrid top-five context kept the NAS table and lost the architecture gold excerpt. At 5,000 tokens it kept both. Thus context is a demonstrated blocker in the observed base pipeline. The 20-candidate CPU rerank exceeded the 85-second diagnostic time limit. Pair tokenization at the configured 1,024-token cap still contained the target NAS line, which started at paired token 478. That verifies the line is visible to the reranker, but reranked ranks and generated answers remain unverified.

| Option | Evidence and trade-off | Recommendation |
| --- | --- | --- |
| A. Use the smaller layout and ask for the octet | The short NAS layout and architecture chunk together take **972 tokens** with the recommended question and metadata. Both were included by the current 2,400-token builder in the observed hybrid top five. The question tests the octet location and cross-specification synthesis. The original exact-bit lookup is a different test. A preliminary alternative phrasing ranked the layout sixth, so the precise wording matters. | **Use for this draft**, subject to approval and a later reranking check. |
| B. Improve context assembly | A future table-aware evidence window could select the exact relevant cell paragraphs with the table caption and needed qualifiers and retain the original chunk ID plus excerpt boundaries. It would preserve the more exact bit question. It would require implementation and tests for evidence integrity, citation resolution, and overlong rows. | Consider only after the benchmark scope is agreed. |
| C. Raise the budget | A local 5,000-token diagnostic carried both passages for this query; 4,096 failed to carry the pair. Larger prompts increase per-request spend against token limits and can crowd evidence in a rank-ordered context. The diagnostic exercised serialization only. The added provider framing and output tokens still count toward service limits. | Treat as a separate controlled configuration when provider limits and ranking effects have been checked. |
| D. Keep the original as a stress case | Its precise answer and references are valid. A separate stress case would document coverage of oversized structured evidence under fixed budgets. Scoring it alongside ordinary answerable cases would mix a known context exclusion with general question quality. | Retain outside the 33 scored questions if oversized-table coverage is an explicit objective. |

## Outside-corpus validation

All three records currently have empty expected evidence and reference lists. Each stores exactly **`I could not find this information in the documents`**, including capitalization and with no trailing period.

| ID | Original and indexed evidence checks | Verdict |
| --- | --- | --- |
| D01 | Both original Word main bodies and the included header, footer and note streams were searched for the date and lab latency/percentile terms. Neither edition contains the run’s measurements. TS 24.501 §5.5.1.2 specifies registration behavior and §10.2 gives timers. Those describe procedure timing, while the question requests observed latency from a named lab run. | **Approve**, no evidence route. |
| D02 | Both originals and both processed exports were checked for deployment-artifact terms, including Docker, image digest, and SHA-256 digest notation. TS 23.501 §6.2.2 specifies SMF functions. The deployment identity belongs to the user’s lab rollout records. | **Approve**, no evidence route. |
| D03 | Searching the original Word text found ten TS 23.501 paragraphs mentioning Initial UE Message. The name occurs in seven processed TS 23.501 chunks. There were no mentions in the TS 24.501 body. The relevant architecture occurrences describe when the message is used. Searches for the ASN.1 production, associated protocol IE syntax, and name variants in both originals found no matching definition. The question names TS 38.413 as the source of the formal information-element set. | **Approve**, no evidence route. |

At the time of the draft review, the pipeline used `The retrieved 3GPP evidence is insufficient to answer this question fully.` for full abstention. The Phase 8.3 freeze above records the new exact refusal and the separate scoring rules.

## Duplicate TS 24.501 clause number

The Word body has two consecutive **Heading4** entries printed as **8.2.6.35**, both under **8.2.6, Registration request** (Heading3, under **8.2, 5GS mobility management messages**). They follow **8.2.6.34, UE request type** and precede **8.2.6.36, NID**. The numbering is repeated in the original source.

| Printed number | Exact title | Occurrence | Unique chunk ID | Distinguishing source text |
| --- | --- | ---: | --- | --- |
| 8.2.6.35 | Paging restriction | 1 | `ts-24.501-r18-v18.14.0-8.2.6.35-s1-c0001` | Includes the IE when the request type is “NAS signalling connection release” and the UE requests paging restriction. |
| 8.2.6.35 | Service-level-AA container | 2 | `ts-24.501-r18-v18.14.0-8.2.6.35-s2-c0001` | “The UE shall include this IE if the UE supporting UAS services requests a registration for UAS services.” |

A citation containing only the edition and printed clause is ambiguous. The original titles and the `s1`/`s2` occurrences in the full chunk IDs distinguish the two. Benchmark labels should use exact chunk IDs and carry the printed number and title as metadata. There is no need to create replacement clause numbers. No draft reference uses either duplicate.

## Approved wording applied to v1.0

These seven edits retain the **cross-specification** category and the `BOTH` route.

| ID | Frozen question | Expected answer and evidence changes |
| --- | --- | --- |
| C01 | Which UE-side and RAN-side control-plane interfaces does the AMF terminate, and which NAS message does a UE send to begin initial registration for 5GS services? Which two timers does the UE stop if they are running when it sends that message? | N1 and N2. The UE sends REGISTRATION REQUEST and stops each of T3502 and T3511 if running. Keep both original references and add TS 24.501 §5.5.1.2.2, `ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0002`, which states the stop conditions. |
| C04 | When a UE provides a DNN for PDU session establishment, which core function is informed whether the DNN matched an explicitly subscribed entry or a wildcard, and which optional UL NAS TRANSPORT IE and IEI carry the UE-provided name? | The SMF is informed of the explicit-versus-wildcard match. The DNN IE has IEI `0x25`. Replace the architecture reference with TS 23.501 §5.6.1 Note 7, `ts-23.501-r18-v18.12.0-5.6.1-s1-c0009`. Keep the NAS message-table reference. |
| C05 | In the NAS QoS rule layout, which octet contains Segregation and the QoS flow identifier (QFI), and how is traffic with the same QFI handled within a PDU session? | Both fields appear in octet `m+2` in the shown layout. Traffic with the same QFI in one PDU session receives the same forwarding treatment. Keep the architecture reference and replace the NAS reference with `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0004`. |
| C06 | When an ATSSS multi-access PDU session uses 3GPP and non-3GPP access simultaneously, how many independent N3/N9 tunnels does the architecture describe and between which endpoints? What value in Request type bits 3 through 1 does the UE use in UL NAS TRANSPORT to request that session? | Two independent tunnels between the PDU Session Anchor and RAN/AN. The UE encodes MA PDU request as `110`. Keep the three existing references and expand the architecture excerpt to include the tunnel endpoints. |
| C07 | Before an RM-REGISTERED UE in CM-IDLE responds to paging, what access-network signaling and user-plane connections are absent besides N1, and which temporary identity must appear in its NAS SERVICE REQUEST? | No AN signaling connection, N2 connection, or N3 connections exist for the UE in CM-IDLE. The message carries mandatory 5G-S-TMSI. Keep the original two references and expand the architecture excerpt to include the connection list. |
| C09 | May the AMF create the UE’s Registration Area based on LADN availability, and which optional IE and IEI in CONFIGURATION UPDATE COMMAND convey LADN information to the UE? | TS 23.501 says the AMF shall not create the Registration Area based on LADN availability. The optional LADN information IE has IEI `0x79`. Replace the architecture reference with §5.6.5, `ts-23.501-r18-v18.12.0-5.6.5-s1-c0002`, and keep the NAS table. |
| C10 | In this release, which PDU session types can use SSC mode 3, and how does an anchor change preserve connectivity to the same data network? What is the defined NAS code for SSC mode 3 in bits 3 through 1? | It applies to IP PDU sessions (IPv4, IPv6, or IPv4v6). The new connectivity to the same DN can be established before old connectivity is released. The defined code is `011`. Keep both original references and add the IP-only sentence from the existing architecture chunk. |

## Applied disposition

- **Preserved** A01–A10, B01–B10, C02, C03, C08, D01–D03.
- **Corrected** C01, C05, C10.
- **Replaced wording** C04, C06, C07, C09.
