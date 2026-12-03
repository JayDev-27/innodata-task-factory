<div align="center">

<img src="assets/project-logo.png" alt="Coding Task Factory logo" width="96" height="96">

<h1>Coding Task Factory</h1>

Generate five Harbor coding tasks from one pinned Click checkout.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-167787)](https://www.python.org/)
[![Harbor 0.25.0](https://img.shields.io/badge/Harbor-0.25.0-167787)](https://pypi.org/project/harbor/0.25.0/)
[![Click baseline 8.5.1](https://img.shields.io/badge/Click-8.5.1-253e55)](https://github.com/pallets/click/commit/cf19179e8e2fd54c601378cec9e0d21bb12b6fb1)
[![BSD 3-Clause](https://img.shields.io/badge/License-BSD--3--Clause-253e55)](LICENSE)

[Quick start](#quick-start) · [Validation evidence](#validation-evidence) · [Demo and solution deck](https://github.com/JayDev-27/innodata-task-factory/releases/tag/prototype-v1.0)

</div>

## See the factory run

<details>
<summary><strong>Watch the 10-second CLI preview</strong></summary>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/factory-preview.png">
  <img src="assets/factory-demo.gif" alt="Actual generator output producing the datetime bounds, environment variable delimiter, option help sections, key-value type, and exclusive options packages." width="100%">
</picture>

</details>

A single command turns a clean Click checkout into five standalone coding benchmarks. Each bundle contains the agent-facing feature brief, a reference patch, a reproducible Docker environment, and feature and regression checks.

## Five tasks from one baseline

| Task | Behavior evaluated |
| --- | --- |
| [Inclusive date bounds](tasks/datetime-bounds/instruction.md) | Validate CLI strings and preconverted datetimes against optional inclusive bounds. |
| [Environment-variable delimiter](tasks/envvar-delimiter/instruction.md) | Split multi-value option input with a literal separator while preserving CLI precedence. |
| [Named help sections](tasks/option-help-sections/instruction.md) | Display labeled option groups without disturbing default or positional help. |
| [Key-value parameter type](tasks/key-value-type/instruction.md) | Split on the first equals sign and preserve the order of repeated pairs. |
| [Mutually exclusive options](tasks/exclusive-options/instruction.md) | Reject incompatible flags explicitly supplied to the same command. |

## Quick start

With Git and Python 3.12 installed, run these commands from a new parent directory.

```sh
git clone https://github.com/JayDev-27/innodata-task-factory.git
git clone --branch 8.5.1 https://github.com/pallets/click.git click-8.5.1
cd innodata-task-factory
python3.12 factory.py generate --repo ../click-8.5.1 --out regenerated
```

The pinned baseline is Click 8.5.1 at commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`. The generator uses Python’s standard library. Pass `--task datetime-bounds` to generate a single bundle, or choose a new output directory to repeat a run.

<details>
<summary><strong>Replay the packaged verifier locally</strong></summary>

```sh
uv sync --project ../click-8.5.1 --python 3.12 --frozen --no-default-groups --group tests
python3.12 factory.py check-local \
  --repo ../click-8.5.1 \
  --tasks regenerated \
  --python ../click-8.5.1/.venv/bin/python \
  --logs local-evidence
```

The replay creates a fresh checkout for each case and runs the same packaged scripts used for grading. The output includes per-task logs, rewards, and a JSON summary.

</details>

## Validation evidence

| Check | Recorded result |
| --- | --- |
| Full Click test suite in Docker | **2,434 passed**, 24 skipped, one expected failure |
| Clean baseline with Harbor `nop` | **5/5** tasks scored **0.0**. Every feature test failed as expected and regressions passed. |
| Patched checkout with Harbor `oracle` | **5/5** tasks scored **1.0**. All 14 feature checks and selected regressions passed. |
| Deliberately broken date bound | **0.33** reward. Two feature tests detected the defect and all 123 selected regressions passed. |

[Read the validation report](results/validation_report.md) · [Machine-readable results](results/summary.json) · [Raw trial records](results/harbor/) · [Docker baseline log](results/baseline/docker_baseline.log)

### Reproduce in Docker

Start Docker with Compose and Buildx available, then run the team’s validation scripts.

```sh
./validation_system/scripts/setup_env.sh
RESULTS_DIR="$PWD/.validation-output" ./validation_system/scripts/build_baseline.sh
./validation_system/scripts/validate_all.sh \
  --click-repo ../click-8.5.1 \
  --tasks-dir regenerated \
  --results-dir .validation-output
```

For a single task, pass `--task datetime-bounds` to the validation script. See [validation setup and evidence details](validation_system/README.md).

## How it works

```mermaid
flowchart LR
    A["Pinned Click checkout"] --> B["Source-scoped recipes"]
    B --> C["Five standalone task bundles"]
    C --> D["Docker + Harbor"]
    D --> E["nop and oracle trials"]
    E --> F["Rewards, JUnit counts, and logs"]
```

The factory verifies the clean checkout and full Git SHA before reading source at that commit. The recipes apply class-scoped edits in memory. The factory compiles the modified source, checks that each patch applies cleanly, and generates the verifier manifests. Harbor evaluates each task independently. A regression failure returns zero. Otherwise, the reward is the fraction of feature tests passed.

The prototype uses five curated behavior recipes. Extending the benchmark means adding a recipe with its source edits and acceptance cases. The factory and validation require no model credentials. Sarvam Bulbul v4 Flash provides the demo voiceover.

## Team Timedivers

<img src="assets/timedivers-logo.png" alt="Timedivers team logo" width="72" height="72">

Timedivers built this prototype for the Coding Task Factory track of the Innodata AI Hackathon.

### Contributors

| Contributor | Work |
| --- | --- |
| <img src="https://github.com/JayDev-27.png?size=96" alt="" width="36" height="36"> [**JayDev-27**](https://github.com/JayDev-27) | Generator CLI, Click task recipes, and submission materials |
| <img src="https://github.com/Arxana04.png?size=96" alt="" width="36" height="36"> [**Arxana04**](https://github.com/Arxana04) | Docker and Harbor validation, regression checks, and trial evidence |

[View GitHub contributors](https://github.com/JayDev-27/innodata-task-factory/graphs/contributors)

## License

The project uses the [BSD 3-Clause License](LICENSE). Click’s source appears in the reference patch context. The repository includes [its original license and copyright notice](licenses/Click-BSD-3-Clause.txt).
