# Trismegistus

> That which is derived from above must be independently recoverable from below.

**Trismegistus lowers a promise and repairs the path back to it.** Testgen exercises the intended behavior before construction. A missing input, an undecidable expected result or a failed join sends a counterexample upward. Repair the smallest responsible premise within authority and recheck every affected consumer. Preserve the original objective.

Start with a requirement alone. Request **Testgen only** to receive a frozen suite, expected outcomes, case coverage and outstanding ambiguities without product edits. See [the six judgments](trismegistus.md#six-judgments-on-one-claim).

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

## Supergit

[Supergit](https://github.com/andyfunke/supergit) owns the [hashkey doctrine](https://github.com/andyfunke/supergit/blob/main/skills/supergit/references/doctrine.md). The installers below bring in Supergit automatically. In a chat, supply the doctrine alongside the operator specification. Marketplace use includes Supergit’s own scripts.

For the optional legacy Python commands, install the shared package in your virtual environment with `python3 -m pip install -r requirements.txt`.

## Install or use directly

For Claude Code, install this repository as a plugin.

```bash
claude plugin install trismegistus --marketplace andyfunke/supergit
```

Enable **Auto-update** once in `/plugin → Marketplaces → supergit` for background updates. For an immediate native update, refresh the catalog and update this plugin.

```sh
claude plugin marketplace update supergit
claude plugin update trismegistus@supergit
```

**Codex marketplace**

```sh
codex plugin marketplace add andyfunke/supergit
codex plugin add trismegistus@supergit
```

For subsequent updates, run `codex plugin marketplace upgrade supergit`.

Each native package includes compatible Supergit files. Restart the client after updating. If you installed `trismegistus@trismegistus` or used a project-local installer, see the [one-time migration instructions](https://github.com/andyfunke/supergit#update-a-dependent-skill).

For a skill loader that reads `SKILL.md`, copy the entire [trismegistus folder](skills/trismegistus), including its references and script. For an ordinary chat, attach [trismegistus.md](trismegistus.md), the Supergit reference and your software requirement.

[Version compatibility](NOTICE.md)

## Exercise Testgen

Run `python3 examples/testgen.py` for the [bounded delivery inventory](examples/testgen.py). Its 32 ordered cases cover two distinct waiters, two stages per waiter, two revisions and two answers. It challenges the consuming callback and changes the inventory itself. The dispatcher predates this example. This is a retrospective demonstration.
