"""Harbor Runner: Executes NOP and Oracle evaluations using Harbor 0.25.0.

Requirements:
- Starts task from a clean, containerized Docker environment.
- Enforces network isolation (network_mode = "no-network").
- Validates NOP: Feature FAIL, Regression PASS, Reward 0.0.
- Validates Oracle: Feature PASS, Regression PASS, Reward 1.0.
- Captures Harbor artifacts (result.json, verifier logs, reward.txt).
"""

from __future__ import annotations

import json
import subprocess
import time
import tempfile
import tomllib
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class HarborRunResult:
    task_id: str
    base_commit: str
    run_type: str  # "nop" or "oracle"
    harbor_version: str
    agent: str
    reward: Optional[float]
    expected_reward: float
    feature_passed: int
    feature_failed: int
    feature_total: int
    regression_passed: int
    regression_failed: int
    regression_total: int
    duration_sec: float
    success: bool
    log_location: str
    trial_uri: Optional[str] = None
    error_message: Optional[str] = None


class HarborRunner:
    """Manages execution and evidence extraction for Harbor tasks."""

    def __init__(self, harbor_executable: Path):
        self.harbor_executable = harbor_executable.resolve()
        if not self.harbor_executable.is_file():
            raise FileNotFoundError(f"Harbor executable not found at {self.harbor_executable}")

    def run_trial(
        self,
        task_dir: Path,
        agent: str,  # "nop" or "oracle"
        output_dir: Path,
    ) -> HarborRunResult:
        """Runs a single Harbor trial and parses output evidence."""
        task_dir = task_dir.resolve()
        task_name = task_dir.name
        output_dir = output_dir.resolve()
        output_dir.mkdir(parents=True, exist_ok=True)
        job_root = Path(tempfile.mkdtemp(prefix="run-", dir=output_dir))
        config = tomllib.loads((task_dir / "task.toml").read_text())
        base_commit = config["metadata"]["base_commit"]

        expected_reward = 0.0 if agent == "nop" else 1.0
        start_time = time.monotonic()
        proc = subprocess.run(
            [
                str(self.harbor_executable),
                "run",
                "-p",
                str(task_dir),
                "-a",
                agent,
                "-k",
                "1",
                "-o",
                str(job_root),
                "-y",
            ],
            capture_output=True,
            text=True,
        )
        duration = round(time.monotonic() - start_time, 2)

        (job_root / "command.log").write_text(proc.stdout + proc.stderr)
        trial_dirs = sorted(job_root.glob(f"*/{task_name}__*"))

        if len(trial_dirs) != 1:
            return HarborRunResult(
                task_id=task_name,
                base_commit=base_commit,
                run_type=agent,
                harbor_version="0.25.0",
                agent=agent,
                reward=None,
                expected_reward=expected_reward,
                feature_passed=0,
                feature_failed=0,
                feature_total=0,
                regression_passed=0,
                regression_failed=0,
                regression_total=0,
                duration_sec=duration,
                success=False,
                log_location=str(job_root),
                error_message=f"Expected one new trial, found {len(trial_dirs)}. See command.log.",
            )

        trial_dir = trial_dirs[0]
        verifier_dir = trial_dir / "verifier"

        # Read reward
        reward_file = verifier_dir / "reward.txt"
        reward = float(reward_file.read_text().strip()) if reward_file.is_file() else None

        expected_features = len(json.loads((task_dir / "tests/fail_to_pass.json").read_text()))
        feat_passed, feat_failed, feature_total = read_junit_counts(verifier_dir / "features.xml")
        reg_passed, reg_failed, regression_total = read_junit_counts(
            verifier_dir / "regressions.xml"
        )
        result_file = trial_dir / "result.json"
        result = json.loads(result_file.read_text()) if result_file.is_file() else {}
        wanted_features = expected_features if agent == "oracle" else 0
        success = (
            proc.returncode == 0
            and bool(result)
            and not result.get("exception_info")
            and reward == expected_reward
            and feature_total == expected_features > 0
            and feat_passed == wanted_features
            and feat_passed + feat_failed == feature_total
            and reg_passed == regression_total > 0
        )

        return HarborRunResult(
            task_id=task_name,
            base_commit=base_commit,
            run_type=agent,
            harbor_version="0.25.0",
            agent=agent,
            reward=reward,
            expected_reward=expected_reward,
            feature_passed=feat_passed,
            feature_failed=feat_failed,
            feature_total=feature_total,
            regression_passed=reg_passed,
            regression_failed=reg_failed,
            regression_total=regression_total,
            duration_sec=duration,
            success=success,
            log_location=str(trial_dir),
            trial_uri=result.get("trial_uri"),
            error_message=None if success else (
                f"Trial did not meet the acceptance checks (exit {proc.returncode}, reward {reward})."
            ),
        )


def read_junit_counts(report: Path) -> tuple[int, int, int]:
    if not report.is_file():
        return 0, 0, 0
    cases = ET.parse(report).findall(".//testcase")
    passed = sum(
        all(case.find(tag) is None for tag in ("failure", "error", "skipped"))
        for case in cases
    )
    failed = sum(case.find("failure") is not None or case.find("error") is not None for case in cases)
    return passed, failed, len(cases)
