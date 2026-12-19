# STAY OUT: Project Plan

> **When should we pit, which tyres should we use, and when should we stay out?**

## 1. How to use this plan

- The project is built in **11 steps (Step 0 to Step 10)**. Each step is small enough for one session and ends with something you can run.
- Each step lists its **Goal**, **What gets built** and **Done when**. A step counts as finished only when everything under "Done when" is true.
- Numbers marked *(placeholder)* are starting values. Step 4 (past-race data) and Step 7 (backtesting) replace them with measured values.
- The original idea is in `idea.md`. This plan is how it gets built.

## 2. Goal and scope

**Goal:** for any Grand Prix, use only what is known before the race (practice, sprint sessions, qualifying and past races at the same track) to recommend the race tyre strategy with the fastest expected race time. It also shows alternatives, pit windows, "pit or stay out" answers for Safety Car (SC) and Virtual Safety Car (VSC) periods, and plain-language reasons with honest confidence levels.

| In version 1 | Later (version 2+) |
|---|---|
| Dry races, compounds Soft, Medium and Hard | Rain and intermediate/wet tyres, weather forecasts |
| Free-air model (the car is never held up by traffic) | Traffic, track position, undercut and overcut |
| Strategy for the whole field, with an optional team filter | Strategy per driver |
| SC/VSC "pit or stay out" map, tyre-wear sensitivity | Monte Carlo SC simulation with reactive decisions |
| New tyre set for every stint (the starting set's age can be changed) | Tracking each driver's remaining tyre sets |
| Backtesting against real 2026 races | Explaining how strategy shaped the final result |
| Standard and sprint weekends | Live updates during a race weekend |

## 3. Key decisions

| Decision | Choice | Why |
|---|---|---|
| Language and data | Python 3.14 + FastF1 (3.10.0 in the project venv) | The idea calls for FastF1, and it has lap, tyre, weather and track-status data |
| Interface | Streamlit + Plotly web app, plus a simple command-line tool | The idea asks to "pick a season and GP and explore". The command-line tool lets each step be tested before the UI exists |
| Environment | Project virtual environment `.venv` + `requirements.txt` | Keeps project packages apart from the global Python |
| Version control | `git init` in Step 0 | Makes step-by-step progress easy to review and undo |
| Explanations | Template sentences built from the model's own numbers (no LLM) | They are exact, repeatable and work offline |
| Strategy search | Try every option exactly (dynamic programming), not a black-box optimiser | The search space is small, the answers are exact and each choice can be explained |
| Model validation | Backtesting is core (Step 7), not a future idea | It is the only way to know whether the recommendations are any good |

## 4. The model

### 4.1 Lap-time model (free air)

For race lap `L`, compound `c` and tyre age `a` (laps already done on that set):

```
lap_time = base + Δ_c + k_c · a · (1 + β · fuel_frac(L)) − f · L
```

| Symbol | Meaning | Where it comes from |
|---|---|---|
| `base` | the car's raw pace | cancels out (the same for every strategy) |
| `Δ_c` | pace offset of each compound on new tyres (Soft is quickest) | weekend long runs + past races |
| `k_c` | wear per lap of tyre age, in s/lap | weekend long runs + past races |
| `β` | wear-load factor: tyres wear faster when the car is heavy with fuel and the track has little rubber | past races (fallback 0) |
| `fuel_frac(L)` | fuel left as a fraction: 1 at the start, 0 at the finish | race length |
| `f` | lap time gained per lap as fuel burns | past races *(placeholder 0.04 s/lap)* |

Total race time for a strategy = sum of all its lap times + `stops × pit_loss`.

**Why this works with unknown fuel loads:** `base` and the `f · L` term are the same for every strategy, so they cancel out. Strategies differ only in compound pace, wear, pit losses and the rules.

**Why `β` matters:** without it, the model rates Medium→Hard and Hard→Medium as exactly equal. The order of stints would make no difference, so the app could not justify a starting tyre. `β` captures the real effect that a heavy car wears tyres faster and the track gains grip as the race goes on. That is why soft tyres usually come at the end. If `β` is close to 0, the app says the order is a near tie instead of pretending to know.

### 4.2 Measuring tyre wear from practice

1. **Clean laps.** Keep laps with green flag only (`pick_track_status('1')`), no pit-in or pit-out laps (`pick_wo_box()`), not deleted (`pick_not_deleted()`), with accurate timing (`pick_accurate()`) and a lap time present. Drop laps slower than 107% of the run's median, which removes cool-down laps and traffic laps.
2. **Long runs.** Keep 5 or more clean laps on the same tyre set (same driver, session and `Stint`) with gaps in `TyreLife` of at most 2. Qualifying simulations (1–3 push laps) drop out automatically.
3. **Fuel correction.** Within a run the car loses fuel, so it gains about `f` s every lap, and that hides the wear. Add `f × (laps since the run started)` back to each lap time. The car's exact fuel load is not needed, only how fast it burns fuel.
4. **Fit.** For each compound, run a robust (Huber) regression of fuel-corrected lap time against `TyreLife`, with a separate intercept per run. The slope is `k_c`, and its standard error is the uncertainty. Compound offsets `Δ_c` come from drivers who did long runs on more than one compound.
5. **Sprint weekends.** These have only FP1 + Sprint Qualifying + Sprint + Qualifying. The Sprint is a short race on race fuel and the best long-run data of the weekend, so it is used as well.

### 4.3 Past races and priors

The **same track in earlier seasons** (matched by the schedule's `Location`, which can be overridden) gives the following:

- **Pit loss** (green, SC, VSC): `(in-lap + out-lap) − 2 × the driver's median clean lap nearby`, taking the median across all stops. Fallbacks *(placeholders)*: 22 s green, × 0.5 under SC, × 0.6 under VSC.
- **Fuel effect `f` and wear-load factor `β`:** in race data, several stints at different points of the race let race lap and tyre age be told apart, so `k_c`, `f` and `β` can be fitted together. Earlier seasons in general give a field-wide fallback.
- **Priors for `k_c` and `Δ_c`** come from that race's stints.
- **Longest sensible stint** per compound: the 90th percentile of real stint lengths.
- **SC/VSC rate** per race, from `session.track_status`.

**Combining the weekend with history:** each value takes a precision-weighted average (normal Bayesian update) of the weekend estimate and the prior. Past races from 2026 onward (the current rules era) count fully. Older ones have their variance multiplied by ×4 *(placeholder)* because the cars and tyres were different.

**Team filter:** a team's own estimate is pulled toward the field estimate, with the pull depending on how much data the team has.

**Confidence label** per compound, from the posterior standard deviation of `k_c`: high < 0.02, medium < 0.05, otherwise low *(placeholders)*. When a compound has no weekend data at all, its label says "history only".

### 4.4 Rules

- In a dry race at least **two different dry compounds** must be used.
- **Special rules per event** go in `config/event_rules.toml` (for example Monaco 2025's mandatory two stops or Qatar 2023's maximum stint length): `min_stops`, `max_stint_laps`, `required_compounds`.
- **Search limits:** 1 to 3 stops, and every stint between `min_stint_laps` (5, a placeholder) and that compound's longest sensible stint (or the event's maximum, if lower).

### 4.5 Strategy search

- Precompute `stint_cost[c][start_lap][length]`. It depends on where the stint sits in the race because of `β`.
- List every compound order with 2–4 stints that follows the rules (6 + 24 + 78 orders before filtering). For each, dynamic programming finds the best stint lengths, then the orders are ranked by total time.
- **Pit window:** for each stop, the laps on which pitting keeps the total within +2.0 s *(placeholder)* of the best, with the other stops re-optimised.
- **Output:** the recommended strategy and the next 4 best alternatives, with stop count, compound per stint, pit laps, windows, gap to the best (s) and confidence.

### 4.6 Scenarios (the "Pit or Stay Out" map)

- **SC/VSC map:** for every lap `N` on which an SC (or VSC) could start, compare:
  - **Stay out:** keep the plan.
  - **Pit now:** pay the reduced SC/VSC pit loss, then re-optimise the rest of the race, keeping the two-compound rule in mind.
  
  The output is a strip along the race laps showing PIT or STAY OUT and the time gained.
- **Wear sensitivity:** multiply every `k_c` by 0.5, 0.75, 1, 1.25 and 1.5 and show the winning strategy each time. The strategy is called robust if the stop count stays the same between 0.75 and 1.25.
- **Free-air caveat, always shown:** under an SC the field bunches up, so stopping costs track position. Version 1 does not model this.

### 4.7 Explanations

- **Breaking down a gap** between two strategies: `Δtotal = Δpit_loss + Δcompound_pace + Δwear`, turned into sentences. Example: "The two-stop gains 14.2 s from fresher tyres but loses 21.8 s in the extra pit stop, so it is 7.6 s slower."
- **Reasons per stint:** why this compound was chosen (comparison with swapping it), why the pit lap falls where it does (the window, and the extra seconds spent on old tyres per lap stayed out), and why this order (the effect of `β`, or "near tie").
- **Honesty block:** the confidence of each compound, how many laps and runs were used, the assumptions (free air, no rain, new tyres) and data warnings (for example "Hard: only 6 laps of long-run data").

## 5. Data (FastF1)

| What | How |
|---|---|
| Cache | `fastf1.Cache.enable_cache("cache/")`. The first load of a session is slow, later loads are fast |
| Schedule | `fastf1.get_event_schedule(year)`: `EventFormat`, `Location`, `RoundNumber`, session dates |
| Sessions before the race | `conventional` → FP1, FP2, FP3, Q · `sprint_qualifying` (2024+) → FP1, SQ, S, Q · `sprint_shootout` (2023) → FP1, Q, SS, S |
| Loading | `session.load(laps=True, telemetry=False, weather=True, messages=False)` |
| Lap columns used | `Driver, Team, LapNumber, LapTime, Stint, Compound, TyreLife, FreshTyre, PitInTime, PitOutTime, TrackStatus, Deleted, IsAccurate` |
| Race length | `session.total_laps` of the race (the scheduled laps, known before the race). Fallback: last year's race at the same place, or the user types it in |
| Weather | `session.weather_data` (AirTemp, TrackTemp, Rainfall): shown for context; wet sessions are flagged and their wet-tyre laps left out |
| SC/VSC history | `session.track_status` (4 = SC, 6/7 = VSC) |

**No future data leakage:** to predict the race in year Y, use only that weekend's sessions before the race, and only past races from years before Y. All loading code takes a `before=` argument so this is enforced in one place.

## 6. Project layout

```
X:\StayOut\
├── PLAN.md                 this plan
├── idea.md                 the original idea
├── README.md               setup and usage
├── requirements.txt        fastf1, numpy, pandas, scipy, streamlit, plotly, pytest
├── .gitignore              .venv/, cache/, __pycache__/
├── config/
│   ├── defaults.toml       all placeholder numbers and thresholds in one place
│   └── event_rules.toml    special rules per event
├── stayout/
│   ├── __init__.py
│   ├── __main__.py         command line: python -m stayout <command> ...
│   ├── config.py           reads the TOML files (tomllib)
│   ├── models.py           dataclasses: TyreModel, CircuitParams, Stint, Strategy, Rules
│   ├── data.py             cache, schedule, choosing sessions, loading, race length, matching earlier years
│   ├── laps.py             cleaning laps, finding long runs, tidy runs table
│   ├── degradation.py      fuel correction, robust fits, Bayesian combining, confidence
│   ├── history.py          pit loss, f, β, priors, longest stints, SC/VSC rates from past races
│   ├── rules.py            the rules and checks for each event
│   ├── strategy.py         stint costs, listing orders, DP, ranking, pit windows
│   ├── scenarios.py        SC/VSC pit-or-stay-out map, wear sensitivity
│   ├── explain.py          gap breakdowns, sentences, honesty block
│   └── backtest.py         running past seasons, metrics, baselines, report
├── app.py                  Streamlit app
├── tests/                  pytest: test_laps, test_degradation, test_strategy, test_scenarios, test_explain, test_backtest
├── docs/                   backtest reports and notes
└── cache/                  FastF1 cache + saved derived results (not in git)
```

## 7. Steps

### Step 0: Project setup
- **Goal:** an empty project that runs, plus all the tools needed.
- **What gets built:** `git init`; `.venv`; `requirements.txt`; `.gitignore`; the folder skeleton from §6; `config/defaults.toml` with every placeholder; `README.md` setup notes; one test that always passes.
- **Done when:** `pip install -r requirements.txt` works on Python 3.14 (if a package fails, install Python 3.13 for the venv), `pytest` passes, and `streamlit hello` opens.

### Step 1: Loading data (`data.py`)
- **Goal:** load any weekend's sessions before the race.
- **What gets built:** cache setup; finding an event by name or round; choosing sessions by `EventFormat`; loading laps and weather; race length; finding the same `Location` in earlier years; the `before=` guard.
- **Command line:** `python -m stayout info 2026 Monza` lists the sessions, lap counts, weather summary and race length.
- **Done when:** it works for one standard and one sprint weekend from 2026, and the second run comes from the cache.

### Step 2: Cleaning laps and finding long runs (`laps.py`)
- **Goal:** a clean table of long runs.
- **What gets built:** the filters from §4.2; long-run detection; a tidy table (`session, driver, team, compound, run_id, lap_in_run, tyre_age, lap_time_s, track_temp`).
- **Command line:** `python -m stayout runs 2026 Monza` gives a summary per compound (runs, laps, drivers).
- **Tests:** made-up laps with quali simulations, cool-down laps, pit laps and yellow-flag laps are filtered correctly.
- **Done when:** FP2 long runs show up, quali simulations do not, and the counts look believable.

### Step 3: Weekend tyre model (`degradation.py`, part 1)
- **Goal:** wear per compound and compound offsets from the weekend alone.
- **What gets built:** fuel correction; Huber regression with a separate intercept per run; standard errors; compound offsets; a basic matplotlib plot of wear curves to check by eye.
- **Tests:** made-up runs with known `k` and `f`, plus noise, are fitted back within tolerance.
- **Done when:** `python -m stayout tyres 2026 Monza` prints `k_c ± se` and `Δ_c` for each compound, and the values are believable (a few hundredths to a few tenths of a second per lap).

### Step 4: Past races and priors (`history.py` + `degradation.py`, part 2)
- **Goal:** turn the placeholders into measured values and combine them with the weekend.
- **What gets built:** pit loss (green/SC/VSC), `f`, `β`, priors per compound, longest stints and SC/VSC rates from earlier races at the same place; field-wide fallbacks; derived results saved to `cache/derived/`; the Bayesian combination; the team filter; confidence labels.
- **Done when:** for 3 or more tracks the pit loss is 18–30 s, `f` and `β` are believable, the combined values sit between the weekend and the history, and the confidence labels make sense.

### Step 5: Rules and strategy search (`rules.py`, `strategy.py`)
- **Goal:** the recommended strategy and its alternatives.
- **What gets built:** loading the rules plus `event_rules.toml`; the stint-cost table; listing orders; DP; ranking; pit windows.
- **Command line:** `python -m stayout strategy 2026 Monza [--team Ferrari]` shows the top 5 strategies with pit laps, windows and gaps.
- **Tests:** a small made-up race checked against brute force; two-compound rule; `min_stops` and `max_stint_laps`; `β = 0` gives the same time in either order; `β > 0` puts the high-wear compound late in the race.
- **Done when:** the tests pass and the results for 3 tracks look like what F1 teams actually do.

### Step 6: Explanations (`explain.py`)
- **Goal:** every recommendation comes with reasons.
- **What gets built:** gap breakdown, reasons per stint, honesty block.
- **Command line:** `python -m stayout report 2026 Monza` prints the full text report.
- **Tests:** the parts of each breakdown add up to the total gap, and low-data compounds produce warnings.
- **Done when:** someone who is not an F1 expert can follow the report.

### Step 7: Backtesting (`backtest.py`)
- **Goal:** measure how good the recommendations are, and tune the placeholders.
- **What gets built:** run every dry 2026 race (and, as a check, 2025) using only data from before each race. Metrics:
  - wear error: predicted `k_c` against `k_c` fitted on the real race's stints, with the same method
  - stop count: the predicted best compared with the most common stop count in the top 10
  - pit-window hit rate: the share of real first stops (not under SC/VSC) that fall inside the predicted window
  - compound order: whether the winner's order is in the predicted top 3
  - baselines: "weekend only", "history only" and "copy last year's winning strategy"
- **Output:** `docs/backtest-2026.md` + a CSV.
- **Done when:** the report exists, the combined model beats both single-source baselines on most metrics (if it does not, write down why), and the placeholders in `defaults.toml` are updated with measured values.

### Step 8: Streamlit app (`app.py`, part 1)
- **Goal:** the interactive experience described in the idea.
- **What gets built:** sidebar with season, GP, team (default whole field), and overrides for fuel effect, pit loss and race laps. Tabs:
  - **Weekend:** sessions, weather, long runs found
  - **Tyres:** wear curves with uncertainty bands, a compound comparison, confidence
  - **Strategy:** recommended strategy, alternatives table, stint bars in compound colours, pit windows, reasons, and a gap-over-the-race chart against the best strategy
  
  Loading uses `st.cache_data` and shows progress.
- **Done when:** `streamlit run app.py` works from start to finish for a standard and a sprint weekend.

### Step 9: Scenarios (`scenarios.py` + "Pit or Stay Out" tab)
- **Goal:** the signature feature, plus a check of how robust the strategy is.
- **What gets built:** the SC/VSC map from §4.6, the wear-sensitivity table, and a new app tab for both, with the free-air caveat.
- **Tests:** an SC just before a planned stop → PIT; an SC right after a stop with nothing left to gain → STAY OUT; the two-compound rule still holds after re-planning.
- **Done when:** the map gives sensible answers on 3 tracks.

### Step 10: Backtest tab and finishing touches
- **Goal:** show predictions next to reality, and finish the project.
- **What gets built:** a Backtest tab (for races already run: predicted against actual strategies and wear), a sensible message for future races with no race length, wet-weather notices, a full README (setup, usage, assumptions, limits) and tidy-ups.
- **Done when:** all tests pass, the README lets a new user run the app, and version 1 is tagged in git.

## 8. Testing approach

- **Unit tests** with made-up data for every model part. The true answers are known, so fits and the optimiser can be checked exactly.
- **Smoke tests** on real data (cached) for one standard and one sprint weekend.
- **Backtest** (Step 7) is the real check of quality, and is rerun after any change to the model.

## 9. Risks and how to handle them

| Risk | Mitigation |
|---|---|
| Too little long-run data, or none on the Hard | Priors from history, pooling across the field, confidence labels, "history only" warnings |
| Practice fuel loads and engine modes are unknown | Use only fuel *burn rate* (cancels unknown loads); compare slopes, not absolute pace |
| Free-air model ignores traffic | Say so everywhere; traffic in version 2 |
| Compound names (S/M/H) mean different Pirelli compounds each year | Priors are matched by name only, as an approximation; version 2 adds a table of compound allocations |
| 2026 rules change (new cars and tyres) | Earlier eras count less; 2026 is the first full same-era season |
| New or changed tracks with no history | Field-wide fallbacks plus low confidence |
| Wet sessions or races | Detect them through compound and rainfall; leave wet laps out; say "wet race not supported in v1" |
| Slow first loads and FastF1 rate limits | Cache, `telemetry=False`, load only the sessions needed, run backtests in batches |
| A package won't install on Python 3.14 | Checked in Step 0; fall back to a Python 3.13 venv |

## 10. Later (version 2+)

Traffic and overtaking difficulty (from historical position changes), undercut and overcut, each driver's remaining tyre sets (rebuilt from `TyreLife`/`FreshTyre` across sessions), Monte Carlo SC simulation with reactive decisions, rain (forecast API + crossover lap times), curved or "cliff" tyre wear, strategies per driver, a compound allocation table, sprint-race strategy, and live updates during a race weekend.

## 11. Glossary

- **Stint:** the laps driven on one set of tyres.
- **Degradation (wear):** how much slower each lap gets as the tyre ages (s/lap).
- **Long run:** a practice run of many laps in a row, used to measure wear.
- **Fuel correction:** removing the speed gained as fuel burns off, so the tyre wear underneath shows.
- **Pit loss:** the time lost making a pit stop compared with staying out.
- **Pit window:** the range of laps where stopping is almost as good as the best lap to stop.
- **Free air:** racing with no cars in the way.
- **SC / VSC:** Safety Car / Virtual Safety Car. The field slows down, so a pit stop costs less time.
- **Undercut / overcut:** pitting earlier or later than a rival to gain position (version 2).
- **Backtest:** running the model on past races and comparing it with what really happened.
