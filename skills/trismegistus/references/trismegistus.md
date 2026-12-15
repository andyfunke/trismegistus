# Trismegistus

Bidirectional Recursive Correspondence Algorithm (BRCA) · v0.3.0 · proposed specification

> That which is derived from above must be independently recoverable from below.

Start with **A**, the governing material, and **B**, the artifact produced from it. Derive what A requires (descent), reconstruct what B actually says or does (ascent), then compare the two accounts (correspondence). Return the differences first. Preserve the evidence separately. If only one artifact exists, identify the missing side. Never invent a second artifact and present it as independent evidence.

## Try it in a minute

You asked someone to turn a retention policy into an engineering ticket.

| Input | Text |
|---|---|
| A · Policy | Delete each file 30 days after its case closes. |
| B · Ticket | Delete each file 30 days after upload. |

Give a fresh reader **only B**. Ask “What event starts the timer, and how long does it run?” Record the answer before showing A. A reviewer who has already read both can still demonstrate the comparison, but must label it a self-check.

| Check | Required by A | Recovered from B | Verdict |
|---|---|---|---|
| Action | Delete each file | Delete each file | Matches |
| Delay | 30 days | 30 days | Matches |
| Trigger | Case closes | File uploaded | Contradiction |

**Why it matters.** Upload a file on day 0 and close the case on day 60. The ticket deletes it on day 30. The policy says day 90. The ticket can be perfectly clear and still be wrong.

**Next step.** Replace “after upload” with “after its case closes.” Repeat the check on the revised ticket. If code was written from the old ticket, check ticket → code too. That is the recursive part.

## Run a comparison from scratch

1. **Supply the source and the result.** Label them A and B. Specify what matters, such as dates, exceptions or observable behavior. No existing ledger is required.
2. **Reconstruct B in isolation.** Give a fresh reader only B. Ask them to state its rules and quote the evidence for each. Record their answer before revealing A. If the reader already saw A, report a self-check.
3. **Compare in both directions.** Which requirements disappeared or changed? What did B add without support? Give a concrete example of each consequential difference.
4. **Recheck the affected part.** With permission, correct B and repeat the comparison. Keep earlier findings so a later change cannot silently reintroduce the same error.

For a chain such as policy → ticket → code, check each adjacent pair and compare the final behavior against the original policy. This catches changes that accumulate across several small edits.

**Only have A?** Ask for a candidate explicitly, for example “Draft a ticket from this policy, then run Trismegistus on the pair.” Preserve the draft separately. The person who drafted it has seen A and cannot supply a blind reconstruction.

### Evidence and handoff

On a first run create a ledger with a source receipt, candidate receipt and named snapshot. Record the expected claims and reconstructed claims separately. Store each finding with its exact references, evidence, reader exposure, verdict and next check. For a small comparison one appendix can hold all of these. No external registry or service is required.

Use a single coordinator ledger. Each handoff names the parent snapshot, source and candidate revision pairs, predicate revisions, evidence references, open findings, permitted actions and remaining budget. Import existing keys unchanged. Keep the blind packet separate as described in §3.

Return each discrepancy with its own key, affected source and candidate references, reconstructed claim, evidence, consequence, disposition and next check. Map a correction to a new candidate revision. A clean comparison establishes correspondence only for the tested scope.

## 1. Contract

Given an authoritative claim and a lower-level representation, determine which obligations survive translation, which behaviors the translation adds, and what remains unknown. Apply the same comparison recursively to affected boundaries. A boundary may connect a policy to requirements, requirements to code, code to observed behavior, or a source to a reduction.

Declare the governing source and authority, scope, levels, observable predicates, allowed variation, evidence standard, independence requirement, permitted repairs and finite work bounds. Identify the root and the candidate separately. Freeze this contract for the pass. Changing it requires authorization and a new snapshot.

## 2. Activate hashkeys before traversal

A run MUST open the registry before interpreting inputs. Capture raw submissions first. On continuation, load the named parent snapshot, validate its manifest and reuse its identities, decisions, residuals and evidence. Record unavailable history as a gap. Never silently restart a continuation.

Hashkeys serve two operational purposes.

- **Fidelity across transformations.** Preserve each source, extraction, derivation, reconstruction, comparison and ruling as a distinct record. A successor can test a proposed simplification against the original evidence and earlier counterexamples. Repeated summaries alone can gradually erase a constraint.
- **Exact retrieval.** Put the literal key in the table of contents, the node header and every relation or receipt entry referring to that node. Each receipt has its own identity. Its ledger entry also names the subjects it supports or contradicts. Keep raw bytes unchanged. Resolve a search hit by matching the complete key and pinned revision, never by title, proximity or latest arrival.

### Compatible identity scheme

The complete identity scheme is defined here. The literal prefix `ecta:v1` preserves existing addresses. Preserve imported keys and record explicit crosswalks.

```text
identity = SHA256(UTF8("ecta:v1|" + namespace + "|" + kind + "|" + slug))
key      = namespace + ":" + first 20 lowercase hex digits of identity
revision = SHA256(canonical JSON payload bytes)
receipt  = SHA256(exact captured bytes)
```

Use lowercase ASCII identifiers for namespace and kind and stable slash-separated lowercase semantic tokens for slug. Exclude position, current verdict and wording. Store the full identity digest and minting tuple. On a prefix collision retain the existing address, use the full digest for the newcomer and record the collision. For `trismegistus-json-v1` use compact UTF-8 JSON, recursively sorted object keys, unescaped Unicode without normalization, ordered arrays and no floats or nonfinite numbers. Keep the revision digest outside the payload.

A snapshot selects one revision per effective key. Every relationship pins both endpoints as `key@revision`. Retain previous revisions, aliases, tombstones, source spans, runner exposure, capture limits, reasons and forward and reverse links. Separate candidate and effective views. Hashes check captured bytes against a trusted digest. They cannot establish authorship, execution or meaning. If hashing is unavailable, mark temporary IDs `UNHASHED` and limit results to provisional findings.

### Computing hashes

The optional helper `scripts/trismegistus_hash.py` uses Python 3.8+ and its standard library. From the skill directory run

```bash
python3 scripts/trismegistus_hash.py key demo obligation export/expired
python3 scripts/trismegistus_hash.py receipt source.txt
python3 scripts/trismegistus_hash.py revision claim.json
```

The first command returns `demo:a3496f998d659bf8fd3e`. Supply your own files for the other two or use `-` for standard input. For example, a claim payload can be `{"rule":"Reject expired links even for owners."}`. Do not normalize captured bytes. Reject duplicate JSON keys and ambiguous numeric representations in revision inputs. Existing valid v0.2 payloads retain their digest. Preserve the original serialization label on historical records. Verify imported bytes before reusing any decision.

## 3. Traverse the boundary

### Descent

For each governing obligation, derive the smallest independently checkable lower-level conditions. Preserve quantifiers, exceptions, exclusions, units and interactions. Record how the children jointly satisfy the parent, including whether alternatives are permitted. A conjunction cannot be discharged by a single passing example. Register each expected condition and its source before inspecting the reconstruction.

### Ascent

Prepare a separate packet of lower-level artifacts, observations, scope and neutral evaluation instructions. Withhold the intended parent, expected conditions, prior verdicts and revealing labels or backlinks. Use opaque packet IDs with a private crosswalk to pinned records. Preserve intrinsic evidence and disclose any embedded hints. Freeze the reconstruction before revealing the expected account.

Reconstruct the strongest claims warranted by the evidence. Distinguish specified, implemented, tested and observed behavior. Record unsupported regions and unexpected behavior. Use fresh readers or isolated contexts where possible. Record shared sources and exposure. A reader who already knows the parent performs a self-check. If independence is required, that check alone cannot close the boundary.

### Correspondence

Compare both directions under the declared predicates. For every expected condition find support or a counterexample. For every reconstructed behavior find authority or classify the addition. Permit many-to-many mappings. Test joint behavior after local matches.

| Finding | Action |
|---|---|
| Supported | Retain the exact evidence and scope of support. |
| Missing support | Seek a discriminating observation or restore the omitted condition. |
| Contradiction | Preserve the counterexample and identify the responsible boundary. |
| Additional behavior | Determine whether the contract permits it. Escalate an undecided policy question. |
| Ambiguous or contaminated evidence | Record the limitation and request a clean or more precise check. |

Do not rewrite the governing claim to fit the candidate. Agreement establishes correspondence only within the tested scope. Both accounts may inherit the same error.

## 4. Recur and stop

```text
open or initialize registry, verify inputs, freeze contract
queue declared boundaries from root to leaves
while work remains and budget allows:
    select an affected boundary and pin its inputs
    descend to expected conditions
    reconstruct independently from lower evidence and freeze the receipt
    compare both ways and evaluate composition
    append findings, evidence and dispositions
    if a finer check can distinguish competing explanations:
        enqueue that smaller scope and defer its dependent judgment
    else if an authorized repair is possible:
        record a new candidate revision and invalidate affected judgments
        enqueue changed boundaries and their dependent ancestors
    else:
        retain supported results and record any unresolved residual
    detect repeated states using input revisions and outstanding findings
verify reverse links, current evidence and root composition
return effective snapshot, candidate changes, status and next action
```

At a leaf, use a direct observation, domain oracle or authorized judgment. A missing oracle leaves a residual. Reuse unchanged results only while their predicates, evidence and assumptions remain current. Recheck ancestors after a child closes. Stop a repeated unresolved state as stagnation, or a cycle as oscillation. A time or iteration bound yields a bounded handoff. Broken evidence chains block certification. Converge only when every required boundary and the composed root pass, all additions have dispositions and the required independence and integrity checks hold.

## 5. Use case and handoff

Suppose an implementation returns success for the owner before checking expiry. The existing suite checks only expired links belonging to someone else.

| Descent | Ascent from supplied example | Correspondence |
|---|---|---|
| Expired non-owner link must fail | The example test expects rejection. | Test intent matches. Execution remains unverified. |
| Expired owner link must fail | The owner branch returns success. | Contradiction in implementation and missing test coverage. |

Reopen the owner branch and its expiry test. With authority to repair, check expiry before granting owner access, then evaluate expired and valid links for both roles against the applicable policy. Repeat ascent from the changed artifacts and recheck the parent. Without execution evidence, leave runtime behavior open.

Return the artifact separately from a ledger containing the snapshot, keyed index, input and exposure manifests, expected and reconstructed claims, pinned correspondence in both directions, receipts, decisions, residuals, stop reason and next discriminating check.

### Worked lookup across two passes

This is a slice of a ledger. Each reference below is a literal key followed by `@` and its full revision digest. Search for `demo:a3496f998d659bf8fd3e` to recover the rule and both relationships, even after the section title changes.

**Table of contents · snapshot S2**

| Subject | Selected revision |
|---|---|
| Expiry rule | `demo:a3496f998d659bf8fd3e@08d1d00761c77d88f08db2bb09f9df74a2bfbb208259580fa22dd387f5527308` |
| Policy receipt | `demo:6afaff5b6aac8be5a0b6@c689a13b9655298beaf08206bd6844636e37c9e58f3df02f02581497832ad0d2` |
| Owner case | `demo:9323847493be6fcf4553@92eb5caec18e4d673534387b6e552123697a89f68cad2bc266e045ce0a74a224` |

**Nodes**

Each line below a reference is the exact canonical JSON payload, without a trailing newline. Mint each key with namespace `demo` and the indicated kind and slug.

- `demo:a3496f998d659bf8fd3e@08d1d00761c77d88f08db2bb09f9df74a2bfbb208259580fa22dd387f5527308` · `obligation export/expired`

  `{"rule":"Reject expired links even for owners."}`
- `demo:6afaff5b6aac8be5a0b6@c689a13b9655298beaf08206bd6844636e37c9e58f3df02f02581497832ad0d2` · `receipt export/policy`

  `{"byte_length":37,"receipt_sha256":"08eef16c2b44d649ae8ed8f6e337b65c18222b0c9d475736698f93c40762a881"}`
- `demo:9323847493be6fcf4553@92eb5caec18e4d673534387b6e552123697a89f68cad2bc266e045ce0a74a224` · `test export/expired`

  `{"expected":"reject","expired":true,"owner":true}`

**Receipt and relation index**

- S1 · `demo:a3496f998d659bf8fd3e@08d1d00761c77d88f08db2bb09f9df74a2bfbb208259580fa22dd387f5527308` extracted from `demo:6afaff5b6aac8be5a0b6@c689a13b9655298beaf08206bd6844636e37c9e58f3df02f02581497832ad0d2`, bytes [0, 37). Raw UTF-8 capture, no newline, is `Reject expired links even for owners.`
- S2 · `demo:9323847493be6fcf4553@92eb5caec18e4d673534387b6e552123697a89f68cad2bc266e045ce0a74a224` exercises `demo:a3496f998d659bf8fd3e@08d1d00761c77d88f08db2bb09f9df74a2bfbb208259580fa22dd387f5527308`. The test defines an expected result. Execution evidence would require its own receipt.

The first pass extracted the rule. The second lowered it to a test. A later proposal to merge all expiry tests into one non-owner case loses the only check for an owner exemption. Follow the test back to the rule and the original receipt before accepting that merge. Retain the rejected proposal and the uncovered case so the next pass knows what a cheaper replacement must demonstrate.

## 6. Maintenance checks

A revision of this operator should pass these cases.

- Rename a section. Exact-key lookup still finds the selected node and all referring entries.
- Replace a receipt under an unchanged locator. Digest verification fails and dependent decisions reopen.
- Remove the owner exception during compression. The original capture remains reachable and the missing distinction is reported.
- Reveal the expected answer to the ascent reader. The run reports exposure and withholds independent certification.
- Exhaust the budget with a contradiction open. The handoff preserves the counterexample and the last effective snapshot.
