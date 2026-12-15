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

[Quick manual](MAN.md) · [Operator specification](trismegistus.md) · [Skill](skills/trismegistus/SKILL.md)

Run the [delivery example](examples/delivery.py) with `python3 examples/delivery.py`. It demonstrates the parent check on in-memory effects. The [dependency experiment](examples/reopen.py) checks selective recomputation against fresh results.

## Standalone use

The skill includes its own specification and optional standard-library hashing utility. It needs no other skill, prior registry or service. A human or coding agent executes the method. The examples demonstrate particular checks.

## Install or use directly

For Claude Code, install this repository as a plugin.

```bash
claude plugin marketplace add andyfunke/trismegistus
claude plugin install trismegistus@trismegistus
```

For a skill loader that reads `SKILL.md`, copy the entire [trismegistus folder](skills/trismegistus), including its references and script. For an ordinary chat, attach [trismegistus.md](trismegistus.md) and your software requirement.

[Version compatibility](NOTICE.md)
