# DBT Bench

DBT Bench is a set of 97 tasks for coding agents. Each asks the agent to write or fix dbt models over a DuckDB
database. The tasks are revised from three public benchmarks:

| Source | Tasks | Train | Test |
|---|---|---|---|
| Spider2-DBT | 30 | 20 | 10 |
| ADE-bench | 16 | 12 | 4 |
| DEB (data-eng-bench) | 51 | 41 | 10 |
| **Total** | **97** | **73** | **24** |

Almost every task asks for new dbt models: by instruction text and start state, 91 of the 95 upstream tasks in this
release ask the agent to build a model, and 4 ask it to repair one. Seven DEB tasks are described as fixing
something, but five of those give a full specification to rebuild against. No task in this release asks the agent to
repair a model in place after working out the fault for itself. None of the upstream tasks on refactoring,
incremental models and snapshots, or project upkeep are included. Each task runs in
[Harbor](https://github.com/harbor-framework/harbor) and scores 0 or 1: it passes only when the task's own tests and our
added verifier layer both pass. Because we revised the tasks and added that verifier layer, scores here are not
comparable with DBT Bench v1, v2 or the upstream benchmarks.

This is **v2.2**, published on Release
[`assets-v2.2-20261211`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v2.2-20261211). For task lists,
per-task change logs, replaced references and earlier releases, see [Versions and provenance](#versions-and-provenance).

## Quick start

You run the tasks with Harbor 0.25.0: on x86_64 with Docker, or on aarch64 with Apptainer. Create a working folder of
your own and run the commands below inside it; `$repo` denotes your checkout of this repository. The shipped job configs
read deployed tasks from `tasks/` and write results to `jobs/`, both inside the folder Harbor runs in. The commands
below fetch and deploy all 97 tasks; to run a subset, take each task's archive `url`, image `ref` and SIF `uri` from the
manifests.

### What you need

- **Harbor 0.25.0.** Pinned with its dependencies in [`runtime/pyproject.toml`](runtime/pyproject.toml) and
  [`runtime/uv.lock`](runtime/uv.lock), which require Python 3.12 or 3.13. Install it with uv by running
  `uv sync --frozen` in `runtime/`; Harbor is then in `runtime/.venv`.
- **Python 3.11 or later** for [`scripts/deploy_task.py`](scripts/deploy_task.py), which uses only the standard library.
- **The 51 prebuilt images**, public in `ghcr.io/zhuconv/dbt-bench-images` (pulling needs no login). Across the 97
  tasks, 46 of the 51 DEB tasks share the DEB base image, and the remaining 51 tasks (the rest of DEB, plus Spider2-DBT
  and ADE-bench) use their own task or family image.
  - **x86_64:** Docker images tagged `v2-linux-amd64-<image id>`, 341-835 MB each to pull, about 2 GB in all for the 51
    images because they share layers.
  - **aarch64:** SIF files tagged `v2-linux-arm64-<sha256>`, where the 64 hex digits are the file's sha256, pulled over
    ORAS with `apptainer pull`. The files are 215-370 MB each, about 12 GB in all.
- **Container runtime:** Docker on x86_64, or Apptainer and the rest listed under
  [aarch64: Apptainer](#aarch64-apptainer) on aarch64.

### Get the tasks

The tasks ship on the Release as per-task archives named `<key>--<version>.tar.gz` (323 MB for all 97), where a task's
`<key>` is its source and name, such as `deb__dbt-consolidate`. The manifests,
[`release/manifests/test-v2.json`](release/manifests/test-v2.json) and
[`train-v2.json`](release/manifests/train-v2.json), list every task with its archive (URL, size, sha256 and tree hash),
its images per architecture, its time limits, its job configs and its `CHANGES.md`.

Download the Release's files into `archives/`, check them against its `SHA256SUMS`, and extract the archives into
`tree/`:

```bash
url=https://github.com/zhuconv/dbt-bench/releases/download/assets-v2.2-20261211
mkdir -p archives tree && cd archives
curl -fsSLO "$url/SHA256SUMS"
awk -v u="$url" '{print u "/" $2}' SHA256SUMS | xargs -n1 curl -fsSLO
sha256sum -c SHA256SUMS
cd .. && for f in archives/*.tar.gz; do tar -xzf "$f" -C tree; done
```

**What each archive contains.** Each archive holds the Harbor task directory `<key>/` (there is no `README.md` inside an
archive; `activity001`'s archive also holds its GPL-3.0 text and notice at the archive root beside `<key>/`, see
[Licenses](#licenses)). Every `<key>/` across all 97 archives contains:
- `task.toml` and `instruction.md`: the Harbor task configuration and the task instruction;
- `environment/`: the start state the agent gets;
- `solution/`: the reference solution;
- `tests/`: the task's own tests, and `tests/next-v2/`, our added verifier layer;
- `tests/next-v2/dbt_bench_verifier/`: the verifier package, byte-identical across all 97 archives
  (`VERSION = 'next-v2-verifier/1.1'` in `__init__.py`; 10 `.py` files: `__init__.py`, `comparison.py`, `dbstate.py`,
  `gold.py`, `main.py`, `project.py`, `project_rules.py`, `tables.py`, `ties.py`, `values.py`);
- `tests/next-v2/task.json`: the per-task rules.

Present where a task uses them or carries them from upstream:
- `tests/next-v2/expected/*.jsonl`: the expected output rows, in most tasks, plus `tests/next-v2/expected/ties.json` in
  the 11 DEB tasks that have one;
- `tests/next-v2/checks.py`: the per-task project rules, in the 72 tasks that have one;
- `job-config.yaml` at `<key>/`'s top level in some DEB tasks, and upstream directories (`project/`, `scripts/`,
  `seeds/` including `solution__*.csv` answer seeds, `solutions/` and `setup/`) in some ADE-bench tasks.

Downloading the Release therefore puts the reference solution and the scoring code on disk for every task, and the
expected output rows for most tasks, `test` tasks included. See [Splits and contamination](#splits-and-contamination)
for what `train` and `test` mean here.

### x86_64: Docker

1. Pull the images. For all 51:
   ```bash
   python3 -c 'import json,sys; print("\n".join(e["x86_64"]["ref"] for e in json.load(sys.stdin).values()))' \
     < "$repo/release/images-index.json" | xargs -n1 docker pull
   ```
2. Deploy the tasks into `tasks/`:
   ```bash
   for d in tree/*/; do k=$(basename "$d"); python3 "$repo/scripts/deploy_task.py" --backend docker \
     --network no-network --tree "tree/$k" --dest "tasks/$k" --index "$repo/release/images-index.json"; done
   ```
   A task's `task.toml` names its image by env_id. `scripts/deploy_task.py` copies the task and sets the copy's
   `docker_image` to that env_id's image in [`release/images-index.json`](release/images-index.json), after checking
   that the local image's id matches the index's `image_id` (reported by Docker's classic image store) or
   `registry_digest` (reported by its containerd image store). It also sets `network_mode = "no-network"`, which turns
   on Harbor's egress control for the task (this is egress filtering, not an offline mode; see
   [Your own agent](#your-own-agent)). Nothing else in the copy changes.
3. Run the job: `"$repo/runtime/.venv/bin/harbor" run -c "$repo/release/jobs/job-docker.json"`.

[`job-docker.json`](release/jobs/job-docker.json) uses Harbor's `docker` environment and removes each trial's containers
afterwards (`"delete": true`). It runs two trials at a time, and each trial runs two containers, the task's and Harbor's
egress sidecar; set `n_concurrent_trials` to suit your machine.

### aarch64: Apptainer

What you need, besides [What you need](#what-you-need) above:
- **Apptainer with `--fakeroot`**, which needs unprivileged user namespaces. DEB tasks copy their start state into
  `/app` when the container starts (`environment/files/setup.sh`, which Harbor runs first). Without fakeroot the copy
  fails and the error names the fix.
- **`APPTAINER_IGNORE_FAKEROOT_COMMAND=1`** where a host `fakeroot` command is installed. Otherwise Apptainer uses that
  command, and Harbor fails to stage the tests.
- **`singularity` on `PATH`:** Harbor calls it, and a symlink to `apptainer` works.
- **fuse-overlayfs v1.18 on `PATH`, where Apptainer is a non-setuid install.** Without it, `dbt deps` fails there in the
  ADE-bench and Spider2-DBT images ([why](docs/RELEASE-NOTES-v2.md#fuse-overlayfs)). Get it from its
  [release page](https://github.com/containers/fuse-overlayfs/releases/tag/v1.18): the aarch64 static binary,
  `fuse-overlayfs-aarch64`, has sha256 `82fed736197b2a881a822e5357b488796f654e8371ce8573a1592331510a0133`.
- **Harbor's patches:** three patches to Harbor 0.25.0, in [`patches/`](patches/). Apply them to the runtime's install
  in the order and with the commands in [`patches/HARBOR-APPTAINER-V2.md`](patches/HARBOR-APPTAINER-V2.md), which also
  says what each one changes.

Steps:
1. Pull the SIFs with ORAS into a folder of their own, here `sifs/`, each named `image-<sha256>.sif` as in the images
   index, and copy the index there. For all 51:
   ```bash
   mkdir -p sifs && cp "$repo/release/images-index.json" sifs/
   python3 -c 'import json,sys; print("\n".join(e["aarch64"]["sha256"] for e in json.load(sys.stdin).values()))' \
     < sifs/images-index.json | while read s; do
     apptainer pull "sifs/image-$s.sif" "oras://ghcr.io/zhuconv/dbt-bench-images:v2-linux-arm64-$s"; done
   ```
2. Deploy the tasks with that copy of the index, which finds the SIFs beside it; the tool checks each SIF's sha256:
   ```bash
   for d in tree/*/; do k=$(basename "$d"); python3 "$repo/scripts/deploy_task.py" --backend apptainer \
     --network keep --tree "tree/$k" --dest "tasks/$k" --index sifs/images-index.json; done
   ```
   Apptainer allows only `keep`, because Harbor 0.25's singularity backend can't turn the network off. Where that
   matters, run on hosts without internet access.
3. Run the job: `"$repo/runtime/.venv/bin/harbor" run -c "$repo/release/jobs/job-apptainer.json"`.

[`job-apptainer.json`](release/jobs/job-apptainer.json) is `job-docker.json` with three differences: the environment
type is `singularity`, with `"kwargs": {"singularity_no_mount": "home,tmp,cwd,hostfs,bind-paths"}` and no `delete`; and
it runs eight trials at a time.

DuckDB 1.2.2's aarch64 build gets some filters on `ceil()` of a 128-bit DECIMAL wrong, such as `rank <= ceil(0.2 * n)`
with BIGINT `rank` and `n`, so an agent's SQL can fail on aarch64 and pass on x86: see
[the release notes](docs/RELEASE-NOTES-v2.md#duckdb-122-on-aarch64).

### Your own agent

Both job configs:
- set `DB_TYPE=duckdb` for the environment, the agents and the verifier. DuckDB is the only database the tasks use.
- keep `timeout_multiplier` at 1.0, because the verifier's two shares are fixed in `tests/test.sh`.
- run each task once, with no retries.
- run Harbor's `oracle` and `nop` agents. To run your own agent, replace them with Harbor agent entries (name, model and
  the rest, as Harbor documents them), and keep `"env": {"DB_TYPE": "duckdb"}` in each.

No task step needs the network, because the dbt packages are installed in the images. On Docker,
`network_mode = "no-network"` turns on Harbor's egress control rather than cutting off all network access: Harbor still
lets an agent reach its own inference host when it can tell which one that is, and a job config can allow more hosts
with `extra_allowed_hosts`.

## Scoring

Each task scores 0 or 1. It scores 1 only when the task's own tests (native) **and** our added verifier layer both pass.
Anything else scores 0, including a verifier error or a timeout.

After the agent finishes, `tests/test.sh` runs the native tests unchanged, then the added layer (`tests/next-v2/`). The
added layer:
- puts the agent's project files back as they were before the native tests ran;
- checks that dbt, the image's package store and, where a task pins the date, the clock are as shipped, and that any
  package left in `dbt_packages/` matches the shipped copy (a removed package is reinstalled for the rebuild, not
  failed);
- resets the database to its start state and rebuilds the agent's dbt project, so every required table must be built by
  its own model in the project;
- checks that the input tables are unchanged;
- compares each required table with expected rows fixed before the run, by SQL type, with per-column tolerances;
- runs a task's own checks where its instruction states a rule, such as a row order or a profile setting.

Across the 97 tasks, the added layer checks:
- the values in each deliverable's columns against the reference, including columns the task's own tests don't read
  (3285 columns in 238 of the 239 deliverables over the 97 tasks; the other must exist with its columns);
- each column's SQL type family, where the task's `task.json` sets one;
- NOT NULL and keys, where the task's `task.json` sets them (129 and 172 deliverables);
- the materialization, where the task's `task.json` sets one (94 deliverables);
- per-task rules in `tests/next-v2/checks.py` (72 tasks), such as a row order or a profile setting.

Each task's `tests/next-v2/task.json` and `checks.py` are the full list. Inside the trial logs,
`/logs/verifier/next-v2.json` gives each check's result and reason, and `native-reward.txt` next to it keeps the native
result.

**Time limits.**
- **Agent:** each task keeps the upstream time limit and resources in `task.toml`.
- **Verifier:** the limit is split into two fixed shares, one for the native tests and one for the added layer, and each
  share is at least three times what we measured on one CPU. Running out of either share scores 0.
- **Changed limits:** two verifier limits were raised so that both shares fit: dbt-price-elasticity's, from 3000 to
  3600 s, and ade-bench-airbnb007's, from 300 to 500 s. No other limit or resource changed: agent time limits, CPUs,
  memory, storage and build timeouts are as in the tasks we started from.

### Known strictness beyond the tasks' own tests

The added layer can reject an answer that a task's own tests accept:
- **Columns and rules the native tests skip.** It checks every column, type family, NOT NULL, key, materialization and
  project rule configured in `task.json` and `checks.py` (listed above under [Scoring](#scoring)), including outputs a
  task's own tests do not read.
- **SQL numeric types.** Numeric answers must use SQL numeric types, as the last paragraph of each instruction states;
  digit strings are rejected even where a task's own test accepts them.
- **Project rebuild.** Required tables must come from rebuilding the dbt project on a reset database (see
  [Scoring](#scoring)); tables written outside the project do not count.
- **Stricter rounding and NULL rules.** Where the added layer's rounding is stricter than a task's own tests on the
  columns those tests check, and wherever the recorded answers we re-ran show it rejecting a rounding or a NULL those
  tests accept, the instruction states the rule (marked T1 in the task's `CHANGES.md`).
- **Rounding ties.** Where a column's `task.json` entry declares `round_places` (38 DEB and 4 ADE-bench tasks), the
  added layer accepts the exact value rounded to that many places, and at a tie accepts either rounding. In the 11 DEB
  tasks with a `tests/next-v2/expected/ties.json`, values computed from a tie must follow the answer's choice. Two
  limits remain:
  - A nested tie (a tie that exists only when another tie is rounded one way) is accepted either way only in
    dbt-customer-lifetime-value, the one task where we looked for them. The other 10 tasks with a `ties.json` keep v2's
    tie handling: there, a nested tie, if there is one, is accepted only one way.
  - Every other numeric column is compared with the reference as stored, exactly or within its tolerance, with no rule
    for ties.

Every non-rounding rule in the added layer was audited for v2.1 to check that the instruction states or implies it or
the native tests already enforce it: rules with none of these were relaxed (62 tasks) or stated in the instruction where
the task needs the reference's choice (22 tasks), alongside the numeric-types paragraph and verifier 1.1 in every task.
The v2.1 section of each task's `CHANGES.md` lists its changes, and [the release notes](docs/RELEASE-NOTES-v2.md#v21)
sum them up.

The added layer can also be **narrower** than a task's own tests, where our expected answer follows one reading of an
instruction that leaves the point open. [docs/EXPECTED-ANSWERS.md](docs/EXPECTED-ANSWERS.md) lists every task where we
know that to be so, and gives the measured figures for where our layer is the stricter of the two.

## Splits and contamination

Every task keeps the label frozen on 2026-11-17 for DBT Bench v1, described in [catalog/README.md](catalog/README.md).
Labels were assigned by family, so related tasks (variants of one task, or tasks on one project) always share a label.
The counts are in the table at the top of this file, and [`release/splits-v2.json`](release/splits-v2.json) lists each
task's label with the version and sha256 of the frozen file it was taken from.

- **train**: tasks that may be trained on.
- **test**: tasks we held out of our own training.

All tasks and their reference solutions are public, upstream and here, and the Release archives here also include the
expected output rows and scoring code (see [Get the tasks](#get-the-tasks)), so later models may have seen any of them,
`test` tasks included.

Our released model was trained on `train` tasks only. It is the LoRA adapter
[`lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA`](https://huggingface.co/lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA) on Hugging
Face.

## Versions and provenance

- **v2.2 (current):** Release
  [`assets-v2.2-20261211`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v2.2-20261211). Revises v2.1 on the
  same 97 tasks and images. Seven tasks have new archives: two where we withdrew a change that had replaced the
  original reference's answer with our own reading of an ambiguous instruction, and five where a task-wide rounding rule
  reached a money column whose expected rows are compared unrounded, so each instruction now says that
  column is the source value and not rounded. The other 90 archives are v2.1's, unchanged.
  Each changed task's `release/changes/<key>/CHANGES.md` has a `v2.2` section listing what moved and why.
- **v2.1:** Release
  [`assets-v2.1-20261205`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v2.1-20261205). Revises v2 on the
  same 97 tasks and images, with the added layer's rules audited against each task's instruction (see
  [Known strictness](#known-strictness-beyond-the-tasks-own-tests)); see
  [docs/RELEASE-NOTES-v2.md](docs/RELEASE-NOTES-v2.md) for what v2.1 changed and how we made and checked both.
- **v2:** Release [`assets-v2-20261203`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v2-20261203).
- **v1:** Described in [docs/README-v1.md](docs/README-v1.md), with task archives on Release
  [`assets-v1-20261112`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v1-20261112).
- **Task lists:** [`release/task-lists-v2.md`](release/task-lists-v2.md) and
  [`task-lists-v2.json`](release/task-lists-v2.json) list the 97 tasks with their benchmark, split, dataset, data
  license, archive sha256 and tree sha256.
- **Per-task change logs:** We reviewed each task and fixed its instruction, expected outputs or reference solution
  where needed. Each task's `release/changes/<key>/CHANGES.md` lists our changes and why (`<key>` is the task's source
  and name, such as `deb__dbt-consolidate`). The `evidence/` paths and sha256 hashes cited in `CHANGES.md` name our
  internal records, which are not part of the release.
- **Expected answers:** [`docs/EXPECTED-ANSWERS.md`](docs/EXPECTED-ANSWERS.md) says which parts of the
  expected answers are ours, and lists every task where our expected answer follows a reading we chose
  over another reading the task's own instruction allows.
- **Replaced references:** [`release/changes/REPLACED-REFERENCES.md`](release/changes/REPLACED-REFERENCES.md) lists
  every task whose reference solution or expected outputs we replaced, with what was wrong with the original.

## Licenses

- **Our code** (the added verifier layer, scripts, packaging and `scripts/deploy_task.py`): Apache-2.0, in
  [`LICENSE`](LICENSE).
- **Harbor's patches** are Harbor source with our changes, so they are under Harbor's license, Apache-2.0.
- **Task files** keep their upstream licenses: Spider2-DBT MIT, ADE-bench Apache-2.0, DEB Apache-2.0 with its NOTICE,
  and Harbor's packaged copies Apache-2.0.
- **Data**, and the expected outputs computed from it, keep each dataset's license: see
  [`DATA-NOTICE.md`](DATA-NOTICE.md).
  - Two datasets are NonCommercial (CC BY-NC-SA 4.0): f1 and airbnb.
  - The 11 tasks that use them may be used for non-commercial purposes only.
- **activity001**, from Spider2-DBT, is a separate GPL-3.0 component. Its archive holds the GPL-3.0 text and the
  component's notice at its root, beside the task directory, and [`components/gpl-3.0/`](components/gpl-3.0/) holds the
  text with a README that says where each copy is and repeats the notice.
- **Software in the images** keeps its own license, with its text in the image.
- **Software you install yourself**, such as Harbor, Apptainer and fuse-overlayfs (GPL-2.0), keeps its own license. The
  release doesn't include it.
- **License files:** [`LICENSES/`](LICENSES/) holds the full texts, from SPDX license-list-data v3.29.0.
  [`release/third-party-notices/`](release/third-party-notices/) holds the upstream notices, DEB's NOTICE among them.

## Credits

The tasks come from three benchmarks. Please cite them as their authors ask.

**Spider2-DBT** is part of Spider 2.0 (https://github.com/xlang-ai/Spider2). Its README asks for this citation:

```bibtex
@misc{lei2024spider2,
      title={Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows}, 
      author={Fangyu Lei and Jixuan Chen and Yuxiao Ye and Ruisheng Cao and Dongchan Shin and Hongjin Su and Zhaoqing Suo and Hongcheng Gao and Wenjing Hu and Pengcheng Yin and Victor Zhong and Caiming Xiong and Ruoxi Sun and Qian Liu and Sida Wang and Tao Yu},
      year={2024},
      eprint={2411.07763},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2411.07763}, 
}
```

**ADE-bench** (https://github.com/dbt-labs/ade-bench): at the commit we used, the repository gives no citation, so
cite the repository.

**DEB**, data-eng-bench (https://github.com/Snowflake-Labs/data-eng-bench), gives its citation in `CITATION.cff`:

```yaml
cff-version: 1.2.0
message: "If you use data-eng-bench in your research, please cite it as below."
title: "data-eng-bench: a data-engineering benchmark for coding agents"
abstract: >-
  103 realistic dbt data-engineering tasks (analytics models, dimensional
  modeling, incremental models, and bug-fixes) for evaluating AI coding agents,
  runnable hermetically on DuckDB or against Snowflake.
authors:
  - name: "Snowflake Inc."
repository-code: "https://github.com/Snowflake-Labs/data-eng-bench"
license: Apache-2.0
version: "1.0.0"
date-released: "2026-07-29"
keywords:
  - benchmark
  - coding-agents
  - dbt
  - data-engineering
  - snowflake
  - duckdb
```

The Spider2-DBT and ADE-bench tasks came to us as Harbor's packaged copies
([harbor-datasets](https://huggingface.co/datasets/harborframework/harbor-datasets)). We run all the tasks with
Harbor.
