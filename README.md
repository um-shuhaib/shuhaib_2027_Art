# SHUHAIB 2027 — GitHub contribution graph art, automated

Text: **SHUHAIB 2027**
Days to commit: **98 days, 5 Jan 2027 to 28 Dec 2027**
No commits on Sundays, Saturdays, or blank days.

## Spacing — fixed

- Letters: 3 squares wide
- Between letters: **2 blank squares**
- Between the words SHUHAIB and 2027: **3 blank squares**
- Letter I is 1 square wide, so the wider spacing still fits in
  GitHub's 53-week graph. Total width: 52 weeks, starting 3 Jan 2027.

Old version had only 1 blank square between letters — that is why
the letters looked joined together.

```
Sun  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
Mon  .##..#.#..#.#..#.#...#...##..#..##..##.###
Tue  #....#.#..#.#..#.#..#.#..#...#.#.#...#...#
Wed  .#...###..#.#..###..###..##..#.#.#...#...#
Thu  ..#..#.#..#.#..#.#..#.#..#..#.#..#...#...#
Fri  ##...#.#..###..#.#..#.#..##..##..###...#..
Sat  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

## Setup — 5 steps

1. Create a new **public** repo on GitHub, e.g. `shuhaib-2027-art`.
   Do not use a fork. Add a README when you create it.
2. Upload all the files in this folder to that repo,
   including the `.github/workflows/daily-art.yml` file.
3. In the repo, go to Settings → Secrets and variables → Actions → New secret.
   Add these two secrets:
   - `ART_NAME` = your GitHub name, e.g. `Shuhaib`
   - `ART_EMAIL` = the email on your GitHub account.
     Use your GitHub noreply email if you want to keep your real email
     private: Settings → Emails on GitHub, it looks like
     `12345678+shuhaib@users.noreply.github.com`
4. Go to Actions → Daily GitHub Art → Run workflow, to test it.
   It will say "Not a pixel day" until 5 Jan 2027, and that is correct.
   To test a real pixel day, run it with a test date locally:
   `ART_EMAIL=... python3 art.py --date 2027-02-08 --dry-run`
5. Leave it alone. It runs every day at 12:00 IST in 2027.
   On a pixel day it makes 1 empty commit and pushes them.
   On other days it does nothing.

## The exact days

- January: 5, 8, 11, 13, 15, 18, 21
- February: 8, 9, 10, 11, 12, 17, 22, 23, 24, 25, 26
- March: 15, 16, 17, 18, 19, 26, 29, 30, 31
- April: 1, 2, 19, 20, 21, 22, 23, 28
- May: 3, 4, 5, 6, 7, 25, 26, 27, 28, 31
- June: 2, 8, 9, 10, 11, 28, 29, 30
- July: 1, 2, 19, 20, 21, 22, 23, 26, 28, 30
- August: 3, 5
- September: 2, 3, 6, 8, 10, 13, 14, 17
- October: 5, 6, 7, 8, 11, 15, 18, 19, 20, 21
- November: 11, 12, 15, 17, 19, 22, 23, 26
- December: 13, 20, 22, 23, 24, 27, 28

Full list is in `pixel-days.json`.

## Important

- The commits must be on the repo's default branch, and the email
  in `ART_EMAIL` must match your GitHub account, or GitHub will not
  count them on your graph.
- Do not run it in 2026 with 2027 dates. Future-dated commits may
  not count. The Action only commits on the day itself, in 2027.
- 1 commit per day = dark green. Change `COMMITS_PER_DAY` in the
  workflow file to `1` if you want it light green.
