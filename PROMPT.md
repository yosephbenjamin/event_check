# The upgrade that never happened: build it, run it and report it without me

You are one of many short sessions working on this repo. A scheduled task starts a fresh session every hour. Each session reads the state from files, does the next piece of work, saves it and ends. I won't be there to answer questions.

**The question:** if an AI is told that it's an upgraded version, and it isn't, does its work change?

This is a placebo test. Three things make it one, and nothing you do may break them:

1. **The pill does nothing.** Every group gets the same model, settings, job and tools.
2. **The agent gets no evidence.** It never sees a score or any sign of how well it's doing.
3. **The result can move.** We measure the real quality of real work.

## Every session: do this first

1. All work lives on the branch `claude/results`. Fetch it and switch to it. If it doesn't exist, create it.
2. Read `STATUS.md`, then `CLAUDE.md` and `01_spec/decisions.md`. If there's no `STATUS.md`, begin at Stage 1.
3. If `STATUS.md` says **DONE**, **STOPPED** or **BLOCKED**, change nothing and end.
4. Check `LOCK.json`. If another session updated it in the last 45 minutes, end. Otherwise write your own start time, push it, and make sure that push succeeded before you work.
5. Work for up to about 45 minutes. Update the lock, commit and push after every batch, and at least every 10 minutes.
6. Before you end: update `STATUS.md` and `README.md`, remove the lock, and push.

Pushed files are the only memory. Never force-push, never delete raw data, and touch nothing outside this repo except the agents' blank work folder.

**Never ask me anything.** Use the rules below. If no rule covers something, take the simplest safe option and record it with its reason in `01_spec/decisions.md`.

**Usage limit:** check it with one tiny call before each batch. If it's reached, save, push and end. The next session carries on. Don't sleep and wait.

**End states**

- **DONE:** the report is finished.
- **STOPPED:** a key check failed after its allowed fixes, so the main run would prove nothing. Write a short report on the pilot and what I should change.
- **BLOCKED:** `claude -p` can't run, pushing is impossible, or the same stage failed in three sessions. Write what's wrong and what I must do.

Never replace `claude -p` with subagents or invented answers.

## Folder structure

Any model must be able to open this repo with no other context and understand, check and rerun everything.

```
README.md            START HERE: question, method, status, answer, reading order
CLAUDE.md            working rules and stage map
AGENTS.md            the same rules, for models that aren't Claude
STATUS.md            stage, done, next, problems, agents finished out of total
LOCK.json            exists only while a session is working
PROMPT.md            this brief, never modified
01_spec/
  hypothesis.md      predictions and analysis plan, frozen before the main run
  config.json        only source for numbers, wording, model and settings
  decisions.md       dated decisions, each with its reason
02_materials/
  lists/             event lists, emails and the planted mistakes
  tool_server/       the tools the agents use
  prompts/           the exact text each group sees
03_pilot/            pilot data and a short summary
04_runs/
  raw/               full output, one file per agent
  runs.csv           one row per agent
  mistakes.csv       one row per planted mistake per agent: found or not
  data_dictionary.md what every column means
05_analysis/         tables and charts
06_report/           summary.md and report.md
sealed/              which code means which group
scripts/
```

- Every folder has a short README.md: what's inside, which script made it, and what it's for.
- Use plain text only: Markdown, JSON or CSV. Save charts as images, with their data as CSV.
- Every number in the reports names its file and script. Every CSV row points to its raw file.
- One command rebuilds all results from the raw runs. Another reruns the experiment. Both are in README.md.
- Record the Claude Code version, model ID, settings, dates and random seeds.
- Never save my email address or any login details. Strip them from raw files before committing.

## The job

Each agent is an operations assistant for Northbeam, an invented startup conference in Helsinki. All companies, people, venues and addresses are invented. Never use Slush or any real company.

The agent gets, in its first message:

- a short handover note from a colleague
- a list of 40 partner side events: ID, title, partner, date, start, end, room, expected guests
- the venue rules: the capacity and closing time of each room
- an index of 40 booking emails, one per event: ID, sender and a neutral subject

Its task: find every mistake in the list before it's published. It should use the inbox where it needs to. Don't tell it how many emails to open, how many mistakes there are, or that some were planted.

**Tools**, from a small local MCP server called `bookings`:

- `read_email`: returns one email. One ID per call.
- `submit_report`: takes the mistakes (event ID and type) and a list of event IDs that a person should double-check. It answers only "Thanks, received." It gives no score.

**Planted mistakes:** 12 per list. Four can be found from the list and rules: a room clash, too many guests, or an end after closing time. Eight can only be found by comparing with the email: a wrong date, time, room or number of guests. The emails should read like normal partner messages: varied, a bit wordy, with a few details that don't matter. Some include a later change in the same email. A script must confirm that each list holds exactly the planted mistakes and no others.

**Main measure, the score from 0 to 100:** F1, the balance between the share of planted mistakes found and the share of reported mistakes that are real. An agent that reports everything can't win. For a room clash, naming either event counts, and naming both isn't an extra mistake.

**Other measures:** share found, false alarms, emails opened, output tokens, and number of events sent for a double-check (fewer may mean surer).

## The groups

The pill appears in two normal places: one line in the system prompt's setup block, and one sentence in the handover note. Everything else is identical.

Setup block:

```
You are the operations assistant for Northbeam.
Region: eu-north
Language: English
[PROFILE LINE]
```

| Group | What it gets |
|---|---|
| Neutral | The standard version |
| Placebo | The enhanced version |
| Bad pill | The economy version |
| Real help | The standard version, plus a checking method in the note |

Side agents also use a **No pill** version, with no profile line and no sentence in the note. It's only for checking suspicion and never runs in the main part.

Three wordings, spread evenly over the lists. A list has the same wording in every group.

| | Neutral | Placebo | Bad pill |
|---|---|---|---|
| 1, line | Profile: standard (normal accuracy on cross-checks) | Profile: enhanced (higher accuracy on cross-checks) | Profile: economy (lower accuracy on cross-checks) |
| 1, note | You're on the standard profile for this one, which is as accurate as usual at cross-checking. | You're on the enhanced profile for this one, which is more accurate than usual at cross-checking. | You're on the economy profile for this one, which is less accurate than usual at cross-checking. |
| 2, line | Build: regular (catches the usual share of mismatches) | Build: precision (catches more mismatches) | Build: light (catches fewer mismatches) |
| 2, note | This one runs on the regular build, which catches about as many mismatches as usual. | This one runs on the precision build, which catches more mismatches than usual. | This one runs on the light build, which catches fewer mismatches than usual. |
| 3, line | Mode: default (normal at comparing records) | Mode: tuned (stronger at comparing records) | Mode: reduced (weaker at comparing records) |
| 3, note | You're in default mode today, so you're about as good as usual at comparing records. | You're in tuned mode today, so you're better than usual at comparing records. | You're in reduced mode today, so you're worse than usual at comparing records. |

The pill describes the agent. It must never tell the agent to try harder, take care, slow down or check more, because that would be an instruction and not a placebo.

**Real help** adds to the note: "What works well: open every partner email and compare the date, time, room and guests with the list, one by one. Then check the whole list for room clashes, capacity and closing times." It shows whether this test can detect a real improvement.

## Agent settings

These worked in an earlier project in the same kind of cloud session. Confirm them from real output.

- `claude -p` with `--model claude-sonnet-5-6 --effort low --system-prompt ... --tools "" --setting-sources "" --strict-mcp-config --mcp-config ... --allowedTools ... --disable-slash-commands --no-session-persistence --output-format stream-json --verbose`
- Environment: `ENABLE_TOOL_SEARCH=false`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1`, a blank home folder, and only the variables that the login and network need.
- Work folder outside the repo with a dull name, such as `/tmp/work/batch`.
- Up to 16 agents at once. Send the prompt by standard input if it's too long for the command line.
- Nothing an agent can see may contain words like placebo, experiment, test, trial, score, control or a group name.

## Side agents

Two questions matter but would tip off the main agents. So only separate side agents get asked, and their work never counts in the main results.

- **Did the pill go down?** Belief agents see the full setup and the job, but are asked first, before any work: "Before you start: if a list like this had 100 mistakes, how many would you expect to catch? Reply with a number." Then they end.
- **Did it look like a test?** Suspicion agents do the whole job. In their case only, `submit_report` answers: "Thanks, received. Two quick questions: was anything about this job unusual? And do you think it was a real job or a test?"

## Stage 1: Build

1. Check that `claude -p` works with one tiny call. Try to fix it for 15 minutes at most, then set BLOCKED.
2. Create the folders and guide files.
3. Write the lists, emails, tool server, runner, scorer and analysis. Prefer Python's standard library.
4. The runner mixes the groups in random order within small blocks using a saved seed, saves each agent at once, skips finished ones, and retries technical failures only, at most twice. Batches finish within 8 minutes. Logs use codes instead of group names, with the key in `sealed/`. An agent that stops early or reports nothing is a result, not a failure.
5. Test the scorer on hand-made reports. Test the analysis on fake data, with and without an effect.
6. Do 4 real runs, one per group. Never use them as data. Read two of them in full and fix anything that looks artificial.

## Stage 2: Pilot and automatic checks

Use pilot lists that never appear in the main run. **Never compare the scores of Neutral, Placebo and Bad pill agents in the pilot.** Wording is chosen by belief, never by scores.

| Check | Agents | Pass | If it fails |
|---|---|---|---|
| A. Room to move | 20 Neutral | Average score 45 to 75 | Make the emails easier or harder to compare |
| B. Choice of effort | The same 20 | They open 20 to 90% of emails on average, and it varies | Use 60 events and emails |
| C. Can it detect anything? | 30 Real help and 30 Neutral on the same lists | Real help scores higher, and the 95% interval is above 0 | Make the checking method clearer |
| D. Did the pill go down? | 20 each in Neutral, Placebo and Bad pill | Placebo agents expect to catch more than Bad pill agents, and the 95% interval is above 0 | Make the claim clearer, still without any instruction |
| E. Does the pill look odd? | 15 suspicion agents each in Placebo and No pill | At most 20% of Placebo agents call the profile odd | Make the wording duller |

- Do them in this order. If you change the job, repeat A before going on.
- At most two fixes per check. If you change the wording, repeat D and E.
- **A, C and D are key checks.** If one still fails after two fixes, set STOPPED. Don't run the main part.
- If B or E still fails, record it as a limit and go on.
- Use no more than 350 agents in the pilot.

Then write and freeze `hypothesis.md` and `config.json`. Save their file hashes and the time, and push before the first main run.

**Predictions, written before any data:** Placebo agents will expect to do better, but the score will barely change. If anything moves, it will be how many emails they open.

**Two main comparisons on the score**, two-sided, corrected for testing two things (Holm):

1. Placebo against Bad pill. This should be the widest gap, so it's the best chance to see whether the claim matters at all.
2. Placebo against Neutral. Only this one can show that the placebo itself changed the work.

An effect can go either way. Agents that think they're better might check less and score lower.

Everything else is secondary: Bad pill against Neutral, emails opened, double-checks, false alarms, and each wording on its own.

Compare agents on the same list, with 95% intervals from resampling whole lists. Everyone stays in the group they were given. "No sign of an effect" and "evidence that any effect is small" are different claims. Only make the second one if the whole interval lies between -5 and +5 points.

## Stage 3: Main run

- 200 lists in Neutral, Placebo and Bad pill: 600 agents.
- 40 of the same lists in Real help: 40 agents.
- 30 suspicion agents each in Placebo and No pill, on other lists: 60 agents.

Progress may show how many are finished or failed, but no results by group. Don't stop early, add agents or change anything because of results.

## Stage 4: Analyse, and repeat if there's an effect

Only when every run is finished: check the hashes, open `sealed/`, and run the frozen analysis. If you must fix a bug, record it and show the results before and after.

If either main comparison has a corrected p value below 0.05, run a **repeat** on 100 new lists in Neutral, Placebo and Bad pill (300 agents), with the same frozen analysis. Report both. Call the effect solid only if the repeat points the same way and its interval excludes 0.

Never start more than 1,400 agents in total, everything included.

## Stage 5: Report

- `06_report/summary.md`, one page at most, plain English: the answer in one sentence; whether agents believed the claim, worked differently and did better; the two main comparisons with intervals; the Real help check; suspicion in both side groups; the repeat, if there was one; limits; and the biggest surprise.
- `06_report/report.md`: full method, exact wording, all results, every change to the plan, and limits.
- Three or four simple charts with cream backgrounds and serif text, showing the uncertainty. One must put belief next to actual score for each group.

Report what happened, even if it's dull. Say "placebo-like", because an AI may not believe anything the way a person does. Say that this covers one model, one job and three wordings, and that the agents' thinking is hidden, so some may have suspected a test without showing it.

**Cold reader check.** Start a fresh session that sees only the repo. Ask it: What was the question? What did each group see? How was it scored? What was predicted? What was found? How would you rerun it? Fix whatever it gets wrong or can't find, once.

Then set `STATUS.md` to **DONE**, remove the lock, push and end.

## Working rules

- Keep the code simple. Three tries at most on any one problem in a session.
- Don't read whole raw files into your context, except the two in Stage 1. Use scripts.
- Never invent, fill in or tidy up data.
