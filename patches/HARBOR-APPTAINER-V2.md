# Harbor 0.25.0 patches for the Apptainer (singularity) backend (DBT Bench v2)

Three patches against stock Harbor 0.25.0 (PyPI `harbor==0.25.0`, the version the runtime lock pins). They change
its singularity backend; the third also changes `trial/trial.py` and `models/trial/error_policy.py`, which every
backend uses. They are Harbor 0.25.0 source with changes, so they are under Harbor's license, Apache-2.0.

## The runtime

`runtime/pyproject.toml` and `runtime/uv.lock` (in this repository) are the Harbor runtime our checks ran on both architectures: Harbor
0.25.0 and its dependencies at the lock's versions. `runtime/uv.lock` has sha256
`a47c7fa5f6ce4924f6cfcf28e4f0cda3755af100ffc5fac8c1b2133f27361edd`.
Install it with `uv sync --frozen` in `runtime/`; the venv is `runtime/.venv`. The x86_64 Docker check ran that
install as it is; the aarch64 Apptainer check ran it with the three patches below.

## Order and how to apply

Apply all three, in this order, to that install's `harbor` package directory (`<site-packages>/harbor`). From the
repository root:

```bash
P="$PWD"
cd "$("$P/runtime/.venv/bin/python" -c 'import harbor, os; print(os.path.dirname(harbor.__file__))')"
patch -p1 --forward < "$P/patches/harbor-025-apptainer-exec-v1/change.patch"
patch -p1 --forward < "$P/patches/harbor-025-apptainer-lifecycle-v1/change.patch"
patch -p1 --forward < "$P/patches/harbor-025-apptainer-timeout-v2/patch.diff"
```

Each patch starts from the previous one's output. Check every file before and after (sha256):

| patch | file | before | after |
|---|---|---|---|
| 01 | `environments/singularity/singularity.py` | `c1de39bcbd6fd1e13d7275923e0d595d9fa9b19144eaefc173e103d3caef3e2f` | `9ed93d8221f63a1bc55196c4253855ffcf85c36641609ef500d243515d4faf79` |
| 01 | `environments/singularity/server.py` | `8f7ad4195d6809febdec947b64c5e415ca79b61f135714117411b1e866a7e4b5` | `9e2631641a53c80a3b64117e9bd527a1b8ef95128753d8bc42808b50d9125a5e` |
| 02 | `environments/singularity/singularity.py` | `9ed93d8221f63a1bc55196c4253855ffcf85c36641609ef500d243515d4faf79` | `96f51912f84d8197a90e06ebf41f43cd2da188ac412859b6e7679407aab5aa41` |
| 03 | `environments/singularity/singularity.py` | `96f51912f84d8197a90e06ebf41f43cd2da188ac412859b6e7679407aab5aa41` | `c2ec3f60f56092e34dfc1ddf9bf72a9a77726e2c320688da7365237b880c4d5a` |
| 03 | `environments/singularity/server.py` | `9e2631641a53c80a3b64117e9bd527a1b8ef95128753d8bc42808b50d9125a5e` | `acecef3519624b337f345c51a98a6775f36194412d4f31e75c27cf164da76ab7` |
| 03 | `trial/trial.py` | `d6ab11b45f5d90d5cb898c5eaf1fb5aec113860c041f35034109ad464939ca96` | `c1007387aac065a69ca586a26bb925acba13cc9803705c5cadcf636d547d841f` |
| 03 | `models/trial/error_policy.py` | `448bf2b23023cb1f3591bf6a480fac75350d770979020631c2a2c484ccd4b89f` | `d5a898c606b2cea439dac50e34d807e0ce6b42ba99bfaea54e1f98b893417af0` |

The first row of each file is stock Harbor 0.25.0.

## What each one does

1. **exec-v1.** It runs commands without `su` when the requested user is root and the process is already UID 0, as
   in a root-mapped user namespace, where `su` fails to reset supplementary groups. It also keeps the image's `PATH`
   instead of putting `/usr/bin` first.
2. **lifecycle-v1.** Each container session runs in its own process group, which is reaped on normal stop,
   replacement, startup failure and memory termination. Without it, orphaned per-trial servers were left behind.
3. **timeout-v2.** The exec RPC has no hidden 600 s read deadline: the agent and verifier phases own their deadlines.
   A cancelled or timed-out command's process tree is confirmed stopped before output is captured or the task is
   verified. Transport failures are kept apart from phase timeouts.

Each patch folder's `metadata.json` is its own record: reason, files, regression evidence.
`release/runtime-patches-v2.json` lists the three in this order, with the sha256 of each patch file and metadata.json.

## Checks

- Verified on an x86_64 host: all three applied in this order to a fresh install of `runtime/uv.lock`. Every before
  and after hash matched, nothing was left over, and the patched modules import.
- The aarch64 check (the oracle and nop on every shipped tree with all three patches, plus an agent command and a
  verifier command that each ran 610 s) is reported in `docs/RELEASE-NOTES-v2.md`, under "The checks we ran on v2".
