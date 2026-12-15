# Software engineering categories

Use only on explicit software Tier 3 invocation. Extracted from the Triple Hecate three-tier doctrine, §3. Current activation rules are in triple_hecate.md §0.

## 3. Tier 3 — domain-specific macro-enforcement profile `th:86752cd4b5a14f39a26d`

Tier 3 specializes the generic engine. For software, the objective is to prevent globally incoherent but locally competent implementations. Do not re-teach basic syntax, variable naming or routine framework usage; enforce macro invariants such as hashkey demarcation, typed producer closure, and authority boundaries. The ten-domain candidate profile is not proven exhaustive or irreducible. Alternative profiles may be developed for mathematical or historical research. It is a derived specialization, not necessarily an independent primitive of the theory.

### 3.1 Identity `th:7cf53f6d0ccec5086c86`

Stable identities for consequential entities, immutable revision digests and explicit aliases. Check uniqueness, reference resolution, revision lineage, and identity collision handling. Distinguish identifier equality, content equality and semantic equivalence. Hash tables and indexes implement identity and enumeration jointly.

### 3.2 Topology `th:20dd580aae15ee18c98c`

Typed, directed relationships and scoped dependencies. Every required input binds to a compatible authorized producer or declared external source; merely having one incoming edge is insufficient. Separate hard prerequisites, optional relations, references, feedback, test edges and dynamic edges. Detect cycles at the appropriate phase and scope; independently acyclic projections can conflict when composed.

### 3.3 Contracts `th:edd8d702d7be854cb54c`

At meaningful observable/executable boundaries define input/output/parameter types, preconditions, postconditions, assumptions, permitted side effects, failure paths and acceptance predicates. Preserve hierarchical contracts and inherited obligations. Choose child granularity by independent testability, mutation, fault isolation or authority—not by counting prose steps. Item identity is not a requirement for monolithic scheduling.

### 3.4 State `th:1230bf3b135bc2d67dcb`

Enumerate entity lifecycles, legal transitions, terminal outcomes and prerequisites. Distinguish proposed, accepted, superseded, rejected, invalidated, blocked, deferred and other scoped states. An empty local obligation list cannot waive inherited obligations. Make repeated events idempotent where required; distinguish event history from effective state.

### 3.5 Authority `th:a8653f9d419cdff417d5`

Specify who may propose, verify, adjudicate, approve, revise, execute and publish. External search and model output are candidate evidence, not decision authorities. Source permissions, holdout isolation, write capabilities and owner decisions must be explicit. Parent revisions require declared authority; a runner cannot silently rewrite its own governing contract.

### 3.6 Persistence `th:fc61cb87311acc25fe6a`

Record durable artifacts, versions, content hashes, provenance and retention policies. Preserve source and historical verdicts, allow reproducible effective views, and verify referential integrity. Prevent silent mutation of accepted records. Keep rejected and deferred findings recoverable. Distinguish immutable archival records from mutable operational caches.

### 3.7 Resources `th:13114e10183aea1b55d4`

Declare compute, time, token/context, concurrency, retrieval and escalation budgets. Dense generation is permitted when economically justified; do not confuse feasibility with demonstrated economics. Bound recursion and give exhaustion a typed status. Record actual consumption separately from estimates. Control side effects and resource contention, not only inference cost.

### 3.8 Recoverability `th:17428b80e72afec62ba0`

Contain faults within demarcated units. Support checkpoint/resume, retry policies, versioned rollback or supersession, partial-output preservation and safe failure. Failed admission must not corrupt the accepted architecture. Invalidation should reopen affected descendants without discarding unaffected work. Recovery itself has acceptance and escalation criteria.

### 3.9 Verification `th:3a105bd4ea4b544f6422`

Prefer deterministic checks, proofs and reproducible experiments where applicable; use attributable judgments where not. State test assumptions, domain, oracle, thresholds, uncertainty, falsifiers and failure actions. Model agreement is not proof. Small-space tests can falsify a universal pruning bound but generally cannot prove it. Separate instrument qualification, scientific fit, identifiability and attribution. Do not require successful qualification before authorizing the isolated qualification run.

### 3.10 Composition `th:3ea114c3566dc3d1f245`

Test compatibility of independently accepted contributions, interfaces, authority boundaries, states and inherited invariants. Joint acceptance is not implied by component acceptance. Ensure every contribution receives architectural placement or an explicit non-admission disposition. Re-evaluate composition on revisions, including parent-level obligations. Cross-component and global constraints must survive decomposition.

