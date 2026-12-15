---
name: trismegistus
description: Use when asked for Trismegistus, bidirectional recursive correspondence, or an independent check of what survived a transformation from a source to a result. Works from plain artifacts or a prior comparison ledger.
---

# Trismegistus

Read `references/trismegistus.md`. Default to comparison and proposed fixes. Respect the requested scope and change authority.

1. **Activate hashkeys before reasoning.** Capture inputs, load the parent snapshot or start a fresh ledger, verify pinned evidence and reuse existing keys. Use `scripts/trismegistus_hash.py` for key, revision and receipt hashes. When unavailable use provisional `UNHASHED` references. Never invent digests.
2. **Identify A and B.** What is authoritative? What was derived from it? If one is missing, ask for the missing side unless explicitly asked to build it. Pin what must survive, allowed variation, evidence standard and work bound.
3. **Descend from A.** Extract obligations including conditions, exceptions and combinations. Freeze the expected account.
4. **Ascend from B alone.** Use a fresh reader or isolated context when available and authorized. Withhold A, expectations, findings and revealing backlinks. Keep the private crosswalk with the coordinator. Freeze the answer before comparison. If already exposed, label the result a self-check and leave required independence unresolved. Never simulate a separate reader and claim independence.
5. **Compare both ways.** Account for each obligation and every extra behavior. Report missing evidence separately from contradiction. Give a concrete discriminating case where possible. A passing test only supports the behavior exercised.
6. **Recheck affected work.** With authority, repair the smallest responsible unit, retain the old evidence and revisit dependent boundaries. Stop at the declared limit or unresolved blocker. Report the reason.
7. **Lead with the differences.** Show intended meaning, recovered meaning, verdict, evidence and next action. Put the index and receipts alongside the result. Verify exact-key lookup from index to node to receipt associations and back, including earlier passes.

## Starting without prior work

Use only this skill and the supplied evidence. Start a local ledger as described in the bundled specification. A prior registry is optional. If asked to draft B, preserve it as a separate candidate and disclose the drafter's exposure to A. Never claim a blind reconstruction from that same context. If only B is supplied, report the reconstructed claims and leave correspondence open until A is available.
