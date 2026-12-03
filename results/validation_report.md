# Innodata AI Hackathon — Validation & Infrastructure Report

## Trial evidence
Results for 10 recorded Harbor trials. See each row for the verifier
outputs and the result file.

The trials use **Harbor 0.25.0** and Docker. The task configuration disables runtime networking.

---

## 1. Baseline Verification
- **Target Repository:** `https://github.com/pallets/click.git`
- **Pinned Commit:** `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1` (Click 8.5.1)
- **Local macOS Run:** 2433 passed, 25 skipped, 1 xfailed
- **Docker Debian Run:** 2434 passed, 24 skipped, 1 xfailed
- **Key Finding:** Installing `less` inside minimal Debian `python:3.12-slim-bookworm` is required for Click's pager tests (`test_echo_via_pager.py`).

---

## 2. Harbor validation matrix

| Task ID | Run Type | Agent | Features Passed | Regressions Passed | Reward | Duration | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `datetime-bounds` | `nop` | nop | 0/3 | 123/123 | **0.0** (exp: 0.0) | 22.54s | [PASS](harbor/datetime-bounds/nop/2026-11-26__01-16-45/datetime-bounds__3qrRRqs) |
| `datetime-bounds` | `oracle` | oracle | 3/3 | 123/123 | **1.0** (exp: 1.0) | 21.5s | [PASS](harbor/datetime-bounds/oracle/2026-11-26__17-04-19/datetime-bounds__8LaJSYQ) |
| `envvar-delimiter` | `nop` | nop | 0/3 | 4/4 | **0.0** (exp: 0.0) | 21.19s | [PASS](harbor/envvar-delimiter/nop/2026-11-26__01-17-31/envvar-delimiter__abnXJzk) |
| `envvar-delimiter` | `oracle` | oracle | 3/3 | 4/4 | **1.0** (exp: 1.0) | 21.87s | [PASS](harbor/envvar-delimiter/oracle/2026-11-26__01-17-55/envvar-delimiter__vX72hVx) |
| `exclusive-options` | `nop` | nop | 0/3 | 3/3 | **0.0** (exp: 0.0) | 20.94s | [PASS](harbor/exclusive-options/nop/2026-11-26__01-18-20/exclusive-options__S6SixCM) |
| `exclusive-options` | `oracle` | oracle | 3/3 | 3/3 | **1.0** (exp: 1.0) | 21.53s | [PASS](harbor/exclusive-options/oracle/2026-11-26__17-05-44/exclusive-options__oHtzitt) |
| `key-value-type` | `nop` | nop | 0/3 | 33/33 | **0.0** (exp: 0.0) | 20.97s | [PASS](harbor/key-value-type/nop/2026-11-26__17-06-06/key-value-type__6PM3dMG) |
| `key-value-type` | `oracle` | oracle | 3/3 | 33/33 | **1.0** (exp: 1.0) | 21.35s | [PASS](harbor/key-value-type/oracle/2026-11-26__01-19-37/key-value-type__3fuf832) |
| `option-help-sections` | `nop` | nop | 0/2 | 3/3 | **0.0** (exp: 0.0) | 21.15s | [PASS](harbor/option-help-sections/nop/2026-11-26__17-06-48/option-help-sections__HwcdKXh) |
| `option-help-sections` | `oracle` | oracle | 2/2 | 3/3 | **1.0** (exp: 1.0) | 21.39s | [PASS](harbor/option-help-sections/oracle/2026-11-26__17-07-09/option-help-sections__kaVr9VR) |

---

## 3. Deliberately Broken Reference Behavior Check
- **Task Evaluated:** `datetime-bounds`
- **Mutation Injected:** Altered min boundary check from '<' to '<='
- **Feature Tests Passed:** 1
- **Feature Tests Failed:** 2
- **Regressions Passed:** 123
- **Reward Dropped To:** `0.3333333333333333` (Normal: `1.0`)
- **Outcome:** PASS (Breakage accurately detected by verifier)
- **Conclusion:** Confirms acceptance test suite is non-vacuous and enforces correct boundary logic.
