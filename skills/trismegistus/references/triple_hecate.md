# Triple Hecate
## Bidirectional cascading enumeration and reduction
Version 0.3.0 — proposed integrated doctrine

### 0. Invocation and hashkey activation

**Default invocation = EXPAND, Tiers 1 and 2.** Activate hashkeys first. Tier 1 runs all five invariants in order. Tier 2 is active with selective use of its six inference layers. If no target is available, request the artifact or objective.

- **CONTRACT** (also REDUCE or reduction) requires an explicit request. It runs R-T1 and R-T2. Run both modes only when both are requested, in the requested order. Scope recursion to authorized modes.
- **Tier 3 requires its own explicit request.** Software subject matter, an installed profile, prior use and a request to contract do not activate it. An unqualified Tier 3 request in expansion selects the supplied software engineering profile for software. For another corpus, resolve a named profile or request one. Never silently apply software categories to unrelated material.
- Deriving a profile and applying it are separate operations. Record the modes, selected tiers and any profile revision in the charter. Carry evidence across passes without inheriting permission to change modes. These instructions supersede legacy tier selection.


**Activate hashkeys before reasoning, including on every restart.** This applies to expansion, lowering, reduction and handoff. Sparse tier selection never switches it off.

1. **Open the ledger.** For new work, capture the inputs before interpretation and initialize the registry and keyed table of contents. For continued work, load the named snapshot, registry, receipts, rulings and unresolved items. Verify the inherited references before reuse. Record missing history as a gap.
2. **Make the work searchable.** Repeat each literal key in the ledger's table of contents, its node record and every entry referring to it. Pin the full revision. A receipt keeps its own key and names its subjects in the index. Leave the captured bytes untouched.
3. **Carry evidence forward.** Record what each transformation retained, changed, merged or dropped, why, and where each obligation now lives. Keep counterexamples and rejected alternatives. Before acceptance, trace from the index to the selected node and its evidence, then back from each receipt to the affected judgments.

Record activation in the ledger with the parent or fresh start, index locator, capture references, verification result and gaps. If hashing is unavailable, use temporary `UNHASHED` identifiers and mark integrity incomplete. Provisional work may continue. Verified acceptance requires successful checks.

A pass can produce a plausible answer without this record. The next pass then has to guess whether a missing detail was deliberately removed or accidentally lost. Section 6 defines the identity scheme and lookup rules.

### 1. Purpose
Triple Hecate governs bounded reasoning through two complementary modes: expansion establishes sufficiency; reduction establishes necessity relative to a declared preservation contract and permitted transformations. Neither implies the other. The modes share a keyed ledger, immutable receipts, dependency graph, and explicit convergence predicates. This is a methodology, not a guarantee of truth or global optimality.

Normative terms: MUST denotes a mandatory obligation; SHOULD denotes a default requiring justification to depart; MAY denotes a permissible operation. Tiers 1 and 2 are domain-independent. Tier 3 is replaceable. The bundled profile covers software engineering expansion.

#### 1.1 Proportionate application
The tiers are instruments, not quotas. Work is driven by the obligations of the problem, and rungs are used where they bite. Coverage is measured against those obligations, never against the number of rungs exercised.
- **Many-to-many.** The relation between rungs and work is not one-to-one. A single operation MAY discharge several rungs at once. A single rung MAY require many operations or repeated passes. For a given unit, most rungs will legitimately go unused.
- **Invariants.** The five invariants are mandatory and sequential. Each one processes the output of the one before it, on the same artifact (§3, E-T1). They are not five separate questions to pose and answer per unit.
- **Uniformity is a defect.** Uniform traversal, meaning every rung applied once to every unit, is evidence of proceduralism, not rigor. Investigate it as a probable activation defect.
- **Proportion.** Effort concentrates where uncertainty, consequence or contradiction is greatest. Elsewhere it is thin or absent, with a recorded reason where an omission could be mistaken for an oversight.

### 2. Admission charter
Before work, freeze an epoch charter with: problem statement; scope and exclusions; source manifest; parent snapshot (if any); correctness predicates and acceptance evidence; authority to accept changes; applicable domain constraints; permissible transformations; finite execution bounds; and stop policy. For reduction also declare preservation obligations and a comparable cost function or ordered cost vector. If no meaningful cost criterion exists, record BLOCKED for that reduction. Do not optimize a proxy without authority. Changes to the charter create a separately authorized epoch, not a silent relaxation of correctness.

Distinguish target, evidence, hypothesis, implementation and judgment. Unknowns remain unknown. A complete account of a missing obligation is not its fulfillment. The output may be prose, a proof, a research corpus, a design, software or another artifact.

#### 2.1 Build a Tier 3 for your corpus

Tier 3 is a replaceable matrix of atomic facts and checks. The supplied expansion profile decomposes software engineering into categories. Modify individual categories or replace the entire matrix. Keep Tiers 1 and 2 unchanged. The corpus may be a collection of interviews, research papers, manuscripts, tests or any bounded body of evidence.

1. **Bound the corpus.** Pin a source manifest, intended use, unit of analysis and acceptance criteria. Reserve representative edge cases for checking the profile.
2. **EXPAND T1 + T2 with T3 off.** Enumerate distinctions the corpus actually requires. Split compound claims into independently checkable facts. Group them into categories. Link each fact to a source span and record exceptions, conflicts and unknowns.
3. **Explicitly CONTRACT T1 + T2 with T3 off.** Minimize duplicate checks while preserving coverage, counterexamples and source links. Merge only when the same evidence would decide both checks in every relevant case. Retain aliases and reasons. If contraction was not requested, hand off the expanded draft here.
4. **Validate and version.** Test the matrix against held-out cases where available. Identify missing distinctions and record limitations. Freeze the profile key, revision, corpus snapshot, supported modes and coverage map. A changed corpus reopens affected rows.
5. **Invoke Tier 3 by name** in a subsequent pass or an explicitly requested later phase. Pin the selected revision. For contraction, supply the additional R-T3 criteria in §4. Activating a profile never changes the underlying evidence standard.

A useful row contains a stable fact key, category, atomic claim, source reference, applicability condition, check and counterexample. Keep a claim's truth status separate from the fact that a source asserted it.

| Example category | Atomic observation | Evidence to inspect | Distinction to preserve |
|---|---|---|---|
| Manuscript layout | A line begins at the left margin. | Folio image and line coordinates | An indented line |
| Manuscript layout | A line begins a paragraph. | Paragraph marker or documented annotation | A wrapped line at the margin |

These two rows may coincide frequently. A single wrapped line shows why merging them can corrupt a later analysis. Replace the software matrix entirely for this corpus.

### 3. Expansion: three tiers

#### E-T1 — Five invariants (mandatory, sequential)
- Demarcation: define the problem boundary, applicability universe, target, resources and permissible exclusions.
- Decomposition: identify obligations, units, interfaces and dependencies at the granularity required for evaluation.
- Enumeration: account for relevant alternatives, work items, predicates and unresolved obligations inside the boundary; justify exclusions.
- Recursion: reopen affected obligations when findings, assumptions, evidence or dependencies change; inherit unaffected accepted work.
- Convergence: evaluate explicitly declared acceptance predicates, stop conditions and residuals. Activity and agreement are not convergence.

The invariants run in this order on one artifact, and each consumes what the previous produced:
1. Demarcation bounds the artifact.
2. Decomposition divides the demarcated artifact.
3. Enumeration accounts for what that decomposition contains.
4. Recursion reapplies the sequence to the parts that changed or remain open.
5. Convergence evaluates the result.

The output is one progressively processed artifact, not five answers. Invariants MUST NOT be posed, answered or reported as independent questions. Recursion re-enters the sequence for the affected parts only; it does not restart it for the whole.

All five apply, in sequence, at each activated layer. A single track is valid; independent runners are conditional, not mandatory.

#### E-T2 — Six inference layers
| Layer | Operation | Output |
|---|---|---|
| L0 Research | Acquire and enumerate relevant knowledge and evidence | Source-pinned findings and alternatives |
| L1 Logical inference | Derive consequences and operational obligations | Inferences, predicates, dependency edges |
| L2 Interpolation | Resolve relationships and intersections between independently derived findings | Encounters, incompatibilities, proposed compositions |
| L3 Evaluation | Assess validity, completeness and target correspondence | Evidence-backed evaluations and counterexamples |
| L4 Adjudication | Decide the disposition of each consequential contribution | Authorized rulings and residuals |
| L5 Synthesis | Compose accepted work and check joint consistency | Candidate snapshot and next gap |

Account for applicability of each layer; execute selectively. A layer can inherit current evidence or be excluded with justification. No consequential contribution may escape evaluation and disposition merely because no horizontal collision exists. Vertical comparison to the charter and parent is mandatory; horizontal comparison is conditional upon intersecting tracks or constraints. Layers are not a rigid waterfall: an event can reopen the relevant preceding work.

#### E-T3 — Optional corpus profile

Only on explicit Tier 3 invocation, apply the selected profile (§2.1). Use its own categories and atomic facts. The following coverage and counts apply only to the bundled software engineering profile.

The ten software categories are Identity, Topology, Contracts, State, Authority, Persistence, Resources, Recoverability, Verification and Composition. Enumerate applicability of units, interfaces/dependencies, contracts, state, authority, persistence, resources, recoverability, verification and composition. Use the established software profile to supply concrete checks; freeze intended behavior before bounded changes; distinguish actual production behavior from intended behavior; verify the actual execution path. Five pillars × six layers × ten domains gives 300 possible addresses, not 300 compulsory calls. Retain the original profile's identifiers if imported. This overview does not supersede a more precise existing software profile.

### 4. Reduction: three tiers

#### R-T1 — Cascading reductive operations
**R1 Elimination:** remove a constituent without substantive compensating changes to the architecture. Evaluate counterfactual absence against the preservation contract and the declared cost. Include admissible groups of deletions where justified; do not assume individual removability implies joint removability.

**R2 Consolidation:** merge, subsume, abstract, substitute or reorganize constituents and their relationships to achieve a net reduction. New constituents may be introduced if the committed result is less costly. Reinvoke R1 for affected constituents.

**R3 Reconstruction:** separate the correctness contract from its embodiment; enumerate alternative architectures, construct justified candidates, apply R1/R2 to them and adjudicate against the same contract and cost. The parent architecture is not privileged beyond its demonstrated properties.

Escalate selectively when a lower order cannot address a relevant source of complexity and the next order is authorized and justified. An exhausted lower order does not automatically justify higher-order search. After acceptance, reopen affected lower-order opportunities. Intermediate candidates may increase cost inside a bounded exploration branch; accepted reductive commits MUST strictly improve the declared cost ordering and satisfy all required preservation predicates. Preserve the previous effective snapshot until acceptance. Where several costs conflict, use a predeclared ordering or owner decision; do not silently exchange one for another.

#### R-T2 — Five invariants (mandatory)
Demarcation freezes preservation obligations and cost; decomposition identifies removable units and dependencies; enumeration accounts for admissible transformations and their interactions; recursion reexamines changed dependencies and new opportunities; convergence establishes no further justified reduction in the declared search window. They run in that order on the same candidate, each consuming the previous one's output, as in E-T1. These govern R-T1 throughout, not as a subsequent pass.

#### R-T3 — Explicitly selected preservation profile

Only on explicit invocation, use a profile declared for contraction. No ready-made reductive profile is bundled. If requested but missing, report the gap before applying it.
The domain supplies preservation predicates, evaluation oracles, transformation permissions, cost units, escalation economics and evidence thresholds. The universal specification supplies no particular domain profile. If the domain is unspecified, only explicitly authorized general-purpose transformations with adequate evaluation may be accepted; otherwise return a blocker or bounded proposal.

### 5. Shared execution protocol
1. Verify §0 activation, admit the charter and freeze a parent snapshot. Verify the source and registry digests.
2. Enumerate the remaining gap: unmet expansion obligations or admissible reduction opportunities. Record scope and coverage, including excluded/inherited/deferred/blocked work.
3. Mint keyed commissions specifying reads, expected outputs, acceptance predicates, budget and runner exposure. Dispatch independent runners only when warranted; disclose shared sources and previous results.
4. Capture each submission as an immutable receipt BEFORE synthesis, editing, deduplication or normalization. Hash source bytes and record acquisition metadata. Register consequential claims and relationships separately from raw receipts.
5. Compare contributions vertically against the parent/contract and horizontally where their scopes intersect. Enumerate encounters; a singleton contribution receives an explicit vertical disposition even without a rival.
6. Evaluate candidates with the appropriate evidence/oracle. Capture evaluation and execution receipts including failures. Resolve collisions using the lowest sufficient mechanism: inspection, targeted reasoning, alternative decomposition, independent challenger, authoritative evidence or owner decision.
7. Adjudicate each contribution, preserving original receipts and exact revision references. Build a candidate snapshot with a correspondence map; verify all acceptance gates before making it effective.
8. Traverse reverse dependencies and negative search watches; reopen invalidated judgments. Recheck joint composition. Repeat only on the remaining justified gap, within bounds.
9. Declare the stop and freeze the handoff with manifests, residuals and next smallest sufficient commission.

The modes may alternate only as authorized in §0. Expansion may create redundancy; reduction may reveal a previously unknown obligation. A reduction that exposes a missing required predicate cannot be committed as successful reduction. If expansion is authorized, return to it. Otherwise report the gap and propose an expansion pass. A deficient contract requires a separately authorized epoch. Maintain distinct candidate and effective states. Do not allow either mode to redefine its own acceptance criteria.

### 6. Hashkey doctrine — mandatory operational substrate
Hashkeys implement demarcation, addressability, receipt correspondence, recursion and incremental reuse. They are not decorative citations, hashes of headings, or evidence of semantic correctness. Every consequential source clause, obligation, candidate, constituent, commission, receipt, encounter, predicate, evaluation, ruling, residual, relationship and snapshot MUST have a stable address and immutable revision. Fine-grained prose may be indexed by a source span rather than duplicated. Scope determines granularity; do not confuse volume of hashed text with completeness.

#### Why both continuity and lookup matter

**Provenance and information fidelity.** Lowering changes representation. Reduction intentionally removes material. At each step, test the successor against the obligations and original receipts as well as the immediate predecessor. A paraphrase of a paraphrase can lose an exception even when each edit looks reasonable. A preserved counterexample becomes a test for the next reduction. Reuse a previous ruling only after checking its dependencies. Multiple copies of one receipt count as one source.

**Search and recovery.** A reader with one key MUST be able to find the selected node and every referring entry by exact token match. The table of contents is a searchable view of the registry. It can be a small appendix or a separate machine-readable index. Keep method metadata out of the reader-facing artifact. For prose, use a keyed node record pointing to the exact artifact revision and span.

Use `key@revision_sha256` in a text index or equivalent paired fields in structured data. Include the subject reference on each receipt association and the receipt reference on the corresponding node or relation. Index both directions. A text search finds candidates across history. Resolve by exact key, snapshot and revision. A renamed heading keeps its identity. A merger retains each old key with its disposition and a link to the successor.

#### 6.1 Identity versus revision versus raw receipt
Preserve the established ECTA identity convention:
```
identity_material = UTF8("ecta:v1|" + namespace + "|" + kind + "|" + slug)
identity_sha256 = SHA256(identity_material)
key = namespace + ":" + identity_sha256[0:20]
revision_sha256 = SHA256(canonical_payload_bytes)
receipt_sha256 = SHA256(exact_captured_bytes)
```
Namespace/kind use lowercase ASCII identifiers; slug uses stable lowercase ASCII slash-separated semantic tokens without whitespace or pipes. Slug does not encode current position, wording or verdict. Store full identity digest and minting tuple. On prefix collision preserve existing keys, use an unambiguous full digest for the new address, and record the event. Never overwrite. Imported keys retain their original scheme; use explicit crosswalks instead of rehashing in place. Equivalent ideas with different keys require semantic adjudication; identical bytes do not imply identical entities.

Canonical payload convention: UTF-8 JSON, recursively sorted object keys, compact separators, no NaN/Infinity, no floating-point numbers (use integers in declared units or decimal strings). Declare serialization version and Unicode handling; preserve array ordering unless the schema explicitly defines a sorted set. A different canonicalization scheme must be named and cannot silently share digest equivalence. Do not hash a payload containing its own revision digest. Revisions preserve stable key and gain a new digest; revision metadata and prior reference are recorded in immutable envelopes.

The raw receipt digest is independent of the parsed claim digest. Exact bytes preserve what was actually received, including errors, formatting and omissions. A transformed artifact requires a separate receipt and relationship to its input. Where a platform does not expose original bytes, record the capture representation and limitations; do not claim byte fidelity beyond the captured representation. If hashing capability is unavailable, use explicit temporary UNHASHED IDs and mark integrity incomplete; never fabricate hashes or certify full hash integrity.

#### 6.2 Required registry objects
| Object | Required content |
|---|---|
| Node/revision | key, full identity digest, mint tuple, revision digest, previous revision, scope, type, status, payload, provenance |
| Receipt | key/revision, raw digest, byte length, media/encoding, capture representation, locator, commission, runner, input snapshot, capture metadata, execution status |
| Source extraction | exact receipt revision, verified source span or structured path, extracted claim, extraction method, limitations |
| Relation | typed source and target revision refs, justification, invalidation behavior, status |
| Commission | parent snapshot, scope, read set, expected outputs, predicates, runner exposure, budget |
| Evaluation | exact candidate and predicate revisions, evidence/receipt refs, positive reads, negative watches, outcome, limitations |
| Adjudication | subject revision, disposition, evaluations, authority, rationale, replacement/coverage refs |
| Snapshot | parent, charter, selected key-to-revision mapping, manifest, pending and effective state |
| Residual | obligation, reason, impact, successor owner/commission, evidence needed, acceptance/failure conditions |

Maintain an append-only revision store, raw receipt store, key/revision index, typed relation table, forward/reverse indexes, correspondence ledger and effective-view manifest. A revision reference is `(key, revision_sha256)`. A floating key resolves only under a named snapshot. Latest arrival does not establish effective state. A new revision is not automatically accepted. Store many historical revisions per identity.

#### 6.3 Receipt capture and correspondence
Receipt capture is a prerequisite for accepting a consequential contribution, not a post hoc reporting operation. A runner submission may contain many claims. Each claim must correspond to a verified location in its captured receipt, or be explicitly identified as an inference with pinned premises. Each commission must correspond to all returned, failed, interrupted or missing attempts. Every consequential claim receives a disposition; no disappearing work during synthesis.

Maintain these directional correspondence mappings:
- commission → attempts → raw receipts → extracted claims;
- source/premise revisions → derived claims → evaluations → adjudications;
- parent constituents and obligations → transformation → successor constituents and obligations;
- accepted claims → effective artifact locations and snapshot;
- changed revisions → reverse-dependent judgments and reopened work.

Mappings may be one-to-one, one-to-many, many-to-one, or explicitly absent with reason. No orphan output may be accepted. No retained required obligation may become unmapped after reduction. No source locator may be reused across changed bytes without verification. For generated software or experimental output, additionally bind configuration, executable/input artifact digests, run outcome and output receipt; do not confuse matching fingerprints with proof of equivalent mechanisms.

Receipt fidelity has three independent dimensions: byte/representation integrity (does the captured object match its digest?); attribution and execution correspondence (does it belong to this commission and inputs?); semantic fidelity (does the extracted or synthesized claim accurately represent its source?). Hashes directly support only integrity; attribution requires trusted capture metadata, semantic fidelity requires evaluation. A digest does not authenticate an author or prove a run happened. Record unknown provenance rather than laundering it through hashing.

#### 6.4 Reduction accounting
Every transformation has an explicit before/after snapshot, affected units, preserved obligations, candidate and parent costs, evaluation receipts, and adjudication. For each removed or merged constituent, retain a tombstone or alias/crosswalk with reason, old revision, surviving correspondence and affected dependencies. Elimination can have no successor constituent only when no required obligation loses coverage. Consolidation must map every preserved responsibility to its successor. Reconstruction must establish correspondence against the contract, not require one-to-one correspondence between architectures. Rejected candidates remain in the history but not the effective view.

#### 6.5 Invalidation and reuse
Judgments declare positive reads and negative search watches (e.g., a claim that no alternative was found is invalidated by a newly qualifying alternative). On a consequential change, traverse reverse typed invalidating edges and affected watches to a fixed point. Mark dependent judgments stale; reopen affected accepted, rejected, deferred and competing judgments. Preserve unrelated accepted records. If dependency closure is uncertain, broaden review or block selective certification. Reuse verdicts only when subject, predicates, relevant evidence/read/watch versions, configuration and authority remain equivalent under the declared policy. Recheck compositions after change. Registry operations are mandatory for recursive execution; an unrecorded change cannot be safely inherited.

#### Worked lookup across two passes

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

### 7. Accounting and acceptance gates
Applicability: ACTIVATE, INHERIT, EXCLUDE, BLOCKED, DEFER. Execution status: NOT_RUN, RUNNING, COMPLETE, FAILED, INTERRUPTED. Contribution disposition: INCORPORATED, SUBSUMED, COMPOSED, SUPERSEDED, REJECTED, NOT_APPLICABLE, DEFERRED, BLOCKED. Do not substitute one status axis for another.

**Lookup gate.** For every in-scope index entry, resolve exactly one selected record for its key and revision in that view. Recompute its digest. Follow required receipt links to verified captures and check that reverse lookup recovers the same subject revisions. Check affected obligations against source spans and prior counterexamples. A mismatched revision, ambiguous selection or broken required link blocks promotion. Retain the last verified snapshot and report the offending references. A passing lookup alone cannot certify semantic fidelity.

Before an effective commit, verify: all relevant receipts are present or explicitly missing; digests recompute; revision references resolve; source spans match captured artifacts; each commission and contribution is accounted for; all required obligations have current support and effective correspondence; no unresolved invalidating contradiction; adjudication authority is valid; joint composition meets target. Reductive commits additionally verify strict cost improvement and preservation. Missing necessary evidence blocks acceptance, even when the ledger is complete.

### 8. Reference pseudocode
```
ledger = open_named_parent_or_initialize_fresh(charter)
capture_inputs_before_interpretation(ledger, sources)
record_activation_and_verify_inherited_index(ledger)
plan = resolve_explicit_requests_or_default_expand_T1_T2(charter)
parent = admit_and_freeze(charter, sources, ledger, plan)
# Run the loop for each authorized mode in order, with its selected profile only.
while budget_allows():
    gap = current_gap(parent, mode, charter)
    if no_justified_work(gap): break
    commissions = enumerate_and_register(gap, parent)
    receipts = capture_before_interpretation(execute(commissions))
    claims = register_and_crosswalk(receipts, commissions)
    encounters = compare_to_parent_and_intersections(claims, parent)
    candidates = evaluate_and_adjudicate(encounters, charter)
    for candidate in authorized_order(candidates):
        invalidate_affected_dependencies(candidate)
        reevaluate_currentness_and_composition(candidate)
        index_candidate_and_receipt_links(ledger, candidate)
        if lookup_gate_passes(ledger, candidate) and all_commit_gates_pass(candidate, mode, charter):
            parent = freeze_effective_snapshot(candidate)
        else:
            retain_candidate_and_disposition(candidate)
    if stagnation_or_oscillation(): break
return freeze_handoff(parent, ledger, residuals, convergence_axes, stop_reason)
```
This describes obligations, not a mandatory sequential scheduler. Parallel branches must be reconciled against a current common parent before commit; otherwise rebase and re-evaluate. Invalidation in an unaccepted branch does not mutate the effective parent.

### 9. Convergence and terminal control
Expansion: all required obligations are adjudicated, fulfilled and current at the declared scope. Reduction: preservation passes and no additional admissible improvement has been identified under the declared search coverage. Combined convergence requires both, and does not claim global optimality. A finite budget alone does not establish irreducibility. Record coverage and unexamined opportunities. Distinguish CONVERGED_AT_SCOPE, BOUNDED_HANDOFF, BLOCKED, BUDGET_STOP, STAGNATION, OSCILLATION, EMPTY_SCOPE, INTEGRITY_FAILURE. Each axis reports PASS, FAIL, UNKNOWN, BLOCKED, NOT_APPLICABLE or NOT_RUN with evidence. An empty work window is not automatic success.

Use finite action/retry/depth bounds. A semantic frontier fingerprint excludes cosmetic revisions and timestamps, but includes effective meanings, required obligations, unresolved rivals and relevant evidence. Detect recurring incompatible states and lack of meaningful progress; a fingerprint is not a complete semantic equivalence detector. Escalate only with a justified new mechanism, not repetition. Stop rather than manufacture closure.

### 10. Worked example (domain-neutral)
A contract requires propositions P and Q with traceable support. The parent artifact contains sections A, B and C; A supports P, B independently supports P, C supports Q. Each section and proposition has a stable key and pinned revision. R1 proposes removing B. Capture the candidate, evaluate whether A supplies the required support (including independence if required), and measure the declared cost. If B provides required independent corroboration, reject removal. Otherwise accept only after mapping P to A, Q to C, tombstoning B, preserving its source receipt, and reopening judgments that read B. Removing A and B together fails. R2 might combine A and C while preserving both propositions. R3 might reconstruct the artifact using a different organization. If Q is discovered to lack adequate support, expansion must address it; shortening the artifact cannot resolve that gap. No illustrative digest is presented as a real computed value.

### 11. Deliverable contract
The primary output is the requested artifact in the form its reader requires. Alongside it, every run returns the activation record, keyed table of contents, lookup results, charter, source manifest, registry and receipt references, activation accounting, typed relations and reverse lookup, correspondence/disposition ledger, evaluation evidence, effective and candidate manifests, convergence axes, residuals and next commission. Small runs can consolidate these in one table/file placed after the artifact; complex runs should use durable machine-readable stores. Never include raw credentials. A human or AI can operate the methodology; no model, provider or programming language is required.

#### 11.1 Output discipline
The invariants, layers, operations and domains are obligations on the reasoning, not the outline of the deliverable.
- **Shape.** The artifact MUST NOT be structured as per-invariant, per-layer or per-domain headings or slots unless the deliverable is itself about this methodology. The ledger MUST NOT be interleaved with the artifact.
- **Activation.** Activation MUST be sparse and justified. A cell is activated only if it changes what is written or decided; otherwise record EXCLUDE with a reason. An activation in which every cell is ACTIVATE is presumptively defective and MUST be redone before writing.
- **Swap test.** An entry that would read equally well under a different invariant, layer or domain label is filler. Remove it, or move it to the one place it belongs.
- **Templates.** Questions or prompts produced by substituting a noun into a fixed template are not enumeration.
- **Sentences.** An operation that cannot be stated as a sentence with a subject and a consequence has not been performed. Slash-delimited tuples do not discharge a cell.
- **Names.** Imported identifiers and domain names MUST be used verbatim (Topology, Recoverability). A renamed domain is identity drift.
- **Keys and links.** Keys, digests, rulings and receipt links MUST NOT appear unless they were computed or verified.
- **Caveats.** State each limitation once, where it applies.

### 11.2 Interoperate with Trismegistus

When requested, freeze the before and after snapshots. Pass the original obligations, candidate, source receipts, unresolved items and predicate revisions to the comparison operator. Only its coordinator sees the full crosswalk before independent reconstruction. Import findings under their original keys. Reopen affected nodes under §0 and check the changed boundary again. A successful comparison does not authorize contraction or Tier 3.

### 12. Provenance and unresolved design decisions
Expansion architecture and identity/revision conventions inherit the earlier Enumerative Cascading Tier Algorithm (especially sections 7, 13–16) and the established Triple Hecate discussion. Reduction architecture follows the author's correction: all three reductive orders in Tier 1; five invariants in Tier 2; domain-specific Tier 3 intentionally unprovided. Mandatory raw receipt capture, explicit cross-mode correspondence, commit gates and cost comparison formalize the combined design and are proposed additions, not claims of verbatim recovery of an earlier receipt specification. The precise software Tier 3 catalogue should be imported from its existing authoritative artifact when needed; no new reductive domain profile is invented. This document is a usable proposed specification, not a verified implementation or proof of convergence. Version 0.2.1 adds §11.1 after an observed failure in which a run rendered every invariant, layer and domain as a filled slot in the deliverable: 168 of 168 cells activated, templated prompts, slash-tuples, renamed domains and method scaffolding in a product specification. Version 0.2.2 adds §1.1: the same failure also had an execution cause, namely treating each rung of each tier as a one-to-one obligation. Version 0.2.3 makes the order of the five invariants normative. They form a sequential pipeline on one artifact, each consuming the previous output (E-T1). This supersedes the earlier statements that their prose order is not a runtime sequence (three-tier doctrine §1; ECTA §4), which had let runs pose each invariant as an independent question. Those statements remain in their historical records and no longer govern. Its own next adjudication should test receipt loss, ambiguous identity, merged claims, stale judgments, jointly unsafe deletion, cost tradeoffs, unauthorized charter mutation and premature convergence.


Version 0.2.4 makes hashkey activation explicit at entry, resumption and handoff. It adds a round-trip lookup gate and an example of evidence preserved across lowering and reduction. The identity scheme is unchanged.

Version 0.3.0 establishes default expansion with Tiers 1 and 2, separate opt-ins for contraction and Tier 3, and corpus-specific profile derivation. This supersedes older activation guidance, including §4.1 of the legacy three-tier doctrine. The software categories and imported keys retain their identities.
