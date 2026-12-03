# DBT Bench v2

DBT Bench v2 is a set of 97 tasks for coding agents. Each asks the agent to write or fix dbt models over a DuckDB
database. The tasks are revised from three public benchmarks:

| Source | Tasks | Train | Test |
|---|---|---|---|
| Spider2-DBT | 30 | 20 | 10 |
| ADE-bench | 16 | 12 | 4 |
| DEB (data-eng-bench) | 51 | 41 | 10 |
| **Total** | **97** | **73** | **24** |

96 tasks are public. The 97th, activity001 from Spider2-DBT, is a separate GPL-3.0 component. Its archive holds the
GPL-3.0 text and the component's notice at its root, the text is also on the Release beside the archive, and
[`components/gpl-3.0/`](components/gpl-3.0/) holds it with a README that names the archive and repeats the notice.

This release starts from 133 of the 236 tasks in the three upstream benchmarks:
- 55 of Spider2-DBT's 68;
- 14 of ADE-bench's 65, all tagged `model-creation` or `analysis` (16 with the variants f1003-hard and
  f1010-medium);
- the 64 DEB tasks whose task.toml category is `analytics`.

The other 103 (13 from Spider2-DBT, 51 from ADE-bench, 39 from DEB) were not reviewed for this release. Leaving them
out says nothing about their quality.

We reviewed each of these tasks and fixed its instruction, expected outputs or reference solution where needed. Tasks we found
broken, or whose data has no usable license, are left out ([`DATA-NOTICE.md`](DATA-NOTICE.md), "Not in this
release"). The release is mostly about writing new dbt models, plus seven DEB tasks that fix a broken or wrong model.
It has none of the upstream tasks on refactoring, incremental models and snapshots, or project upkeep. Each task's
`release/changes/<key>/CHANGES.md` lists our changes and why; a task's key is its source and name, such as
`deb__dbt-consolidate`. The `evidence/` paths and sha256 hashes cited in `CHANGES.md` name our internal records,
which are not part of the release. [`release/changes/REPLACED-REFERENCES.md`](release/changes/REPLACED-REFERENCES.md)
lists every task whose reference solution or expected outputs we replaced, with what was wrong with the original.

Scores here are not comparable with v1's or with the upstream benchmarks' scores: the tasks changed, and the reward
adds a layer of checks.

## Which version

This is **v2**, the current version. It follows v1's form:
- one archive per task, on the GitHub Release
  [`assets-v2-20261203`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v2-20261203);
- manifests per split, [`release/manifests/test-v2.json`](release/manifests/test-v2.json) and
  [`train-v2.json`](release/manifests/train-v2.json);
- images in `ghcr.io/zhuconv/dbt-bench-images`: Docker images for x86_64, and SIF files, pulled with ORAS, for
  aarch64.

The first version, DBT Bench v1, is described in [docs/README-v1.md](docs/README-v1.md), and its task archives are on
the Release [`assets-v1-20261112`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v1-20261112).

## Scoring

Each task scores 0 or 1. It scores 1 only when the task's own tests (native) **and** our added verifier layer both
pass. Anything else scores 0, including a verifier error or a timeout.

After the agent finishes, `tests/test.sh` runs the native tests unchanged, then the added layer. The added layer:
- puts the agent's project files back as they were before the native tests ran;
- checks that dbt, its installed packages and, where a task pins the date, the clock are as shipped;
- resets the database to its start state and rebuilds the agent's dbt project, so every required table must be
  built by its own model in the project;
- checks that the input tables are unchanged;
- compares each required table with expected rows fixed before the run, by SQL type, with per-column tolerances;
- runs a task's own checks where its instruction states a rule, such as a row order or a profile setting.

`/logs/verifier/next-v2.json` gives each check's result and reason. Next to it, `native-reward.txt` keeps the
native result.

**Time limits.**
- **Agent:** each task keeps the upstream time limit and resources in `task.toml`.
- **Verifier:** the limit is split into two fixed shares, one for the native tests and one for the added layer.
  Each share is at least three times the time we measured on one CPU, and the two shares fit in the limit with at
  least 10 s to spare. Running out of either share scores 0.
- **Changed limits:** two verifier limits were raised so that both shares fit: dbt-price-elasticity's, from 3000
  to 3600 s, and ade-bench-airbnb007's, from 300 to 500 s. No other limit or resource changed: agent time limits,
  CPUs, memory, storage and build timeouts are as in the tasks we started from.

## How to run

Each task is a [Harbor](https://github.com/harbor-framework/harbor) task directory: `task.toml`, `instruction.md`,
`environment/`, `tests/` and `solution/`.

**Where things are.** Paths are relative to this repository's root.
- The tasks ship as per-task archives on the Release `assets-v2-20261203`, named `<key>--<version>.tar.gz`.
  Each holds the task directory `<key>/`: extract it and use `<key>/` as the task directory. activity001's archive
  also holds `spider2__activity001--GPL-3.0.txt` and its notice, `spider2__activity001--NOTICE.txt`, at its root.
- [`release/manifests/test-v2.json`](release/manifests/test-v2.json) and
  [`train-v2.json`](release/manifests/train-v2.json) list every task with its archive (URL, size, sha256 and tree
  hash), its images per architecture, its time limits, its job configs and its `CHANGES.md`.
- [`release/task-lists-v2.md`](release/task-lists-v2.md) and [`task-lists-v2.json`](release/task-lists-v2.json) list
  the 97 tasks with their benchmark, split, dataset, data license, archive sha256 and tree sha256.
- The job configs are [`release/jobs/job-docker.json`](release/jobs/job-docker.json) and
  [`release/jobs/job-apptainer.json`](release/jobs/job-apptainer.json).
- The deploy tool is [`scripts/deploy_task.py`](scripts/deploy_task.py).
- The images index is [`release/images-index.json`](release/images-index.json). For each env_id it gives the x86_64
  image's published name, image id and registry digest, and the aarch64 SIF's file name and sha256.
- Each task's `CHANGES.md` is `release/changes/<key>/CHANGES.md`, and the replaced references are in
  [`release/changes/REPLACED-REFERENCES.md`](release/changes/REPLACED-REFERENCES.md).

What you need:
- **Harbor 0.25.0.** The release pins it, with its dependencies, in [`runtime/pyproject.toml`](runtime/pyproject.toml)
  and [`runtime/uv.lock`](runtime/uv.lock). They need Python 3.12 or 3.13. Install it with uv: `uv sync --frozen` in
  `runtime/`. Harbor is then in `runtime/.venv`.
- **Python 3.11 or later** for `scripts/deploy_task.py`, which uses only the standard library.
- **The images.** Each task runs in one of 51 prebuilt images: 46 of the 51 DEB tasks share the DEB base image, and
  the other 51 tasks use their own task or family image. The images are public in
  `ghcr.io/zhuconv/dbt-bench-images`, and pulling them needs no login; the manifests give each task's tags. Each
  image has one form per architecture:
  - x86_64: a Docker image tagged `v2-linux-amd64-<image id>`. The 64 hex digits are the image id, that is the
    image's config digest, which Docker reports as the image id with its classic image store. With the containerd
    image store, Docker reports the manifest digest instead, which the images index and the manifests give as
    `registry_digest`; `scripts/deploy_task.py` accepts either. The images are 341-835 MB each to pull, about 2 GB
    for all 51, since they share layers.
  - aarch64: a SIF file, pulled with ORAS and tagged `v2-linux-arm64-<sha256>`, where the 64 hex digits are the
    file's sha256. The files are 215-370 MB each, about 12 GB in all.

**Deploy the tasks.** A task's `task.toml` names its image by env_id: `docker_image = "<env_id>"`.
`scripts/deploy_task.py` copies a task and sets the copy's `docker_image` to the image for your backend, which it
reads from an images index such as `release/images-index.json`:

```json
{"<env_id>": {"family": "<family>",
              "x86_64": {"ref": "ghcr.io/zhuconv/dbt-bench-images:v2-linux-amd64-<id>", "image_id": "sha256:<id>",
                         "registry_digest": "sha256:<digest>"},
              "aarch64": {"path": "image-<sha256>.sif", "sha256": "<sha256>"}}}
```

On Docker it checks that the image's id is the index's `image_id` or `registry_digest`, and by default it sets
`network_mode = "no-network"`, which turns on Harbor's egress control for the task. Harbor still lets an agent reach
its own inference host when it can tell which one that is, and a job config can allow more hosts with
`extra_allowed_hosts`. On Apptainer the image is the SIF file at the entry's `path`, read from the index file's folder
when the path is relative, and the tool checks its sha256 when the index gives one. Nothing else in the copy changes.

**Run a job.** Work in a folder of your own; below, `$repo` is your checkout of this repository. Deploy the tasks
into `tasks/` there. The job configs read the tasks from `tasks/` (`"datasets": [{"path": "tasks"}]`) and write
their results to `jobs/`, both in the folder Harbor runs in. Both configs:
- set `DB_TYPE=duckdb` for the environment, the agents and the verifier. DuckDB is the only database the tasks use.
- keep `timeout_multiplier` at 1.0, because the verifier's two shares are fixed in `tests/test.sh`.
- run each task once, with no retries.
- run Harbor's `oracle` and `nop` agents. To run your own agent, replace them with Harbor agent entries (name, model
  and the rest, as Harbor documents them), and keep `"env": {"DB_TYPE": "duckdb"}` in each.

No task step needs the network: the dbt packages are installed in the images.

### x86_64: Docker

Pull the images, deploy each task and run the job. The first command pulls all 51 images; for some tasks only, run
`docker pull` on each one's x86_64 `ref`, from the manifests or the images index.

```bash
python3 -c 'import json,sys; print("\n".join(e["x86_64"]["ref"] for e in json.load(sys.stdin).values()))' \
  < "$repo/release/images-index.json" | xargs -n1 docker pull
python3 "$repo/scripts/deploy_task.py" --backend docker --network no-network --tree <key> --dest tasks/<key> \
  --index "$repo/release/images-index.json"
"$repo/runtime/.venv/bin/harbor" run -c "$repo/release/jobs/job-docker.json"
```

`job-docker.json` uses Harbor's `docker` environment and removes each trial's containers afterwards
(`"delete": true`). It runs two trials at a time. That was our machine's container limit, not a task need: each
trial runs two containers, the task's and Harbor's egress sidecar.

We ran `job-docker.json` as shipped on all 97 tasks with Harbor's oracle and nop agents, on Docker with no network,
with Harbor as installed (no patches). Every oracle scored 1 and every nop 0, over 194 trials.

### aarch64: Apptainer

What you need, besides the above:
- **Apptainer with `--fakeroot`**, which needs unprivileged user namespaces. DEB tasks copy their start state into
  `/app` when the container starts (`environment/files/setup.sh`, which Harbor runs first). Without fakeroot the
  copy fails and the error names the fix.
- **`APPTAINER_IGNORE_FAKEROOT_COMMAND=1`** where a host `fakeroot` command is installed. Otherwise Apptainer uses
  that command, and Harbor fails to stage the tests.
- **`singularity` on `PATH`:** Harbor calls it, and a symlink to `apptainer` works.
- **fuse-overlayfs v1.18 on `PATH`, where Apptainer is a non-setuid install.** There, Harbor's Apptainer flags give a
  kernel overlay in which a folder that ships in the image can't be removed once emptied, so `dbt deps` fails in
  the ADE-bench and Spider2-DBT images. With fuse-overlayfs on `PATH`, Apptainer uses it instead. Get it from its
  [release page](https://github.com/containers/fuse-overlayfs/releases/tag/v1.18): the aarch64 static binary,
  `fuse-overlayfs-aarch64`, has sha256 `82fed736197b2a881a822e5357b488796f654e8371ce8573a1592331510a0133`.
  fuse-overlayfs is a separate GPL-2.0 project; the release doesn't include it.
- **Harbor's patches:** three patches to Harbor 0.25.0, in [`patches/`](patches/). Apply them in this order to the
  runtime's install:
  1. `patches/harbor-025-apptainer-exec-v1/change.patch` runs commands without `su` when the process is already
     root in a root-mapped user namespace, and keeps the image's `PATH`.
  2. `patches/harbor-025-apptainer-lifecycle-v1/change.patch` runs each container session in its own process group,
     which is reaped on normal stop, replacement, startup failure and memory termination.
  3. `patches/harbor-025-apptainer-timeout-v2/patch.diff` removes a hidden 600 s read deadline on commands, so the
     agent and verifier phases own their deadlines. A cancelled or timed-out command's processes are confirmed
     stopped before its output is captured or the task is verified, and transport failures are kept apart from phase
     timeouts. This patch also changes `trial/trial.py` and `models/trial/error_policy.py`, which every backend uses.

  Each patch's folder also holds its `metadata.json`. [`patches/HARBOR-APPTAINER-V2.md`](patches/HARBOR-APPTAINER-V2.md)
  gives the commands and each file's sha256 before and after, and
  [`release/runtime-patches-v2.json`](release/runtime-patches-v2.json) lists the patches in order with their sha256.

Steps:
1. Pull the SIFs with ORAS into a folder of their own, here `sifs/`, each named `image-<sha256>.sif` as in the
   images index, and copy the index there. For all 51:
   ```bash
   mkdir -p sifs && cp "$repo/release/images-index.json" sifs/
   python3 -c 'import json,sys; print("\n".join(e["aarch64"]["sha256"] for e in json.load(sys.stdin).values()))' \
     < sifs/images-index.json | while read s; do
     apptainer pull "sifs/image-$s.sif" "oras://ghcr.io/zhuconv/dbt-bench-images:v2-linux-arm64-$s"; done
   ```
   For some tasks only, pull just their SIFs, from each one's `uri` in the manifests.
2. Deploy each task with that copy of the index, which finds the SIFs beside it:
   ```bash
   python3 "$repo/scripts/deploy_task.py" --backend apptainer --network keep --tree <key> --dest tasks/<key> \
     --index sifs/images-index.json
   ```
   Apptainer allows only `keep`, because Harbor 0.25's singularity backend can't turn the network off. Where that
   matters, run on hosts without internet access.
3. Run `"$repo/runtime/.venv/bin/harbor" run -c "$repo/release/jobs/job-apptainer.json"`.

`job-apptainer.json` is `job-docker.json` with three differences: the environment type is `singularity`, with
`"kwargs": {"singularity_no_mount": "home,tmp,cwd,hostfs,bind-paths"}` and no `delete`; and it runs eight trials at
a time.

We ran `job-apptainer.json` as shipped on all 97 tasks with Harbor's oracle and nop agents, on Apptainer 1.5.3, a
non-setuid install, with fuse-overlayfs on `PATH` and Harbor's three patches. Over 194 trials, every nop scored 0 and
every oracle 1 except dbt-abc-classification's, which scored 0. The timeout patch's checks passed too: an agent command
and a verifier command each ran 610 s without being stopped at 600 s.

That failure comes from a bug in DuckDB 1.2.2's aarch64 build: a comparison such as `rank <= ceil(0.2 * n)`, with
BIGINT `rank` and `n` so that `ceil()` takes a 128-bit DECIMAL, is false in every row when DuckDB uses it as a filter
(in `WHERE` or `FILTER`, or as one side of `AND`), though it is right as a column on its own. On x86 the same DuckDB
gets it right. The task's expected rows are correct, so only its reference solution changed: we rewrote its one such
condition in whole numbers, as `rank * 5 <= n + 4`. An agent's SQL with that pattern can fail on aarch64
and pass on x86.

After this change we ran dbt-abc-classification again, and its oracle scored 1 and its nop 0 on both architectures:
on x86 with `job-docker.json` as shipped and no network, and on aarch64 in the setup above, on its shipped SIF, with
two oracle trials.

After the build, we edited the definition files and labels in the aarch64 SIFs, to remove build-host paths and to
label each image with its own env_id and family; every other file in each SIF is byte for byte the same as in the
image we tested.

## Splits and contamination

Every task keeps the label frozen on 2026-11-17 for DBT Bench v1 ([docs/README-v1.md](docs/README-v1.md), Release
[`assets-v1-20261112`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v1-20261112)). That frozen split is
described in [catalog/README.md](catalog/README.md). Labels were assigned by family, so related tasks (variants of
one task, or tasks on one project) always share a label. The counts are in the table above.
[`release/splits-v2.json`](release/splits-v2.json) lists each task's label, with the version and sha256 of the frozen
file it was taken from.

- **train**: tasks that may be trained on.
- **test**: tasks we held out of our own training.

All tasks and their reference solutions are public, upstream and here, so later models may have seen any of them,
test tasks included.

Our released model was trained on train tasks only. It is the LoRA adapter
[`lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA`](https://huggingface.co/lanczos/Qwen3.6-35B-A3B-dbt-bench-LoRA) on Hugging
Face.

## Known strictness beyond the tasks' own tests

The added layer can fail an answer that a task's own tests accept:
- Numeric answers must use SQL numeric types. Digit strings are rejected even where a task's own test would accept
  them.
- Required tables must come from the dbt project. The database is reset and the project rebuilt (see Scoring), so
  tables written another way don't count.

Beyond a task's own tests, the added layer checks:
- the values in every deliverable column against the reference, including columns the task's own tests don't read
  (239 deliverables, 3330 columns over the 97 tasks);
- each column's SQL type family;
- NOT NULL and keys, where the task's `task.json` sets them (129 and 172 deliverables);
- the materialization, where the task's `task.json` sets one (95 deliverables);
- per-task rules in `tests/next-v2/checks.py` (71 tasks), such as a row order or a profile setting.

Each task's `tests/next-v2/task.json` and `checks.py` are the full list.

Where the added layer's rounding is stricter than a task's own tests on the columns those tests check, and wherever
the recorded answers we re-ran show it rejecting a rounding or a NULL those tests accept, the instruction states the
rule. The instruction text we added for this is in the entries marked T1 in each task's `CHANGES.md`.

An audit of the other rules against the instructions comes after this release, and what it finds goes into v2.1.

## Licenses

- **Our code** (the added verifier layer, scripts, packaging and `scripts/deploy_task.py`): Apache-2.0, in
  [`LICENSE`](LICENSE).
- **Harbor's patches** are Harbor source with our changes, so they are under Harbor's license, Apache-2.0.
- **Task files** keep their upstream licenses: Spider2-DBT MIT, ADE-bench Apache-2.0, DEB Apache-2.0 with its
  NOTICE, and Harbor's packaged copies Apache-2.0.
- **Data**, and the expected outputs computed from it, keep each dataset's license: see [`DATA-NOTICE.md`](DATA-NOTICE.md).
  - Two datasets are NonCommercial (CC BY-NC-SA 4.0): f1 and airbnb.
  - The 11 tasks that use them may be used for non-commercial purposes only.
- **activity001** is a GPL-3.0 component. The GPL-3.0 text and the component's notice are at its archive's root,
  the text is also beside the archive on the Release, and [`components/gpl-3.0/`](components/gpl-3.0/) holds it with
  a README that names the archive and repeats the notice.
- **Software in the images** keeps its own license, with its text in the image.
- **Software you install yourself**, such as Harbor, Apptainer and fuse-overlayfs (GPL-2.0), keeps its own license.
  The release doesn't include it.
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
