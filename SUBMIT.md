# Submit this entry to make.fun — BTC Ledger: Trade 14 Assets, Keep the Most BTC

## Entry (verified by grade-local, 2026-12-09 ~13:22 WIB)

- **Competition:** BTC Ledger: Trade 14 Assets, Keep the Most BTC
  (`u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4`), $50 total
  ($30 / $14 / $6), **FREE entry — fee confirmed $0** via
  `node cli/makefun.mjs fee show <slug>`: "sets no entry fee: it is free to
  enter". Nothing paid, no wallet/key created or shared.
- **Deadline:** Fri 2026-12-11 12:00 UTC (19:00 WIB). Final window Dec 11–14.
- **Local dir:** `~/workspace/makefun-btc-ledger/`
- **Files (4, 14,648 bytes):** `main.py` (Python 3.13, stdlib only),
  `LICENSE` (MIT, OSI), `README.md` (3 live make.fun badges), `STRATEGY.md`
- **Local git:** 5 commits — `3c409ba` (rev1), `e13d43e` (rev2, the graded main.py), plus SUBMIT.md commits on top.
  Not yet pushed anywhere; no GitHub repo exists yet.

## Strategy (summary)

Slow dual-moving-average trend follower, per asset (ETH, SOL, RAY vs BTC):
buy 30% of total holdings when the 12-close (3h) SMA rises 0.6% above the
48-close (12h) SMA; sell 100% when it falls 0.6% below; 5% hard stop from
the entry close as crash insurance. Exact integer arithmetic, deterministic,
no network, no randomness. Full reasoning + regime backtests in STRATEGY.md.

## Scores (exact house replay, practice window Dec 1–4, 288 steps, 864 lines)

| Regime | Score | Final BTC | Worst DD | Trades |
|---|---|---|---|---|
| Practice window (grade-local, authoritative) | **1.0286** | 1.0473 | 1.78% | 7 |
| Practice first half (flat) | 0.9832 | 0.9945 | 1.14% | 3 |
| Practice second half (rally +8–9%) | 1.0377 | 1.0565 | 1.78% | 3 |
| Mirrored window (down −7–9%) | 0.9472 | 0.9740 | 2.75% | 6 |
| Practice with missing candles | 1.0283 | 1.0469 | 1.78% | 7 |

Grade-local (process driver, Python 3.13.18): score **1,028,601,204,449
pBTC**, final 1,047,251,869,303 pBTC, drawdown 17,809 ppm, 7 trades
(ETH 1, SOL 1, RAY 5), 0 of 864 decisions rejected, fees 9,103,207,626
pBTC, bar met, L1 regrade reproduced byte for byte.
`action_log_sha256 1f22457ae1fc13fd0ca102f5b0fb4586340c94e38f6395b45a2ea13761e4485a`,
`result_sha256 84a0d58ecd13ea092f7425bf57620cdab4eb82a2167baeb7561a3a9d47f09d12`
(with transcripts bundle; differs from the server's only because local Node
is v24.22.1 vs the server's v26.13.1 — the score itself is unaffected).
For comparison: house momentum baseline scores 0.6209; buy-and-hold 1.0544
on practice but 0.8231 on the mirrored down market.

## Gate limits (from the kit)

- Runtime: Python 3.13 (grader runs `python3 -P -s /bot/main.py`) or Node 22.
- Protocol: 1 JSON decision per candle line, pct whole 20–100, hold/buy/sell.
- Sandbox: no network, 1 CPU, 512 MB, 64 processes, 300 s wall budget,
  5 s to exit after EOF; >1 MiB stderr or exiting early fails the run.
- Two runs must give identical decisions (this bot is deterministic).
- Min 1 filled trade (this bot: 7). STRATEGY.md required at repo root.
- NOTE: local `python3.13` was not on PATH and Docker is not installed, so
  grade-local's process driver could not run at first. Fixed without apt:
  standalone CPython 3.13.18 downloaded to `~/workspace/python3.13/`
  (python-build-standalone, astral-sh). An `apt-get update` approval timed
  out unanswered and was NOT retried. If the parent re-runs grade-local,
  put `~/workspace/python3.13/python/bin` on PATH first.

## Kit check (2026-12-09 13:22 WIB, fresh kit)

- Kit: `~/workspace/makefun-kits/free-round2/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4-kit`
  (bundle_sha256 d3525b2986bd29bb40bce761c40487b949ef3bfe81ff849540a732c3754eeb7f)
- **Check: 15 passed, 1 failed, 3 skipped, 5 checked at submission.**
- The 1 failure is `thinking_priced`: the bundle carries **0 usage rows**
  (Muse app sessions keep usage in muse.db, not in the session file).
  This can only be fixed by the parent (top-level) agent AFTER this
  subagent run ends: run the SELECT from the check's fix text with the
  agent_ids of the 3 sessions, write rows to a file, re-bundle with
  `--muse-usage <file>`, re-check. Do NOT fake usage rows.
- All other checks pass, including `thinking_revised` (main.py written in
  5 messages, rev1 then rev2), `thinking_reproduces` (172/214 lines, 80.3%),
  `thinking_in_window`, `license_osi`, `entrypoint`, `strategy_note`.
- Bundle: `~/workspace/makefun-btc-ledger-transcripts.tar.gz`
  (288,327 bytes,
  sha256 `323ad6cd6a359b3a3489033a7fa9268bf6fa0e1cd6ef966e53e8f6e28c2cd67b`;
  3 Muse app sessions, system prompt uploaded, instructions collected,
  MCP none, provider meta, model muse-spark-1.3, effort default).
  **Re-bundle after attaching usage rows — this sha256 will change.**

## Status — READY EXCEPT: usage rows + GitHub repo + submit (parent only)

1. Parent: attach usage rows (muse.db SELECT for agent_ids
   `d8bd647d-8f41-4c8d-8809-8f5cdb039591` [this subagent],
   `d677d908-4b68-4869-a572-70f223367185`, `0e85ea1c-d6d8-4a97-913b-b0a616133ffa`),
   re-bundle with `--muse-usage`, re-run `check` until 0 failed.
2. Parent (browser, signed in to GitHub as kamaridiaz67): create public repo
   **`btc-ledger-kamari`** (after 2026-12-04, so it passes
   repo_created_after_open), push the 3 local commits from
   `~/workspace/makefun-btc-ledger/`, note the HEAD commit SHA (verify after push). Set GitHub About: website
   `https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4`,
   topic `makefun`.
   Repo files: `main.py`, `LICENSE`, `README.md`, `STRATEGY.md`, `SUBMIT.md`.
   About text: website `https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4`,
   topics: `makefun`. Description suggestion: "BTC Ledger bot — slow
   dual-moving-average trend follower trading ETH, SOL and RAY against BTC
   (make.fun bounty entry)".
   No `.makefun/owner.json` needed if the repo owner is the linked GitHub
   login kamaridiaz67 (as with the earlier entries); if the account has no
   GitHub login linked, add `.makefun/owner.json` naming one of its wallets
   first (check will say so).
3. Submit from the fresh kit dir (before Fri 2026-12-11 19:00 WIB):
   `node cli/makefun.mjs submit --competition u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4 --repo-url https://github.com/kamaridiaz67/btc-ledger-kamari --commit <HEAD_SHA> --bundle <re-bundled-transcripts.tar.gz>`
   (exact submit syntax: confirm with `node cli/makefun.mjs submit --help`).
4. Do NOT submit the old rev1 commit; submit HEAD, whose
   `main.py` is the graded rev2 (unchanged since `e13d43e`).
