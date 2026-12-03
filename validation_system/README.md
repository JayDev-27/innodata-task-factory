# Validation workflow

The runner checks the five generated tasks against Click 8.5.1 at commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`. Harbor 0.25.0 uses the configured Docker context. If your engine requires a custom socket, set `DOCKER_HOST` in your shell before running the scripts.

## Run the matrix

Install Git and `uv`, start Docker with Compose and Buildx, and complete the [root quick start](../README.md#quick-start). Run from the factory directory.

```sh
./validation_system/scripts/setup_env.sh
RESULTS_DIR="$PWD/.validation-output" ./validation_system/scripts/build_baseline.sh
./validation_system/scripts/validate_all.sh \
  --click-repo ../click-8.5.1 \
  --tasks-dir regenerated \
  --results-dir .validation-output
```

The baseline builds a Debian image with the pinned Click source, locked test dependencies, and the `less` pager needed by the full suite. The task trials use their own bundled Dockerfiles. Each invocation writes to a fresh Harbor job directory. The date-bounds mutation check uses a throwaway checkout.

## Read the results

- [Validation report](../results/validation_report.md) links each row to its Harbor trial record.
- [JSON summary](../results/summary.json) and [CSV summary](../results/summary.csv) contain executed JUnit case counts, rewards, durations, and paths relative to `results/`.
- [Harbor output](../results/harbor/) contains trial results, reward files, and verifier logs.
- [Baseline logs](../results/baseline/) and [mutation results](../results/broken_check/) preserve the original run evidence.

A healthy `nop` trial has all feature tests fail and all selected regression tests pass. The `oracle` trial applies the reference patch and passes both suites. The runner checks the expected reward, completed trial record, and JUnit outcomes before marking either case as passing.
