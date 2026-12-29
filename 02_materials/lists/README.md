# lists
One folder per set, one JSON file per list, made by `scripts/make_lists.py SET COUNT` from the seed in `config.json` and
checked by `scripts/check_lists.py SET`. Each file holds the list as published (`events`), the rooms and rules, the emails,
the true bookings and the planted `mistakes` (the answer key). Agents only get the events, rules and emails.

- `build` to `build4`: four versions of the job, used once while building. Not data.
- `p1`, `p2`, ...: pilot lists, one set per round. Never used in the main run.
- `main`, `side`, `repeat`: made after the freeze.

An older set can only be checked with the scripts from the commit that made it, because the email wording changed.
