# GUPPI — case study

GUPPI is a harness for Claude Code: the agent writes the code, and every change goes back to a
decision a human ratified. [Repository](https://github.com/kirMykholap/GUPPI) ·
[README](https://github.com/kirMykholap/GUPPI#readme)

> **TL;DR**
> - Agents act faster than a person can follow. GUPPI turns the order around: the agent shows
>   what it intends to do *before* it works, and I ratify it.
> - Every rule, check and lesson lives in a Markdown vault, and the harness itself is compiled
>   from it. Any line can be traced back to the decision behind it.
> - GUPPI is built with itself. Its own vault is the evidence.

| About 200 sessions | 717 decisions | 409 checks | 324 lessons → 54 Insights |
|:---:|:---:|:---:|:---:|
| since September 2026 | each one ratified | 67 failed before they passed | 22 reopened after a fix |

## 1. The problem

Working with a coding agent always went the same way for me. The first prompt: wow. The third:
something broke, we fixed it. By the tenth, I had no idea what was going on in my own project.
I kept asking the agent to explain what it had changed and why, after the work was done.

I don't see the point in competing with agents at writing code. Deciding what to build, and
answering for it, is not a matter of competition. It is a matter of responsibility. So in
GUPPI, before any work starts, the agent brings a **Case**: the context, the problem, the
options with its recommendation, and what "done" means. I ratify it, change it or put it off.
Understanding comes before the change, not after it.

This does not make my decisions right. Some will be wrong, and section 2 shows one that was.
What GUPPI gives me is a record: a wrong decision can be found, understood and revisited.

## 2. One decision, end to end: Case 895

**The situation.** `case-guppi`, the subagent that builds Cases, kept everything it read in its
context. On a large Case that grew towards about 967,000 tokens. What should happen before it
runs out?

**The fork.** The agent asked nine questions. I took its recommendation on five. On four I went
my own way:

| Agent recommended | I answered |
|---|---|
| A fresh helper rebuilds the Case. | The helper watches its own context, through a hook. |
| A fresh helper takes over the Case. | No. The same helper saves its work, compacts and goes on. |
| A limit of 200,000 tokens. | 400,000, the same as the main session. |
| Build it. | Test the idea first. Build only if it works. |

**What happened next.**

```mermaid
flowchart LR
    A["My design<br/>28 Oct"] --> B["Check written<br/>before any code"]
    B --> C["Test run<br/><b>failed</b>"]
    C --> D["Wrong assumption:<br/>compaction comes<br/>before the limit"]
    D --> E["Check rewritten<br/>Case 896"]
    E --> F["<b>Passed</b><br/>29 Oct"]
    F --> G["Rule updated,<br/>agent file rendered"]
```

My design rested on an assumption about how Claude Code compacts a subagent. The check failed,
because it compacts *before* the limit, not at it. The next day the check was rewritten to what
the test showed, and it passed on the saved transcripts. Then the mechanism was built: the
helper keeps a short working note and reads it first after a compaction. One check is still
open: it waits for the first real compaction in a working session.

**The trail.** Each step left a file that links to the next:
[decision](https://github.com/kirMykholap/GUPPI/blob/main/vault/wiki/decisions/decision-case-895.md) →
[check](https://github.com/kirMykholap/GUPPI/blob/main/vault/wiki/estimates/estimate-case-build-goes-on-after-a-compaction.md) →
[follow-up decision](https://github.com/kirMykholap/GUPPI/blob/main/vault/wiki/decisions/decision-case-896.md) →
[rule](https://github.com/kirMykholap/GUPPI/blob/main/vault/wiki/rules/rule-case-build.md) →
[the agent file that runs](https://github.com/kirMykholap/GUPPI/blob/main/.claude/agents/case-guppi.md).

> **About agreeing.** Across about 1,600 recorded answers, I took the agent's recommendation
> about 88% of the time. A recommendation already rests on hundreds of earlier decisions, and
> the point of a Case is not to argue: it is to see the intent before the work. Case 895 is
> what the other 12% look like.

## 3. Key decisions

| Decision | Instead of | Why |
|---|---|---|
| **The harness is compiled from the vault.** Skills, agents, hooks and `CLAUDE.md` are rendered from rule pages; a hook refuses a hand edit. | Plain prompt files the agent edits when something goes wrong. | An edit to a skill is a decision too. It needs a reason and a history, not just a diff. |
| **I sign exactly what was checked.** A hook writes the checked Case to a file; the agent sends the file and never retypes it. | The agent retyping the Case into the chat. | A retyped Case drifted from the checked one. What I sign must be what was checked. |
| **Problems are not left to my memory.** Lessons are grouped into Insights; a fix that fails reopens its Insight. | Keeping problems in my head or in a to-do list. | A list holds incidents, not patterns, and says nothing when a fixed problem comes back. |
| **"Done" is a page.** Each promise is an Estimate: the Criterion is the ratified Case's text, plus a method and a last result. | "All tests pass" in a final message, or criteria that vanish with the plan. | The promise and its check are one text, so they can't drift apart. |

What stands behind each one:

- **Harness from the vault.** The renderer came first; the guard did not. Three days later a
  Case edited `CLAUDE.md` by hand, and the next render would have silently dropped a sentence I
  had ratified. The check caught it at the next session start, and the guard was added the same
  day. Today 49 rule pages render a harness file.
- **Sign what was checked.** Three attempts, each tested in the clients I actually use. Showing
  the Case through a hook failed: VS Code prints a hook's message line by line, with no
  markdown. Then the agent "fixed" a reference in a retyped Case that it took for a typo.
  Sending a file worked, on desktop and on the phone.
- **Lessons and Insights.** The retyped-Case problem went through this loop twice. It was fixed
  on 27 Sep. A new lesson on 5 Oct matched the same pattern, the librarian reopened the
  Insight by itself, and Case 688 closed the gap the next day.
- **Estimates.** A later Case that changes a promise replaces its Criterion, and the check
  goes back to `pending`. 67 checks failed at least once before they passed.

## 4. What went wrong

- **I stopped understanding the agent.** Its questions were packed with case numbers and its
  own terms. In one session I asked three times for a plain explanation. Now a question opens
  with the mechanism and an example, each option says what will be true after it, and
  `/wait-what` makes "explain it again" a normal step. *The agent wrote for itself; "be clear"
  only holds as a rule with a check.*
- **Too many questions that changed nothing.** Early on, I decided every detail, including
  pure bookkeeping, and agreed to almost all of it. Since Case 1031, the agent settles questions
  of form itself and asks only where options differ in behaviour, cost or what they block. The
  average went from about 4.2 questions per Case to about 2.5 over the 52 Cases since. That is
  an early sign, not a result.
- **The early record lost my choices.** Decisions kept my answers only from 30 Sep. Almost a
  thousand earlier ones record what was decided, but not the options or what I said. *The
  human's choice is the core of the system, and I added it late.*

## 5. Cost

GUPPI is slower and more expensive than plain Claude Code: several rounds of questions per
change, and a subagent per Case. I don't have a figure I would stand behind yet, and a cost
figure means little without a measure of quality next to it.

- **Internal signal:** Insights reopened after a fix. 22 of 54 so far. This counts the failures
  the system caught, not the ones it missed.
- **Next:** an A/B run on SlopCodeBench, plain Claude Code against Claude Code with GUPPI. The
  benchmark measures correctness and code erosion as an agent keeps extending its own code.

Bringing the cost down is open work.
