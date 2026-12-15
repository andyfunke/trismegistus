# Trismegistus

> That which is derived from above must be independently recoverable from below.

**Did the thing you built still mean what you asked for?** Give Trismegistus the original and the result. It tells you what survived, what disappeared and what was added.

[Quick manual](MAN.md) · [Specification](trismegistus.md) · [Skill](skills/trismegistus/SKILL.md)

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

## Which one do I use?

| Your situation | Ask for |
|---|---|
| I have a rough idea. What am I missing? | Triple Hecate EXPAND |
| My spec is bloated. What can I safely remove? | Triple Hecate CONTRACT with a preservation rule and cost |
| I have a spec and code. Where do they disagree? | Trismegistus |
| Turn these notes into a spec and check that nothing important changed. | Triple Hecate, then Trismegistus |

## Run both operators together

Triple Hecate builds or revises an artifact. Trismegistus checks whether a reader can recover the original obligations from the result. The same piece of work can need both.

1. **Build.** Ask Triple Hecate to expand a brief into a specification. Freeze the brief, specification and ledger separately.
2. **Check.** Ask Trismegistus to compare them. A fresh reader receives the specification alone. The coordinator compares the frozen reconstruction with the brief and identifies missing, changed and added claims.
3. **Repair if authorized.** Send disputed keys, counterexamples and affected passages back to Triple Hecate. Preserve the original and unaffected evidence. Recheck the resulting change with Trismegistus.

The Trismegistus skill includes a pinned Triple Hecate specification and its software categories. One install supports this workflow. The standalone Triple Hecate plugin provides its own invocation. Both use one registry. Installing both does not run both automatically.

Triple Hecate defaults to **EXPAND Tiers 1 + 2**. CONTRACT and Tier 3 each require an explicit request. Building a custom Tier 3 takes an explicit EXPAND then CONTRACT pass over the corpus using Tiers 1 and 2. Apply the resulting matrix only when requested.

## Install or use directly

For Claude Code, install this repository as a plugin.

```bash
claude plugin marketplace add andyfunke/trismegistus
claude plugin install trismegistus@trismegistus
```

For a skill loader that reads `SKILL.md`, copy the entire [trismegistus folder](skills/trismegistus), including its references and script. For an ordinary chat, attach [trismegistus.md](trismegistus.md) and the two artifacts. For a combined chat run also attach [triple_hecate.md](skills/trismegistus/references/triple_hecate.md).

> Trismegistus. Compare the attached ticket with the policy. Reconstruct the ticket in isolation if possible. Flag changed triggers, deadlines and exceptions. Give me the smallest correction and a case that would catch the error.

The skill supplies instructions. It cannot guarantee a fresh context or an independent reviewer. The [specification](trismegistus.md) defines how to report those limits and preserve evidence. [Bundled sources and attribution](NOTICE.md).
