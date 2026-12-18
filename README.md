# Compass regression tests

Headless-browser tests (Python + Playwright + Chrome). They are not needed for the game to run.
Serve the repo folder (`python3 -m http.server 8771`), then run any file with `python3 -u <file>`.

- `ghtest7.py`: fake Supabase leaderboard that the other tests reuse
- `sched_test.py`: one year of dailies; checks no repeats, no hard Lives names Mon–Wed, Brazil ≤ 2% of pins
- `fuzz.py N`: plays N real dailies end to end from Dec 18; fails on any error or "undefined"/"NaN" text
- `diff_test.py`: old build (port 8773) vs new build (8771) must give the same daily answers for 60 days
- `tdd_gauge.py`: no Brazil-history year questions in Gauge
- `v14test.py`: daily with two rivals: crowd lines, end screen, "Today you learned", countdown
- `v10b.py`: async duel, both players. `livetest.py`: live 1v1 (needs the fake realtime `supabase.js` from repo3)
- `settest.py`: practice sets, results screen, mode boards
