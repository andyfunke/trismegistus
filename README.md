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

## Run a comparison from scratch

1. **Supply the source and the result.** Label them A and B. Specify what matters, such as dates, exceptions or observable behavior. No existing ledger is required.
2. **Reconstruct B in isolation.** Give a fresh reader only B. Ask them to state its rules and quote the evidence for each. Record their answer before revealing A. If the reader already saw A, report a self-check.
3. **Compare in both directions.** Which requirements disappeared or changed? What did B add without support? Give a concrete example of each consequential difference.
4. **Recheck the affected part.** With permission, correct B and repeat the comparison. Keep earlier findings so a later change cannot silently reintroduce the same error.

For a chain such as policy → ticket → code, check each adjacent pair and compare the final behavior against the original policy. This catches changes that accumulate across several small edits.

**Only have A?** Ask for a candidate explicitly, for example “Draft a ticket from this policy, then run Trismegistus on the pair.” Preserve the draft separately. The person who drafted it has seen A and cannot supply a blind reconstruction.

## What you need

The [specification](trismegistus.md) is self-contained. The skill also includes an optional Python 3.8+ hashing helper with no third-party packages. Start a new comparison with plain documents, or bring an existing ledger to reuse prior evidence. No other plugin, repository or hosted service is required.

## Install or use directly

For Claude Code, install this repository as a plugin.

```bash
claude plugin marketplace add andyfunke/trismegistus
claude plugin install trismegistus@trismegistus
```

For a skill loader that reads `SKILL.md`, copy the entire [trismegistus folder](skills/trismegistus), including its references and script. For an ordinary chat, attach [trismegistus.md](trismegistus.md) and the two artifacts.

> Trismegistus. Compare the attached ticket with the policy. Reconstruct the ticket in isolation if possible. Flag changed triggers, deadlines and exceptions. Give me the smallest correction and a case that would catch the error.

The skill supplies instructions. It cannot guarantee a fresh context or an independent reviewer. The [specification](trismegistus.md) defines how to report those limits and preserve evidence. [Version compatibility](NOTICE.md).
