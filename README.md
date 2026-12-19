# STAY OUT

Formula 1 tyre strategy from a weekend's practice and qualifying data, built on [FastF1](https://docs.fastf1.dev/).

> When should we pit, which tyres should we use, and when should we stay out?

- The original idea is in `idea.md`.
- The build plan (Steps 0–10) is in `PLAN.md`.

## Setup (Windows)

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Run

```powershell
.venv\Scripts\python -m pytest          # tests
.venv\Scripts\python -m stayout         # command line (commands arrive from Step 1)
.venv\Scripts\streamlit run app.py      # app (built in Step 8)
```

FastF1 data is cached in `cache/`. The first load of a session is slow, and later loads are fast.

## Configuration

- `config/defaults.toml`: every model number and threshold. Values marked *placeholder* are replaced with measured values in Steps 4 and 7.
- `config/event_rules.toml`: special tyre rules for single events, such as mandatory stops or a maximum stint length.
