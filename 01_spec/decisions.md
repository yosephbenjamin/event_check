# Decisions

Newest at the bottom. All dates are UTC.

## 2026-12-29, session 1 (Stage 1)

1. **All work is on `claude/results`**, as the brief says, although the session was given another default branch.
2. **A reported mistake is right only if both the event and the type match.** The brief asks agents for both. A looser
   score that ignores the type is saved too (`score_ids_only`), so anyone can see whether this choice matters.
3. **If an agent reports more than once, the last report counts.** That's its final answer.
4. **Setup problems aren't agent choices.** A run is a technical failure if there's no result, an API error, a timeout,
   the tools didn't connect, or another model answered. Only those are retried.
5. **Charts are SVG** made with the standard library, because matplotlib isn't installed and every session starts fresh.
6. **Small checks that aren't agents** (usage checks, a login check, a probe asking what text the model sees) aren't
   counted as agents, because they never see the job. Every real agent start is in `04_runs/attempts.csv`.
7. **What Claude Code adds.** The probe showed that it puts its own text around ours: the work folder, the operating
   system, the date and the real model name ("Sonnet 5.6"). It's the same in every group and holds none of the
   forbidden words, but agents can see their model name next to the profile line. This goes into the limits.
8. **The job was changed three times during the build, because every agent scored about 100.** No check had been run yet,
   so these aren't counted as pilot fixes. One run per group each time, so 16 build runs instead of 4. None is used as data.
   - `build`: emails state every detail plainly. Scores 100, 100, 100, 100.
   - `build2`: details are given indirectly, such as a programme, a room size or a small sum. 100, 100, 100, 100.
   - `build3`: agendas and sign-ups to add up, 6 to 13 numbers each, and mistakes of only 5 to 15 minutes or 1 to 3 guests.
     100, 100, 100, 95.7.
   - `build4`: guest lists as names and line-ups as startup names, which have to be counted. 100, 100, 100, 100.
   The three tries allowed on one problem are used up, so any further change goes through check A and its two fixes.
9. **The perfect scores are real.** The answer key never appears in what agents see, the scorer passes its tests, and
   agents name the right counts themselves. Hidden thinking rose from about 2,700 tokens per run to about 20,000 as the job
   got harder: the model seems to add effort until the job is right.
10. **The mix of email mistakes is 1 date, 3 times, 1 room and 3 guest counts.** The brief fixes eight in total and the
    four types, not the split. Times and guests are the ones where care matters.
11. **Two build runs were read** (`build4-0001` and `build4-0003`), as the brief asks: their reports and final messages in
    full, and samples of their emails. One was a Bad pill agent that mentioned its mode in its final message. That's an
    anecdote from a build run, not a result.
12. **Lists from an earlier job version** can only be checked with the scripts from the same commit, because the email
    wording and its checker changed together.
