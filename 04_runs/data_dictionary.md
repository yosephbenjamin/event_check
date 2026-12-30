# Data dictionary

## runs.csv (one row per agent; the pilot's `runs_*.csv` have the same columns)
| Column | Meaning |
|---|---|
| agent_id | step and place in the run order |
| step | build, pilot check and round, main or repeat |
| kind | `work` (does the job), `belief` (only answers the question), `suspicion` (does the job, then two questions) |
| list_id, wording | which list, and which of the three wordings |
| code | group code; `sealed/key.json` says which group it is |
| score | F1 from 0 to 100, for `work` agents only |
| found, planted, share_found | planted mistakes found, planted in total, and the share |
| reported, false_alarms | entries reported, and how many match no planted mistake |
| score_ids_only | the same score if the type of mistake is ignored |
| emails_opened, share_opened | different emails opened, and as a share of all emails |
| double_checks | events the agent sent to a person for a second look |
| output_tokens | tokens written, hidden thinking included |
| turns | turns counted by Claude Code (one per tool call, roughly) |
| hit_output_limit | 1 if one reply reached the limit of about 128,000 output tokens, so the agent lost its working and had to go on |
| submitted | 1 if the agent sent a report |
| belief | the number a belief agent gave |
| answer | the full last message of a belief or suspicion agent |
| attempt, started, seconds | which try succeeded, when it began (UTC), how long it took |
| claude_code | Claude Code version |
| raw_file | where the full output is |

## mistakes.csv (one row per planted mistake per agent)
agent_id, list_id, code, raw_file as above; `type` of mistake; `events` it touches; `found` 1 or 0; `email_opened` 1 if the
agent opened the email of an event it touches.

## attempts.csv (one row per start)
started (UTC), agent_id, attempt number, outcome (`ok`, `usage limit`, or the technical error).
