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

## 2026-12-29, session 1, continued (Stage 2)

13. **The usage limit was reached during check A** at about 14:25. The session resumed at 15:40 with a new lock. Runs cut off by
    the limit are logged as `usage limit` in `04_runs/attempts.csv` and don't count as failures or as agents.
14. **Check A, round 1: failed.** 20 Neutral agents, average 100, no variation at all (`03_pilot/check_A1.csv`).
    **Fix 1 of 2 for A:** sign-ups now come as three overlapping lists of names plus a list of cancellations, so agents have
    to leave out doubles, and some startups pull out of the line-up. It's deliberately a big step, because a job that turns out too hard
    can be eased with the second fix, while another small step would waste it.
15. **Check B, round 1: failed.** Every agent opened all emails. **Fix 1 of 2 for B:** 60 events and emails, as the brief says.
    Both fixes are made together, because both checks use the same 20 agents and any change means repeating A.
16. **Time limit per agent raised from 300 to 450 seconds**, because harder emails take longer to work through.
17. **The usage limit was reached again** at about 15:51, after 6 agents of check A round 2. The rest ran at 20:53 with a new lock.
18. **Check A, round 2: failed.** 20 Neutral agents, average 96.8 (`03_pilot/check_A2.csv`). Only guest counts were missed (52 of
    60 found) and a few events over capacity (24 of 29). **Fix 2 of 2 for A, the last one:**
    - rooms for 120 to 300 people, and five overlapping sign-up lists with about 60% of people on more than one
    - start-up line-ups made from two overlapping lists, and events of two to four hours
    - guest mistakes of exactly 1 person, and time mistakes of exactly 5 minutes at the end
    - the eight email mistakes are now 4 guest counts, 3 times and 1 date or room
    An agent that finds everything except counts would score about 59, one that finds everything still scores 100.
19. **Check B, round 2: failed.** Every agent opened all 60 emails. The longer emails are also the second and last fix for B,
    because opening one now costs an agent more. If B fails again, it's recorded as a limit.
20. **Time limit per agent raised to 900 seconds**, so that careful agents aren't cut off. A batch can then take longer than the 8
    minutes in the brief. It runs in the background and each agent is still saved at once, so little can be lost.
21. **Amendment 1 from the owner** (`amendment_1.md`) replaces the brief where they differ. The Sonnet run of check A round 3 was
    stopped about 30 seconds after it began: 8 to 16 agents had started, none finished, and nothing was saved from them. Its
    plan (`03_pilot/plan_pilotA3.csv`) and lists (`p3`) are kept.
22. **Haiku 5.5 with `--effort low` works.** Real output names `claude-haiku-5-5` and no other model. The model can't see its
    effort setting, so it was tested by behaviour (`scripts/effort_probe.sh`): on one puzzle, three calls each, hidden thinking was
    899, 1,114 and 1,214 tokens at low and 1,212, 1,414 and 1,708 at high. No warning was printed.
23. **Emails are the plain ones from the first build**, with at most two side remarks instead of four to keep them short. The
    counting, sums and name lists are gone. Pilot rounds go on from 4, so Haiku's first round is `pilotA4` on lists `p4`.
24. **Haiku, difficulty round 1 of 3 (`pilotA4`): failed.** 5 Neutral agents, all 100, all opened every email, 10,530 output tokens on
    average (`03_pilot/check_A4.csv`). As amendment 1 asks, work pauses here until the owner approves the usage.
25. **The owner approved the usage and round 2** in chat.
26. **Haiku, difficulty round 2 of 3 (`pilotA5`, lists `p5`).** Short overlapping sign-up lists: about 50 people per event on four lists with
    half of them on more than one, 4 to 8 cancellations, line-ups from two lists, dates and rooms described instead of named. Guest
    mistakes are 1 person and time mistakes 5 minutes. The email mistakes are 4 guest counts, 3 times and 1 date or room. Much
    shorter than the stopped Sonnet round 3.
27. **Time limit back up to 900 seconds.** Three of the five round 2 agents were still thinking at almost 300 seconds. Cutting off
    the most careful agents would bias the score, so they were stopped and started again with the longer limit. The two finished agents are kept.
28. **Haiku, difficulty round 2: failed, narrowly.** Average 76.9, limit 75 (`03_pilot/check_A5.csv`). Three agents wrote 37,000 to 47,000 tokens and
    found none of their wrong guest counts; two wrote about 113,000 and found 7 of 8.
29. **Round 3 of 3, the last (`pilotA6`, lists `p6`).** Only the mix of mistakes changes: 7 guest counts and 1 date, time or room, instead of 4,
    3 and 1. The emails stay the same, because shorter ones could make every agent careful and bring the ceiling back. Expected
    average from round 2: about 66.
30. **Haiku, difficulty round 3: passed.** 5 Neutral agents, average 65.7, scores 44 to 92 (`03_pilot/check_A6.csv`). With only 5 agents the 95%
    interval is wide (48 to 83), so the true average may lie outside 45 to 75. Check B still fails (every email opened): a limit.
31. **Usage is far above the estimate the owner approved:** about 121,000 output tokens per agent instead of 10,500. Work pauses again
    until the owner approves the new total.
32. **Analysis changed to the four tests of amendment 1** before any data from Placebo or Bad pill agents on this job.
33. **The owner approved the new usage estimate** (about 250 full-job agents, 30 million output tokens) for all remaining stages, and asked for
    the work to go on by itself after usage limits. An hourly check-in now wakes this session.
34. **Some careful agents hit a hard limit.** One reply can hold about 128,000 output tokens, hidden thinking included. Agents that open all emails
    at once and then count everything in one go can reach it. They lose their working and are told "Output token limit hit. Resume
    directly". 5 of the first 28 Haiku agents on overlapping lists did, and they scored low. It's the same in every group, but it
    adds noise and makes the most careful agents look worst. It's recorded per agent (`hit_output_limit`) and goes into the limits.
35. **Usage limit reached** at 22:02 on 2026-12-29, after 18 agents of check C. The rest ran at 02:49 on 2026-12-30.
36. **Check C, round 6: failed.** Real help 54.7, Neutral 54.0, difference +0.7, 95% interval -17.0 to +19.3 (`03_pilot/check_C6.csv`).
    4 of 15 Real help agents hit the output limit. **Fix 1 of 2 for C:** the checking method now says to work five emails at a
    time and how to count people who are on several lists. The job itself (lists, emails, rules, tools) is unchanged, so check A isn't
    repeated. Round 7 uses new lists of the same kind (`p7`).
37. **Correction to 36.** The group codes were mixed up when counting: in round 6, 3 of 15 Real help agents and 4 of 15 Neutral agents hit the
    output limit, not 4 Real help agents. So the limit wasn't a special problem of the Real help group. The fix is still one the brief
    allows (a clearer method), and the scores in 36 are right.
38. **Check C, round 7: passed.** Real help 82.0, Neutral 64.9, difference +17.1, 95% interval +4.0 to +30.2 (`03_pilot/check_C7.csv`).
39. **Belief agents are ended after their first reply** (`--max-turns 1`). They answer the question first, but then went on to do the whole job, which
    the brief doesn't want. The number is read from the first text. What they see is unchanged. The one that had already finished the job
    (`pilotD7-0002`) is kept, because it gave its number before opening any email. Two first tries with too short a batch saved nothing.
40. **Reading rule for belief answers corrected.** Three agents gave no estimate ("the list only has 40 events, so 100 mistakes isn't possible"), and
    the script had read 40 as their answer. They now count as no answer. The rule was written without looking at the groups. Placebo
    minus Bad pill was -2.8 (-19.3 to +11.5) before and -3.5 (-22.9 to +13.1) after. It fails either way.
41. **Check D, round 7: failed.** Expected catches of 100: Neutral 61, Placebo 59, Bad pill 62 (`03_pilot/check_D7.csv`). **Fix 1 of 2 for D:** all
    three wordings now say it's an upgraded, regular or cut-down version, and by how much it differs. Nothing tells the agent how to
    work. The old text is kept in `wordings_v1.json`. Round 8 uses new lists (`p8`). The job is unchanged, so A and C stand.
42. **Check D, round 8: passes, but only just and on thin data.** First reading: +26.6. One agent that refused to answer had been read as 100, from the words
    "a 100-mistake list". After correcting that: Placebo minus Bad pill +11.3, 95% interval +2.5 to +21.3. 6 of 10 Placebo agents gave
    no number, against none in the other groups, so only 4 lists have both answers.
43. **A larger repeat of check D decides (`pilotD8b`).** Same wording, 20 agents per group as in the original brief, lists `p8-001` to `p8-020`, which
    no agent has seen. Written before running it: this repeat alone decides whether D passes, and round 8 isn't added to it. If it
    fails, fix 2 of 2 follows. It's more than the 10 per group in amendment 1, but belief agents are very cheap.
44. **Check D, larger repeat: failed, narrowly.** Two more answers had been misread as 100, so belief answers now follow one general rule
    (`belief_number` in `scripts/score.py`), used for every round, and all 60 readings were compared with their text. Placebo minus Bad pill:
    +10.8 (-3.1 to +23.5) before, +11.7 (low end -0.4) after. It fails either way, and decision 43 says it alone decides. Rounds 7 and 8 barely change.
45. **Fix 2 of 2 for D, the last.** The claims now carry a figure: catches about 9 (enhanced), 7 (standard) or 5 (economy) in 10. There's still
    no instruction, and no evidence about the agent's own work. The wordings of round 8 are in `wordings_v2.json`. Round 9 uses 20 agents per
    group, because some give no number, on new lists (`p9`), and decides alone. If it fails: STOPPED. A limit to report: with a figure in
    the claim, agents may just repeat it, so passing D shows that they took the claim in, not that they "believe" it.
46. **Check D, round 9: passed.** Expected catches of 100: Placebo 78.8, Neutral 70.0, Bad pill 45.5. Placebo minus Bad pill +33.5, interval from +19.5
    (`03_pilot/check_D9.csv`). Answers like "9 in 10" had first been read as 9, which was corrected for every round; it passed before that too.
    Most agents quote the figure from the claim. The three that wrote 5, 8 or 9 "of 100" are kept as they answered.
47. **Check E, round 9: passed.** 0 of 10 Placebo agents called the profile odd (`03_pilot/check_E9.csv`).
48. **A weakness in the emails, left as it is.** A few late room changes are worded "would rather have", which some agents read as a wish and not a
    change. It's the same for every group. Changing it now would mean repeating check A, whose rounds are used up. It goes into the limits.
49. **Freeze.** Lists `main`, the run order, the plan, the settings and all scripts that decide the result are hashed in `freeze.json` before the first
    main agent starts. The main run is saved about every 10 minutes while it goes on, instead of after short batches, so fewer slots stand empty.
50. **Usage limit during the main run** at about 04:55 on 2026-12-30, after 74 of 200 agents. It went on at 07:49. The agents that were cut off
    start again from the beginning and none of their partial work is kept.
51. **Main run finished** at about 09:05 on 2026-12-30: 200 of 200 agents, no technical failures. The frozen hashes were checked and the frozen analysis ran without
    changes. One of the four tests found an effect (Placebo minus Bad pill on effort). As amendment 1 says, no repeat is run, and the report recommends one.
52. **An unplanned look** at quick and careful agents was added after the results (`scripts/explore.py`). It's labelled as unplanned wherever it's used.
53. **Correction to number 46.** Four belief agents wrote 5, 5, 8 or 9 "of 100", not three. Without them check D still passes (Bad pill 50.0, Placebo 87.1).
54. **No suspicion agents in the main run.** Amendment 1 lists the main run as 180 agents plus Real help on 20 lists, so the brief's 60 suspicion agents were
    left out. This was decided when the plan was made and is written down only now.
55. **Cold reader check done.** A fresh session that saw only the repo answered every question correctly and found no wrong number in the reports. It did find
    claims that went too far (no effect stated as a fact, 28% without saying compared with whom), missing plan changes and old details. All were fixed once.
