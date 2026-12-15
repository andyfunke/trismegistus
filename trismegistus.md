# Trismegistus

> That which is derived from above must be independently recoverable from below.

**Trismegistus is a code lowering operator.** Give it a software requirement and a target. It breaks the required behavior into implementable obligations, writes code and tests, then uses evidence from the running parts to check the assembled program. A child can also demonstrate that the parent assigned the wrong work.

You can start with a single requirement. Existing code, pseudocode, tests and a prior ledger are optional.

> Trismegistus, lower this requirement into Python and tests. Compute a shared answer once. Resume each waiting caller exactly once at its saved stage. Show a case where every local test passes and the assembled program still fails. Repair the responsible layer.

## Why recurse upward?

P is waiting at stage A. Q is waiting at stage F. The parent asks one worker to compute an answer and another to deliver it twice.

| Effective resumptions | Two deliveries? | Each caller at its own stage? |
|---|---|---|
| P at A, Q at F | Yes | Yes |
| Q at F, P at A | Yes | Yes |
| P at A, P at A | Yes | No, Q never resumed |
| P at F, Q at A | Yes | No, stages were swapped |

Both workers can fulfill their assignments while the program violates its promise. The duplicate trace travels back to the parent. The parent must require a match between the expected waiters and the actual resumptions. That corrected obligation goes back down to the interface, tests and delivery code. The answer computation stays intact.

**Down** go bounded assignments. **Up** come implementations, observations and counterexamples. **Across** go the exact results and assumptions other components rely on. Builders share interfaces throughout.

## 1. Start from a software obligation

Version 0.4.0 · Bidirectional recursion for code lowering

Activate §2 before interpreting the input. Name the root promise, target language or repository, requested endpoint, allowed effects, acceptance examples, adverse cases, change authority and finite budget. Follow the user's requested endpoint. For implementation work, produce code and tests. Stop at interfaces, test design or pseudocode if requested. Existing code is a starting revision.

Distinguish **contains** (where a responsibility belongs), **depends on** (what can invalidate a judgment) and **may change** (who controls a decision). One builder can perform all roles. Record self-review. Shared interfaces are necessary. Independent review is optional unless required by the contract.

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

## 3. Lower the promise into code

1. **Assign.** For each obligation record owner, scope, inputs, permitted effects, assumptions, consumers, positive and adverse cases, and an observable acceptance condition. Keep responsibility for the assembled outcome at the parent. Split again only where a separate decision, interface or check is useful.
2. **Design the join.** Identify which guarantees must hold together, what must cross each interface and who verifies that relationship. Ask whether every child could satisfy its assignment while the parent fails. Preserve any such witness and revise the split before repeating implementation work.
3. **Implement.** At a decidable leaf, derive concrete inputs and expected outputs, choose the representation, write the procedure and tests, and execute them when possible. Use pseudocode or an intermediate representation where it clarifies a difficult step. Keep expected behavior grounded in the governing obligation. Separate an unexecuted test from observed results.
4. **Return.** Capture raw traces first. Identify the exact code, test, inputs, environment and revisions used. Separate the claim, observation, judgment and decision. Return a supported guarantee, a counterexample or the missing observation. Include affected consumers and saved continuations.
5. **Integrate.** Exercise the actual crossings and user-visible result. Establish why assumptions A, child guarantees G and join conditions J together imply the parent promise P, written `A ∧ G ∧ J ⇒ P`. Check A is reachable. Demand a valid case and an adverse challenge on compatible revisions. State what was tested and what was proved.

For alternatives, check the chosen path is authorized and cover every selectable path required by the promise. Shared work requires equivalent questions and compatible scope, permission and evidence. Preserve a separate continuation per request. Circular dependencies require independent grounding or justified induction.

## 4. Return a counterexample to the right layer

| Observation | Next action |
|---|---|
| Code violates a sound assignment | Repair the implementation and keep the failing test. |
| A test accepts a forbidden result or rejects a valid one | Preserve the old observation and correct the test against the promise. |
| Identity, units or timing are lost across an interface | Revise the crossing with its consumers and exercise it end to end. |
| All child assignments hold while the parent fails | Return the witness to the parent. Revise the decomposition and lower the missing relationship. |
| Competing interpretations change the outcome | Preserve both cases and ask the authority over the goal. Keep that decision open. |
| Evidence is missing or unattributable | Seek the smallest discriminating observation. Record uncertainty. |

Choose the lowest boundary able to explain and correct the failure. A builder can challenge an assignment. Only the authorized owner can change the governing goal.

## 5. Reopen affected work and finish

Track actual reads and assumptions for accepted, rejected and deferred choices. When a conclusion depends on absence, record the source, matching rule and covered interval. A new matching record can invalidate the conclusion. Follow changed premises through readers, alternatives, consumers and joins until no more stale judgments appear. Rediscover dependencies on changed branches. Widen review if coverage is incomplete.

A changed shared answer reopens both callers. A changed saved stage for Q reopens Q and the join. Preserve unrelated results with current support. Resume each caller at its own pending decision. Recompose the root on a common current snapshot.

```text
capture inputs and freeze the root obligation
while pending work and shared allowance remain:
    choose an obligation and charge the shared budget
    split it and retain its join, or implement and test the leaf
    send observations or counterexamples to the responsible owner
    check ready joins and resume each waiting consumer
    after a permitted change, reopen affected decisions and lower again
    stop on a confirmed cycle or lack of progress
verify the assembled root and repeat the freshness check
return code, tests, evidence, open decisions and stop reason
```

Charge splits, attempts and resumptions to the same finite allowance. Bound individual operations. Accept only at the named scope when decomposition, local behavior, joins and the root have current support, no defeating observation remains and a final dependency sweep finds no required stale decision. An empty queue alone proves nothing.

Distinguish failure, blocked authority, unknown evidence, broken provenance, stagnation, oscillation and budget stop. Compare meanings and unresolved decisions across passes, ignoring cosmetic revision changes. Preserve the last supported snapshot, mark stale claims, and hand off remaining obligations and continuations.

### Lowering the delivery check

Freeze eligible waiters when the answer is committed for this example. Compare effective resumptions, including request occurrence and answer revision. A delivery retry may cause several messages with only one actual effect. The checker below consumes observed effects.

```python
from collections import Counter

def fulfilled(expected, observed):
    return Counter(expected) == Counter(observed)
```

A count hides substitutions. A set hides extra duplicates. This check assumes a trustworthy trace. It cannot establish crash recovery, durable effects or correct handling of late arrivals. Specify those policies and test them separately when required.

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

- Begin with a requirement alone. Produce the requested code and tests without requesting an existing implementation.
- Reproduce both valid orders, the duplicate, the stage swap, an extra consumption and a stale revision.
- Replace one shared premise. Check all consumers and retain unrelated evidence.
- Change a watched absence and verify the previously accepted judgment reopens.
- Preserve a parent's counterexample when the budget expires. Never report unexecuted checks as passing.
