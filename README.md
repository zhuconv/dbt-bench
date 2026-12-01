# DBT Bench

DBT Bench measures how well a coding agent completes dbt data-engineering tasks taken from ADE-bench, Spider2-DBT and data-eng-bench (DEB). Each attempt runs in the task's own Apptainer container under Harbor 0.25.0. The Qwen Code 0.26.5 agent works against an OpenAI-compatible model endpoint, and the task's own verifier scores the result: this is the native score. This repository holds the code, the locks, the frozen train/test split and the task manifests. Task archives and container images are downloaded from this repository's GitHub Releases and from GHCR, and each one is checked by SHA256. Licensed under Apache-2.0; see [License](#license).

## Which version

This is **v1**. It has three parts:

- the task versions measured for the v1 release (Release `assets-v1-20261112`);
- the train/test split frozen on 2026-11-17 ([catalog/README.md](catalog/README.md));
- the revised next-v1 task versions published with the train package (pre-release `handoff-v1-20261117`).

Three manifests in [release/manifests/](release/manifests/) name every task version, archive and image:

| Manifest | Tasks | What it is | Attempts | linux-arm64 images | linux-amd64 images |
|---|---:|---|---:|---:|---:|
| `test-v1` | 17 | The test split at its measured versions: 4 ADE, 9 DEB and 4 Spider tasks. **Report scores on this one.** | 4 | 17 | 17 |
| `eval-test-v1` | 7 | next-v1 versions of 7 test tasks, used in the [LoRA evaluation](#reproduce-the-lora-evaluation) | 8 | 7 | 3 (none for the 4 Spider tasks) |
| `train-v1` | 49 | The train split at the versions of the train rollout package | 4 | 49 | 35 |

Each task entry gives:

- the archive's URL, size, SHA256, tree hash and native-tests tree hash;
- the Harbor config template and the native time budgets;
- for each architecture, the image tag, SIF SHA256 and registry digest, or the reason there is no image.

`scripts/build_manifests.py` regenerates the manifests from public sources; `--check` reports drift.

Never use test tasks, or any trajectory on them, for training. Rollouts on `train-v1` tasks may be used. The v1 difficulty measurements and their trajectories may not, whatever the split.

## Run the test split end to end

### What you need

- Linux on x86_64 or aarch64, with Apptainer 1.4 or later. Unprivileged user namespaces must be enabled, because `bench.py eval` runs Apptainer's `--fakeroot` mode without privileges. An `/etc/subuid` entry is not needed.
- `git` and [`uv`](https://docs.astral.sh/uv/). uv installs Python 3.13.
- About 5 GiB of disk:
  - 1.8 GiB (arm64) or 2.7 GiB (amd64) for the 9 distinct images of the test split;
  - 0.1 GiB of task archives;
  - about 1 GiB for the runtime, the Qwen Code bundle and their download caches;
  - job outputs.
- Network access from the host:
  - github.com and ghcr.io for the task archives and images;
  - registry.npmjs.org, nodejs.org and raw.githubusercontent.com to build the Qwen Code bundle;
  - hub.getdbt.com while DEB tasks are scored (see [Known issues](#known-issues)).

  The containers share the host's network.
- An OpenAI-compatible chat completions endpoint with tool calling that the host can reach. You need a GPU only if you serve the model yourself; step 3 gives the measured model and its serving command.

### 1. Install the patched Harbor runtime

```bash
git clone https://github.com/zhuconv/dbt-bench
cd dbt-bench
work="$HOME/dbt-bench-work"   # any directory with a few GiB free
UV_PROJECT_ENVIRONMENT="$work/runtime-base" uv sync --locked --project runtime --python 3.13
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts "$work/runtime-base/bin/python" \
  scripts/install_release_runtime.py --output "$work/runtime"
py="$work/runtime/venv/bin/python"
# x86_64 only: the x64 compatibility edit of the new runtime
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts "$py" scripts/apply_platform_runtime.py --platform linux-amd64
```

The installer does three things:

- creates a new Harbor 0.25.0 environment;
- applies the five reviewed patches listed in `release/runtime-patches.json`;
- verifies every package file against `release/harbor-package-files.json`. After the x86_64 edit, the reference is `release/harbor-amd64-package-files.json` instead.

`bench.py eval` refuses to run with any other Harbor.

### 2. Build the Qwen Code bundle

The bundle is Qwen Code 0.26.5 with Node 22.23.4 and npm 10.9.9. It is not redistributed, because it carries LGPL binaries. Build it from the locked sources; the builders check every file against the locks.

On x86_64:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts "$py" scripts/build_qwen_platform.py \
  --cache "$work/qwen-cache" --output "$work/qwen"
bundle="$work/qwen/bundle.json"
```

On aarch64, follow [runtime/qwen-code/README.md](runtime/qwen-code/README.md), then set `bundle` to the `bundle.json` it produces.

### 3. Serve a model

Any OpenAI-compatible endpoint works. The measured model is Qwen/Qwen3.6-35B-A3B at revision `995ad96eacd98c81ed38be0c5b274b04031597b0`. In the measurement, vLLM 0.19.0 served it on one GH200 with the arguments in `inference/qwen3.6-35b-a3b.json`:

```bash
vllm serve Qwen/Qwen3.6-35B-A3B --revision 995ad96eacd98c81ed38be0c5b274b04031597b0 \
  --served-model-name qwen3.6-35b-a3b --host 127.0.0.1 --port 8000 \
  --dtype bfloat16 --max-model-len 131072 --gpu-memory-utilization 0.90 --max-num-seqs 1 \
  --language-model-only --enable-auto-tool-choice --tool-call-parser qwen3_coder \
  --reasoning-parser qwen3 --enable-prefix-caching --enable-log-requests --generation-config vllm \
  --override-generation-config '{"temperature": 0.6, "top_p": 0.95, "top_k": 20, "min_p": 0.0, "presence_penalty": 0.0, "repetition_penalty": 1.0}'
```

- **Locked vLLM environments:** `inference/` for aarch64 and `inference/x86_64/` for x86_64. Install one with `UV_PROJECT_ENVIRONMENT=<dir> uv sync --locked --project inference --python 3.12`, using `--project inference/x86_64` on x86_64.
- **Build tools:** vLLM builds some kernels at start-up, so it needs a CUDA 12 toolkit in `CUDA_HOME` and a C/C++ compiler.
- **Seed:** each measured batch also passed its own `--seed` (`server_seed` in `release/batches.json`).
- **Concurrency:** `--max-num-seqs 1` serves one request at a time, as in the measurement.
- **H100:** nobody has tested whether these arguments fit an 80 GB H100 ([docs/h100-worker.md](docs/h100-worker.md)).

### 4. Check everything without a model

```bash
export OPENAI_API_KEY=local-no-auth   # the endpoint's key; any non-empty value if it has none
"$py" scripts/bench.py eval --manifest test-v1 --dry-run \
  --base-url http://127.0.0.1:8000/v1 --model qwen3.6-35b-a3b --qwen-bundle "$bundle" \
  --assets "$work/assets" --output "$work/test-v1-qwen3.6"
```

The dry run does the following:

- downloads and verifies the 17 task archives;
- points each task at its local image path;
- renders the 68 Harbor configs and has Harbor validate them;
- confirms on GHCR that every image tag still holds the recorded SIF.

It pulls no image and sends no model request. `warnings_for_a_real_run` in its output lists anything that would stop a real run. `--arch` defaults to the host's architecture.

To check the containers and verifiers without a model, run Harbor's oracle agent. It applies each task's reference solution, needs no endpoint, and every task should score 1. The amd64 images were checked this way when they were built.

```bash
"$py" scripts/bench.py eval --manifest test-v1 --agent oracle --attempts 1 \
  --assets "$work/assets" --output "$work/test-v1-oracle"
```

### 5. Run the evaluation

```bash
export OPENAI_API_KEY=...   # your endpoint's key
"$py" scripts/bench.py eval --manifest test-v1 \
  --base-url http://127.0.0.1:8000/v1 --model qwen3.6-35b-a3b --qwen-bundle "$bundle" \
  --assets "$work/assets" --output "$work/test-v1-qwen3.6"
```

- **Model name:** pass `--model` exactly as `GET <base-url>/models` lists the served name. The run checks this first, and Qwen Code receives the name unchanged.
- **What runs:** the images are pulled and their SHA256 checked. Then `harbor run` runs each task and attempt in turn, 17 tasks × 4 attempts.
- **Time:** each attempt is bounded by the task's native agent budget (10 to 67 minutes) plus its verifier budget. All 68 attempts together are bounded by about 85 hours.
- **What differs from the measured configs:** only the endpoint, the model name, the API key variable, the attempt count and paths. Sampling, budgets, retries and Qwen Code's settings are those of the task's template.
- **Interrupting:** stop it at any time and run the same command again. Finished attempts are kept, and an unfinished one starts over. An output directory that holds a different evaluation is refused.
- **Subsets:** `--tasks KEY,KEY` or `--tasks @FILE` runs a subset; `--attempts N` changes the attempt count.

### 6. Read the score

The run prints a table and writes `summary.json` in the output directory:

- **Native reward** of an attempt: the task's own verifier result (`verifier/reward.txt`, Harbor's `verifier_result.rewards`). It is 1 if all the task's tests pass and 0 otherwise.
- **`score.mean_reward`**: the mean native reward over all planned attempts (68 for `test-v1`). An attempt that ended without a reward counts as 0. Report this number, together with the manifest name and the attempt count.
- `score.task_mean_reward` is the mean of the per-task means. `trials_finished` and `complete` tell whether every attempt ran.
- **Per-attempt records:** each attempt has a status, a reward, Harbor's exception type if there was one, and the path of its `result.json`. Each trial directory keeps Qwen Code's logs and trajectory under `agent/` and the verifier output under `verifier/`.

The published experiment also audited each submission independently. There, a success needed native and audit acceptance of the same submission. The audit needs private material, so `bench.py eval` reports native scores only, and they are not comparable with the experiment's joint scores.

An attempt that failed for an environment reason, not because of the agent, also scores 0. Check `exception` in `summary.json` and the attempt's `verifier/test-stdout.txt`. To repeat such an attempt, delete its `runs/<task>--<version>/jobs/attempt-NN` directory and run the same command again. Never repeat an attempt because of its score.

## Known issues

- **DEB tasks need network access while they are scored.**
  - Their verifier runs `dbt deps` (see the task's `tests/test_outputs.py`), which resolves dbt packages on hub.getdbt.com. The measured runs had network access.
  - In one evaluation whose containers could not reach hub.getdbt.com, `deb__dbt-fix-email-attribution` and `deb__dbt-fix-multi-touch-attribution` failed to install their packages in almost every attempt. Those attempts scored 0 whatever the agent did.
  - Before you compare scores, check those attempts' `verifier/test-stdout.txt` for a failed `dbt deps`, such as an error resolving hub.getdbt.com.
- **Fixed client settings.** The templates have Qwen Code request `max_tokens` 32768, temperature 0.6 and top_p 0.95, with a 131072-token context window. Every request also carries `chat_template_kwargs: {"enable_thinking": true}`. These settings are part of the protocol and stay the same for other models. An endpoint that rejects these fields, or has a smaller context window, will fail unless you put a proxy in front of it.
- **ripgrep on 64K-page kernels.** The measurement ran on 64K-page aarch64 kernels, where Qwen Code's bundled ripgrep cannot start. In every measured attempt, the agent's search tool fell back to Qwen Code's built-in grep (see section 3 of `docs/experiment-protocol.md`). On 4K-page kernels, including x86_64, ripgrep works, so the agent's tools differ from the measurement.
- **Architectures.**
  - All measurements ran on linux-arm64 (GH200).
  - The amd64 images were rebuilt from the same recipes, and each passed a reference-solution check when it was built. No model has been evaluated on amd64.
  - `eval-test-v1` has no amd64 image for its 4 Spider tasks. Its 3 DEB tasks share one DEB image. Its amd64 build scored 1 on all three task versions with the oracle agent on 2026-12-01, but no model has run them on amd64.
- **Apptainer's fakeroot command.**
  - Without an `/etc/subuid` entry, Apptainer's `--fakeroot` mode also uses the host's `fakeroot` command when one is installed. That command's daemon remembers file types by inode.
  - Harbor deletes staging files on the host while a container runs. Later uploads whose files reuse those inodes then fail inside the container, and Harbor reports `AddTestsDirError`.
  - `bench.py eval` therefore sets `APPTAINER_IGNORE_FAKEROOT_COMMAND=1`, which keeps only the root-mapped user namespace. Set the variable to `false` to keep the fakeroot command.
- **Native scores only.** See [Read the score](#6-read-the-score).

## Reproduce the LoRA evaluation

The LoRA evaluation ran on the 7 tasks of `eval-test-v1`, 8 attempts each. It compared Qwen3.6-35B-A3B with and without the dbt-bench LoRA adapter. Sampling was temperature 0.6, top_p 0.95 and top_k 20, and each model server handled one trial at a time.

The adapter is the Hugging Face repository [`lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA`](https://huggingface.co/lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA). Its `scripts/serve_vllm.sh` starts vLLM 0.19.0 and serves the base model as `qwen3.6-35b-a3b-base` and the adapter as `qwen3.6-35b-a3b`. With that server running:

```bash
for model in qwen3.6-35b-a3b-base qwen3.6-35b-a3b; do
  "$py" scripts/bench.py eval --manifest eval-test-v1 \
    --base-url http://127.0.0.1:8000/v1 --model "$model" --qwen-bundle "$bundle" \
    --assets "$work/assets" --output "$work/eval-test-v1-$model"
done
```

- The two evaluations run one after the other, so the server never has more than one trial. To go faster, run separate servers, each with one evaluation or one `--tasks` subset, and keep one trial per server.
- On amd64, add `--tasks deb__dbt-customer-risk-scoring,deb__dbt-fix-email-attribution,deb__dbt-fix-multi-touch-attribution`, because the Spider tasks have no amd64 image.
- Before you compare the two models, check the two attribution tasks for `dbt deps` failures (see [Known issues](#known-issues)). The comparison on the adapter's model card leaves these two tasks out for that reason.

## What was tested

`bench.py eval` and the manifests were checked on 2026-12-01. The host was an x86_64 machine without a GPU, running Apptainer 1.4.1 unprivileged, and the runtime and the bundle were built with the commands above. These checks ran:

- `--dry-run` of all 17 `test-v1` tasks, once for linux-amd64 and once for linux-arm64. Each run validated 68 configs and confirmed 17 image tags on GHCR.
- `--dry-run` of `eval-test-v1` and `train-v1` on every architecture that has their images.
- The oracle agent on `ade__ade-bench-ana-eng003` (linux-amd64). The image was pulled and verified, and the task scored 1.
- The oracle agent on the 3 DEB tasks of `eval-test-v1` (linux-amd64, with network access). All three scored 1.
- Qwen Code on the same task against a stub endpoint that answers every request with a short text:
  - the bundle installed in the container;
  - the endpoint received the served model name and the API key;
  - the verifier scored 0.
- The unit tests in `tests/test_eval.py` and `tests/test_manifests.py`. They include a full run against local stand-ins for the Release, GHCR, the endpoint and Harbor.

Not done: a run with a real model or on a GPU, any run on an aarch64 host, executing any DEB or Spider task, or a complete evaluation. The measured results in this repository come from the measurement workflow in [docs/measurement-workers.md](docs/measurement-workers.md), not from `bench.py eval`.

## Repository layout

- `scripts/bench.py`: the entry point. Its `eval` subcommand runs evaluations and is implemented in `scripts/eval_tools.py`. Measurement workers use `prepare`, `check`, `sbatch-command`, `inspect`, `export` and `import`.
- `release/manifests/`: the task manifests, and the Harbor config templates of the next-v1 and train tasks. `scripts/build_manifests.py` writes them.
- `catalog/`: the task catalog, the measurement population and the frozen split ([catalog/README.md](catalog/README.md)).
- `runtime/`, `inference/`, `patches/`: the locks for Harbor, Qwen Code and vLLM, and the reviewed Harbor and task patches.
- `images/`: build recipes of the images ([images/README.md](images/README.md)).
- `validation/`, `ledger/`, `configs/`: the qualification checkers, the measurement ledger and the protocol files.
- `docs/`: protocol and decisions. [measurement-workers.md](docs/measurement-workers.md) covers the measurement, and [artifacts.md](docs/artifacts.md) covers fetching assets by hand.
- `archive/`: superseded scripts and phase-era documents ([archive/README.md](archive/README.md)).

## Measurement workers

The v1 difficulty measurement ran in batches claimed through the shared ledger. All 35 batches finished on 2026-11-15, and no batch is open. The worker instructions are in [docs/measurement-workers.md](docs/measurement-workers.md) and [AGENTS.md](AGENTS.md).

## CPU regression checks

```bash
PYTHONPATH=src:scripts "$py" -m unittest tests.test_eval tests.test_manifests tests.test_frozen_split \
  tests.test_release_portability tests.test_comparison tests.test_validation \
  tests.test_reporting tests.test_training_purpose_exclusion tests.test_runtime_timeout_v2 \
  tests.test_runtime_patch_chain tests.test_result_transfer tests.test_platform_support -v
```

These checks use small fixtures and do not count as benchmark runs. Older task-specific tests and scripts may also need the external qualification archive; their source is kept for review and reuse. See the [experiment protocol](docs/experiment-protocol.md), the [release scope](docs/release-scope.md) and [asset acquisition](docs/artifacts.md).

## License

The code, patches, checkers and documentation in this repository are licensed under the Apache License 2.0 (`LICENSE`). Task content derives from ADE-bench (Apache-2.0), Spider 2.0 / Spider2-DBT (MIT) and data-eng-bench (Apache-2.0). These and the other third-party components keep their own licenses; see `NOTICE` and `release/third-party-notices/`. The published images are based on Debian 13. `release/third-party-notices/os-sources-unique.tsv` lists the Debian source package and version behind every installed package, with a snapshot.debian.org link; `os-source-packages.tsv` gives the per-image list.
