# Megistus

**Megistus** and **Trismegistus** invoke the same procedure. Both [megistus](https://github.com/andyfunke/megistus) and [trismegistus](https://github.com/andyfunke/trismegistus) reach this repository.

With both skill directories installed, use `$megistus` or `$trismegistus` in Codex. The Claude plugin retains its existing namespace and exposes `/trismegistus:megistus` and `/trismegistus:trismegistus`. The installation identifier stays `trismegistus` for compatibility. Older packages containing only the original skill need an update.

Megistus is a method for turning a requirement into tests and code such that every decomposition of work is checked both downward (from the promise to the duties of each part) and upward (from observed behavior back to the claim that the promise held).

It exists because ordinary tests can pass while the program still violates the requirement. A classic case: two callers are waiting for the same answer. The program resumes one of them twice and never resumes the other. Every test that only counts deliveries still passes.

## The Bidirectional Check

Given a top-level promise \(P\), the method requires two directions of reasoning that must agree.

**Downward (requirement → duties).**  
Decompose the work into components with explicit duties \(D_1, D_2, \ldots\). The decomposition is valid only if  
\[
D_1 \land D_2 \land \cdots \implies P.
\]
If there exists an execution in which every component satisfies its own duty yet \(P\) is false, the decomposition is incomplete. The duties must be strengthened until the implication holds.

**Upward (observations → claim).**  
After an execution, the only evidence available is a set of observations \(O\). From \(O\) alone it must be possible to recover that the duties were fulfilled in a way that entails \(P\). If the recovery fails, the run does not support the claim that the promise held, even if aggregate counters look correct.

The two directions meet at the same point: the duties that were written down must be exactly the duties that can be checked from the log.

### Dispatcher Example (the canonical case)

Promise \(P\): compute a shared answer once; resume every waiting caller exactly once at the step where that caller paused. Either caller may go first.

A weak decomposition that fails the downward check:
- Calculator: produce the answer once.
- Dispatcher: perform exactly two deliveries.

This admits an execution in which one caller is resumed twice and the other never. Aggregate counts match; \(P\) does not.

A sufficient decomposition:
- Calculator: produce the answer once.
- Dispatcher: for each waiting caller \(c\) that paused at step \(s\), resume \(c\) exactly once at step \(s\) with that answer.

**Upward recovery (the matching algorithm).**  
From the execution log construct two collections:

- Wait list \(W = \{(c_i, s_i)\}\) — each caller and the step at which it paused.
- Resume list \(R = \{(c_j, s_j, a_j)\}\) — each resumption, the step at which it continued, and the answer it received.

A pairing is a bijection \(f: W \to R\) such that for every entry  
\[
f(c, s) = (c, s, a)
\]
where \(a\) is the computed answer. If such a bijection exists (both collections can be completely crossed off), then every waiter was resumed exactly once at its own pause point with the correct answer, and the promise held on this run. A missing caller leaves an element in \(W\); a duplicate leaves an element in \(R\).

The pairing is independent of scheduling order. The same matching is obtained regardless of which caller is resumed first.

This is the literal bidirectional algorithm: downward, write duties that imply the promise; upward, recover a perfect matching from the log that witnesses those duties. Aggregate counters are insufficient because they discard the association between caller and pause step.

## Testgen

Before implementation, the agent must produce a test suite that distinguishes correct behavior from plausible failures of the upward check.

For any claim “the answer was \(X\)”, the suite must include cases where \(X\) is false. A component that ignores the computed answer and always returns a constant must fail. The tests must also permit either waiter to be resumed first, so that order-dependent bugs are not masked by a fixed schedule.

The resulting suite is the concrete form of the upward recovery: if the tests pass, the matching described above succeeds for every generated case.

## Usage

Give the agent a requirement of the form:

> Write a dispatcher that computes a shared answer once. Resume each waiting caller exactly once at the step where it paused. Either caller may go first. Write the tests first and exhibit a bug that merely counting deliveries would miss.

Request “Testgen only” to inspect the suite before any implementation is written. The agent will report what each test expects, what coverage is achieved, and which questions remain open.

## Examples

- `examples/delivery.py` — constructs the wait and resume lists and shows that a count of two deliveries is satisfied by both the correct pairing and the “wake one twice” failure. The matching distinguishes them.
- `examples/testgen.py` — runs 32 cases against a correct dispatcher and against an always-yes dispatcher. The latter passes only the cases whose expected answer is yes.
- `examples/reopen.py` — mutates a shared answer after the first delivery and shows that a second waiter must observe the new value (or the matching fails).

```sh
python3 examples/delivery.py
python3 examples/testgen.py
python3 examples/reopen.py
```

## Installation

Trismegistus is distributed as a plugin that depends on [Supergit](https://github.com/andyfunke/supergit). Supergit records the exact versions of the requirement, the code, and the test results so that the downward and upward artifacts remain paired.

Restart the client after install or update.

**Codex**
```sh
codex plugin marketplace add andyfunke/supergit
codex plugin add trismegistus@supergit
```
Update: `codex plugin marketplace upgrade supergit`

**Claude Code**
```sh
claude plugin install trismegistus --marketplace andyfunke/supergit
```
Enable auto-update under `/plugin → Marketplaces → supergit`, or update immediately with:
```sh
claude plugin marketplace update supergit
claude plugin update trismegistus@supergit
```

**Other skill loaders**  
Attach `trismegistus.md` and the Supergit doctrine reference alongside the requirement. If the client loads `SKILL.md`, copy both `skills/megistus` and `skills/trismegistus` as sibling directories to enable both commands. Each also works independently.

**Legacy / migration**  
Older `trismegistus@trismegistus` or project-local installs: follow the one-time migration in the Supergit repository. Python-only usage requires `pip install -r requirements.txt` inside a virtual environment; see `NOTICE.md` for compatibility notes.

## Specification

The full judgment rules (six ways a claim can be supported or refuted from a single run) are in [`trismegistus.md`](trismegistus.md). The short operational summary is in [`MAN.md`](MAN.md).

The method is complete when, for every requirement that is given to it, the duties written downward are exactly the duties that can be recovered upward by a finite check on the execution log.
