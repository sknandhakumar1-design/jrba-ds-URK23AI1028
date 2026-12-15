# JRBA Task 6 — 3-Minute Demo Video Recording Script & Checklist

**Student:** Nandhakumar (`URK23AI1028`)  
**Project:** LearnSphere — Nesavu Handlooms Data Scientist JRBA  
**Required Target Filename (Google Drive):** `URK23AI1028_Nandhakumar_DataScientist_Task06_DemoVideo.mp4`  
**Important Note:** `Task06_WrittenWalkthrough.pdf` satisfies the COTPOT written-walkthrough option, **not** the separate JRBA MP4 video demo requirement. Record this 3-minute screencast manually and upload it to Google Drive.

---

## Pre-Recording Checklist

- [ ] Close unrelated tabs/notifications; set terminal font to 14–16 pt for readability.
- [ ] Verify working directory is `URK23AI1028_Nandhakumar_DataScientist_LearnSphere`.
- [ ] Pre-open four clean screen targets in order:
  1. VS Code / File Explorer showing root scripts, `data/`, and `Task01_`–`Task06_` folders.
  2. PowerShell terminal ready to execute `analysis.py`, `abtest.py`, `forecast.py`, `Task05_PredictionModel.py`, and `python -m pytest -v`.
  3. Generated chart PNGs (`Task01_`, `Task03_`, `Task05_`) or `Task06_Presentation.pptx`.
  4. GitHub repository (`https://github.com/sknandhakumar1-design/jrba-ds-URK23AI1028`) showing green GitHub Actions run `#49602789432` and the 6 individual `Fix:` commits.
- [ ] Test microphone audio clearly (speak steady, avoid rushing past numbers).
- [ ] Set a 3:00 timer so total video runtime stays between **2:45 and 3:15**.

---

## Timed 3-Minute Recording Script

### 0:00 – 0:25 | Introduction & Repository Structure (Screen: Explorer + `README.md`)
> "Hello, I am Nandhakumar (`URK23AI1028`), presenting my Data Scientist JRBA LearnSphere project for Nesavu Handlooms. The repository keeps all automated-evaluation entry points at root—`analysis.py`, `queries.sql`, `abtest.py`, `forecast.py`, `stats_utils.py`, and `tests/`—alongside the three unchanged raw CSV datasets in `data/` and structured evidence across `Task01_` through `Task06_`."

### 0:25 – 0:55 | Task 1: Cleaning, SQL & Simpson's Paradox (Run: `python analysis.py`, Show: Courier Chart)
> "Running `python analysis.py` cleans `1,212` raw rows down to `1,196` valid orders by removing `12` duplicate IDs and `4` non-positive quantities. Total revenue is **Rs 2,926,610**, AOV is **Rs 2,447.00**, repeat customers are **65.3%**, and late deliveries are **13.0%**. Our SQL and zone table uncover **Simpson's Paradox**: Vel Couriers looks faster overall at `10.8%` late vs. SwiftShip's `15.9%`, because SwiftShip handles most Rest-of-India volume; within every single zone—Tamil Nadu, Other South, and Rest of India—SwiftShip actually has the lower late rate."

### 0:55 – 1:25 | Task 2: Checkout A/B Test (Run: `python abtest.py`)
> "Running `python abtest.py` evaluates `24,000` visitors (`A = 12,018`, `B = 11,982`; SRM `p = 0.8162`, well powered above the `10,317`-per-arm requirement). Conversion rose from **3.88%** to **4.63%**—a **+0.75 percentage point** lift (95% CI `+0.24` to `+1.27` pp, `p = 0.0038`). However, revenue per visitor (`Rs 78.45` vs. `Rs 81.56`, Welch `p = 0.5886`) did not differ significantly, and Bonferroni device checks show significance only on Android (`p = 0.0003`), not Desktop (`0.4029`) or iOS (`0.1152`). So we recommend rolling out Checkout B primarily on Android while tracking AOV closely."

### 1:25 – 2:00 | Tasks 3 & 5: Weekly Forecasting & Prediction Model (Run: `python forecast.py` & `Task05_PredictionModel.py`)
> "Running `python forecast.py` splits `104` weeks chronologically (`88` train / `16` test starting `2025-09-08`). Multiple regression hits **R-squared = 0.965** and test **MAE = 11.2** (**MAPE = 2.6%**) vs. the 8-week moving-average baseline (`MAE = 94.1`, `MAPE = 19.6%`). Dropping the `festival` indicator inflates the `ad_spend_k` coefficient from **5.157** to **13.084** due to omitted-variable bias. Our Pongal 2026 forecast is **721 orders** (95% PI: **680 to 761**). In `Task05_PredictionModel.py`, comparing OLS Base against Interaction OLS and ARX Lag-1 via 4-fold expanding-window CV confirms OLS Base generalizes best (`MAE = 11.23`, `RMSE = 13.78`, Shapiro `p = 0.6479`, 6/6 self-validation checks passed)."

### 2:00 – 2:35 | Task 4: TDD Debugging & CI (Show: `git log` / GitHub Actions `#49602789432`, Run: `python -m pytest -v`)
> "In Task 4, we fixed all six bugs in `stats_utils.py` via strict TDD—writing failing tests first and landing six separate `Fix:` commits (`pct_change`, `sample_std`, `proportion_ci`, `two_sided_p`, `bonferroni`, `mape`), documented in `BUGS.md`. Running `python -m pytest -v` passes all **29 tests**, matching our green GitHub Actions workflow."

### 2:35 – 3:00 | Responsible AI & Closing (`AI_USAGE_LOG.md`, `DS_URK23AI1028_AI_Log.xlsx`)
> "Finally, all AI assistance is logged transparently across 7 verified entries and `44/44` matched code-comment markers in `AI_USAGE_LOG.md` and `DS_URK23AI1028_AI_Log.xlsx`, with honest checks of rounding differences, chart overlaps, and relative-path test errors. Thank you."

---

## Post-Recording Verification Checklist

- [ ] Playback full `.mp4` locally: verify audio sync, legible text, and no blank screen.
- [ ] Confirm runtime is <= 3:30 (target ~3:00).
- [ ] Upload to Google Drive as `URK23AI1028_Nandhakumar_DataScientist_Task06_DemoVideo.mp4` inside `Task06_ReportAndPresentation/`.
- [ ] Set link sharing permissions cleanly and paste the Drive URL into `README.md` (`## Submission Links`).
