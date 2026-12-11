# DBT Bench v2: how we made and checked it

The [README](../README.md) says what DBT Bench is and how to run it. This file gives the background: which upstream
tasks v2 starts from, what v2.1 and v2.2 changed, the checks we ran on each version, and the reasons behind
some of the README's requirements.

## Which tasks

This release starts from 133 of the 236 tasks in the three upstream benchmarks:
- 55 of Spider2-DBT's 68;
- 14 of ADE-bench's 65 (16 with the variants f1003-hard and f1010-medium): every one of its 13 tasks that ask
  for a new model, by instruction text and start state, and one that asks for a repair. 23 of its 65 carry the tag
  `model-creation` or `analysis`; the other 9 of those were not reviewed for this release;
- the 64 DEB tasks whose task.toml category is `analytics`.

The other 103 (13 from Spider2-DBT, 51 from ADE-bench, 39 from DEB) were not reviewed for this release. Leaving them
out says nothing about their quality.

Tasks we found broken, or whose data has no usable license, are left out ([`DATA-NOTICE.md`](../DATA-NOTICE.md), "Not
in this release").

## v2.2

v2.2 revises v2.1, which is on the Release
[`assets-v2.1-20261205`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v2.1-20261205). It has the
same 97 tasks, images, job configs and time limits. Ninety of the 97 archives are byte-identical to v2.1's.
Seven changed, and five of those changed only `instruction.md`.

### Two changes withdrawn

Two changes made in v2 replaced the original reference's answer with our own reading of an instruction that
left the point open, and carried through v2.1 unchanged. v2.2 withdraws both: the instruction, the expected
rows and the reference solution return to the original's reading, and the instruction now states that
reading rather than leaving it implicit.

- **`deb__dbt-basket-composition-analysis`**, `basket_size_analysis.category_velocity_score`. The question is
  what the average a category's transition count is compared against. Ours was the mean of that count over
  the four categories; the original's is all transitions divided by the number of distinct from-categories,
  and it counts a transition on both of its sides, so a self-transition counts twice. One cell moves, Medium
  Basket, 65 to 85, in the primary expected file and in its accepted alternative.
- **`deb__dbt-customer-cohort-retention`**, `cohort_summary.retention_month_6` and `retention_month_12`. The
  question is what a month inside the data in which nobody of the cohort ordered should hold. Ours was 0.00;
  the original's is NULL, because the value comes from a `cohort_retention` row that exists only when
  somebody ordered. Sixteen cells move from 0.00 to NULL, so the column pair holds 34 NULLs of 48.

Withdrawing them also removed the four circular citations reported in `docs/EXPECTED-ANSWERS.md` section
7.1 — `contradicts instruction.md L<n>` citations that quoted instruction text this project had itself
added — and the two rows those changes held in `release/changes/REPLACED-REFERENCES.md`.

### The rounding rule, and what the v2.1 audit left out

The v2.1 audit above says in its own words that it covered every rule of the added layer against its task's
instruction "except the rounding rules (how many decimals a column is rounded to), which v2's review set".
This is what that exclusion left.

Five tasks state, in a rule covering the whole task, that monetary values are rounded to 2 decimal places.
That rule also reaches one staging or intermediate money column whose expected rows hold the source value
unrounded and which our layer compares exactly. An answer that applied the stated rule to that column failed
that deliverable, and the verifier is conjunctive, so the whole task scored 0. An answer that ignored the
rule on that column matched it and could pass. So these five did not fail everybody: they separated answers
by whether they followed an instruction rather than by whether they were right, which is harder to notice
than a task nobody passes.

v2.2 adds one sentence per task saying the column is the source value and not rounded, in the phrasing seven
other tasks in this release already used. No expected value changed. The five are
`deb__dbt-rfm-customer-segmentation`, `deb__dbt-fulfillment-sla`, `deb__dbt-weekly-sales-growth`,
`deb__dbt-product-performance-metrics` and `deb__dbt-customer-lifetime-value`.

The same sentence and the same expected rows were in v2, so scores recorded against either v2 or v2.1 carry
this. Nothing flagged it in either release: a task that always returns 0 is not distinguishable from a hard
task by its score alone. It was found by reading each task's rounding sentences against the column contracts
our own layer compares — the pairing the v2.1 audit had excluded — over all 97 tasks and 603 of their 606
numeric columns, the other three being columns that reading could not decide. `docs/EXPECTED-ANSWERS.md`
section 7.2 gives the per-task detail and section 7.4 the adjacent class, columns whose required precision
the text never states, which was measured over all 425 such columns and is empty.

### The checks we ran on v2.2

- **An oracle trial per withdrawn task**, run on the tree whose `task_version` is the one in
  `release/assets-v2.json`, inside the task's own image and under the verifier the archive carries, at 1 CPU
  and 4 GB — below the 2 and 8 GB the tasks declare. Both scored 1 with no timeout and no verifier error, so
  each reverted task's own reference solution reproduces that task's reverted expected rows. The five
  instruction-only tasks changed no expected row and no solution, so their archives are v2.1's trees with one
  instruction line each.
- **The other 90 `CHANGES.md` and the 90 archives** compared against v2.1's: identical, none differing.
- **A render control before any record was re-rendered**: feeding v2's own change records and v2's
  instruction through the same renderer reproduces the published v2 part of all seven files byte for byte, so
  a difference in the output is the record edit and nothing else. `release/changes/REPLACED-REFERENCES.md`
  was not re-rendered at all — two rows were deleted — because the published file carries escaping the
  renderer does not emit, and regenerating it would have undone an earlier repair.
- **Cross-consistency over all 97 tasks** between `release/assets-v2.json`, both manifests, both task lists
  and the staged archives, on task version, filename, byte count, archive hash, tree and tests-tree hashes,
  and each URL naming this archive in this tag. This now runs on every pull request: see
  `scripts/release_records_check.py`.
- **The container images, read-only against the registry** before the Release: all 102 tags the manifests
  name are present with the digest recorded for them, checked with a control that a tag which cannot exist
  answers 404.
- **The published Release, end to end**: an archive fetched from the URL a manifest records returns the byte
  count and the sha256 that `release/assets-v2.json` records for it.

## v2.1

v2.1 revises v2, which is on the Release
[`assets-v2-20261203`](https://github.com/zhuconv/dbt-bench/releases/tag/assets-v2-20261203). It has the same 97
tasks, images, job configs and time limits. Only the instructions and the added verifier layer, in `tests/next-v2/`,
changed: no task's start state, environment, own tests or reference solution did.

### In every task

- **The instruction** ends with a new paragraph: a column that holds a number, such as an amount, count, rate, score,
  age, rank, sequence number or year, must have a SQL numeric type, not text; identifiers and codes written with
  digits, such as ids and zip codes, are not covered. The added layer already required this.
- **The added layer** is verifier 1.1, which:
  - rebuilds the agent's project with the dbt packages the task declares, installed offline, so an answer that
    rewrote `packages.yml`, ran `dbt clean` or removed the installed packages is still rebuilt;
  - fails a deliverable that DuckDB can't read in full as that deliverable, with DuckDB's error as the reason,
    instead of ending as a verifier error;
  - finds the dbt profile in `~/.dbt/profiles.yml` when the project has none, where a task allows it (three DEB
    tasks);
  - accepts either rounding at a nested tie, a tie that exists only when another tie is rounded one way, where a
    task's `tests/next-v2/expected/ties.json` lists one, as at any other tie there; the values computed from it must
    follow the answer's choice. Only dbt-customer-lifetime-value's file lists nested ties.

### The audit

We audited every rule of the added layer against its task's instruction, except the rounding rules (how many
decimals a column is rounded to), which v2's review set. A rule is one thing the layer checks: a column's values or
SQL type, a NOT NULL or key, a deliverable's materialization or location, or a rule in the task's `checks.py`. For
each rule we asked whether the instruction states it, whether it follows from what the instruction states, or whether
the task's own tests already enforce it. Where a rule had none of these, v2.1 relaxes it, or adds the sentence that
states it where the reference's choice is the one the task needs.

Besides the changes in every task, v2.1 relaxes the added layer's rules in 62 tasks (37 DEB, 20 Spider2-DBT, 5
ADE-bench) and adds instruction text in 22 (12 DEB, 5 Spider2-DBT, 5 ADE-bench), 67 tasks in all. In 3 more, only
the instruction line numbers that the task's checks cite were corrected. The main kinds of change:
- **Types.** A column that is NULL in every row of the reference may have any type, where the instruction doesn't
  give one. Where the task keeps a type that the instruction didn't state, such as a DATE, a TIMESTAMP or a BOOLEAN,
  a sentence now states it.
- **Columns the instruction doesn't define**, such as source-relation names and some timestamps, are no longer
  compared.
- **Empty counts and sums** may be NULL instead of 0 where the instruction doesn't say which. Where the task keeps
  the reference's 0, a sentence now says so.
- **Other readings the instruction allows** are accepted, such as values computed from rounded totals, codes and
  names kept as stored, figures as of another date, or values within a tolerance where the instruction fixes no
  precision.
- **Project rules** in `checks.py` accept other forms the instruction allows, such as another materialization,
  ephemeral models, added staging files or another SQL form.
- **Definitions.** Where the task needs one reading that the instruction leaves open, such as a window's end date or
  which standard deviation, a sentence now states it.
- **Packages.** In 8 DEB tasks, whose own tests run dbt without installing packages, the instruction now asks to
  leave the installed dbt packages in place.

Each change is in the v2.1 section of its task's `CHANGES.md`, with its reason. What stays strict is listed in the
README, under [Known strictness](../README.md#known-strictness-beyond-the-tasks-own-tests).

### The checks we ran on v2.1

**Regression runs.** For each task we keep a set of test answers: its reference solution, an empty submission,
answers written to pass or fail particular checks, and recorded answers from earlier runs that led to a change. We
ran them through the v2.1 verifier in two rounds. The first round, on an early build of v2.1, met every expectation
over 1061 cases. The second round ran on the final trees, which differ from the released ones only in the
verifier's version string. It re-ran the 11 tasks with a `tests/next-v2/expected/ties.json` and took the other 86
tasks' results from the first round, because between the two builds their trees differ only in the version string
and in verifier code that runs only for tasks with that file. Over the second round's 1134 cases:
- every reference solution scored 1 and every empty submission 0;
- each of the 114 answers written for v2.1 passed or failed as intended;
- the 4 recorded answers that v2.1 was meant to accept now pass, and every other answer kept its score;
- 12 test answers were retired, because v2.1 relaxed the rule each was written to break.

**x86_64, Docker.** We ran `job-docker.json` as shipped on the released trees of all 97 tasks with Harbor's oracle and
nop agents, on Docker with no network, with Harbor as installed (no patches). No network is Harbor's egress control,
turned on by `network_mode = "no-network"`: Harbor still lets an agent reach its own inference host when it can tell
which one that is, and a job config can allow more hosts with `extra_allowed_hosts`. In our x86_64 runs, no host was
allowed through: oracle and nop have no inference host, and `job-docker.json` sets no `extra_allowed_hosts`. No task
step needs the network: the dbt packages are installed in the images. Every oracle scored 1 and every nop 0, over 194
trials.

**aarch64, Apptainer.** We ran `job-apptainer.json` as shipped on the released trees of all 97 tasks with Harbor's
oracle and nop agents, on Apptainer 1.5.3, a non-setuid install, with fuse-overlayfs on `PATH` and Harbor's three
patches. The config runs eight trials at a time. Unlike the x86_64 run, these trials ran with the network on: Harbor
0.25's singularity backend can't turn it off. A check on the host, outside the trials, found the internet reachable over
HTTPS. Every oracle scored 1 and every nop 0, over 194 trials. That includes dbt-abc-classification's oracle, which
scored 0 in v2's aarch64 run: v2 fixed its reference solution (see [DuckDB 1.2.2 on aarch64](#duckdb-122-on-aarch64))
and re-ran only that task, and the fix holds in this full run. The timeout patch, which removes a hidden 600 s read
deadline on commands, passed its checks too: an agent command and a verifier command each ran 610 s without being
stopped at 600 s.

## The checks we ran on v2

**x86_64, Docker.** We ran `job-docker.json` as shipped on all 97 tasks with Harbor's oracle and nop agents, on
Docker with no network, with Harbor as installed (no patches). Every oracle scored 1 and every nop 0, over 194
trials. The config runs two trials at a time: that was our machine's container limit, not a task need.

**aarch64, Apptainer.** We ran `job-apptainer.json` as shipped on all 97 tasks with Harbor's oracle and nop agents, on
Apptainer 1.5.3, a non-setuid install, with fuse-overlayfs on `PATH` and Harbor's three patches. The config runs eight
trials at a time. Unlike the x86_64 run, these trials ran with the network on: Harbor 0.25's singularity backend can't
turn it off. Over 194 trials, every nop scored 0 and every oracle 1 except dbt-abc-classification's, which scored 0 (see
the next section). The timeout patch's checks passed too: an agent command and a verifier command each ran 610 s without
being stopped at 600 s.

## DuckDB 1.2.2 on aarch64

dbt-abc-classification's failure comes from a bug in DuckDB 1.2.2's aarch64 build: a comparison such as
`rank <= ceil(0.2 * n)`, with BIGINT `rank` and `n` so that `ceil()` takes a 128-bit DECIMAL, can be false in every
row. Which syntactic positions it affects we could not pin down: two runs of ours, on different data and expressions,
agreed only that it is wrong inside `FILTER (WHERE ...)`. It reproduces through the DuckDB Python wheel, which these
images use, and not through the official 1.2.2 aarch64 command-line build. On x86 the same DuckDB gets it right, and
on DuckDB 2.0.1 the aarch64 wheel gets it right too. The task's expected rows are correct, so only its reference
solution changed: we rewrote its one such condition in whole numbers, as `rank * 5 <= n + 4`. An agent's SQL with
that pattern can fail on aarch64 and pass on x86.

After this change we ran dbt-abc-classification again, and its oracle scored 1 and its nop 0 on both architectures:
on x86 with `job-docker.json` as shipped and no network, and on aarch64 in the Apptainer setup above, on its shipped
SIF, with two oracle trials.

## The images

**Image ids on Docker.** An x86_64 image is tagged `v2-linux-amd64-<image id>`. The 64 hex digits are the image id,
that is the image's config digest, which Docker reports as the image id with its classic image store. With the
containerd image store, Docker reports the manifest digest instead, which the images index and the manifests give as
`registry_digest`; `scripts/deploy_task.py` accepts either.

**The SIFs.** After the build, we edited the definition files and labels in the aarch64 SIFs, to remove build-host
paths and to label each image with its own env_id and family; every other file in each SIF is byte for byte the same
as in the image we tested. v2.1's aarch64 run, above, ran on these edited SIFs as shipped.

## fuse-overlayfs

Where Apptainer is a non-setuid install, Harbor's Apptainer flags give a kernel overlay in which a folder that ships
in the image can't be removed once emptied, so `dbt deps` fails in the ADE-bench and Spider2-DBT images. With
fuse-overlayfs on `PATH`, Apptainer uses it instead.

## Verifier time limits

The README's [Scoring](../README.md#scoring) section gives the rule for the verifier's two shares. The two shares also
fit in each task's verifier limit with at least 10 s to spare.
