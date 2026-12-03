# activity001: a separate GPL-3.0 component

`spider2__activity001` (Spider2-DBT activity001) uses data under GPL-3.0, so it ships as a separate component with the license text. It is a train task, listed in `release/manifests/train-v2.json`.

- Its archive on Release assets-v2-20261203 is `spider2__activity001--next-v2-5c59e51eb04bf1a5.tar.gz`. It holds the task directory `spider2__activity001/`, the license text `spider2__activity001--GPL-3.0.txt` and the notice `spider2__activity001--NOTICE.txt` at the archive root.
- The license text is also a Release asset, `spider2__activity001--GPL-3.0.txt`, and it is `GPL-3.0.txt` in this folder.
- The rest of DBT Bench v2 is not under GPL-3.0: see `LICENSE`, `LICENSES/` and `DATA-NOTICE.md`.

## Notice

This is the notice `spider2__activity001--NOTICE.txt` at the archive root, word for word.

```text
NOTICE: spider2__activity001, a separate GPL-3.0 component of DBT Bench v2

Paths in this notice are inside the task directory, spider2__activity001/,
unless they name the DBT Bench repository.

License
  This component, the DBT Bench v2 task spider2__activity001, is released
  under the GNU General Public License, version 3 (GPL-3.0). The license is
  the GPL-3.0 text beside this notice: spider2__activity001--GPL-3.0.txt in
  the task's archive and on the Release, and GPL-3.0.txt in components/gpl-3.0/
  of the DBT Bench repository, https://github.com/zhuconv/dbt-bench.
  The dbt package dbt_utils, in environment/dbt_project/dbt_packages/dbt_utils/,
  keeps its own license, Apache-2.0, whose text is in that folder.

Upstream
  The task's data, its dbt project and the expected outputs computed from them
  come from the integration tests of dbt-activity-schema, by Teghan Nightengale
  and Bryce Codell, as Spider2-DBT packaged them:
  https://github.com/tnightengale/dbt-activity-schema at commit
  a56760029b88675164f3b377a725b992adda80b4, under GPL-3.0.

Modified by the DBT Bench maintainers
  On 2026-11-25 we made these changes to the parts that come from
  dbt-activity-schema:
  - C1: we removed from the start database,
    environment/dbt_project/activity.duckdb, the two upstream test fixtures
    output__aggregate_after_1 and output__aggregate_all_ever_1, which held
    the task's expected outputs.
  - C2 and C3: we made the dbt project build as shipped. Its packages.yml now
    declares dbt_utils 1.0.0 and dbt_activity_schema 0.4.1, which the models
    need. The upstream seed files are not shipped, so the provided models read
    the activity tables with source() instead of ref(), through a new
    models/activity_sources.yml.
  - C5: we wrote a reference solution, in solution/, from the package's
    integration-test models for the two deliverables, with the same edit.
  Every change we made to this task, with its reason, is listed in
  release/changes/spider2__activity001/CHANGES.md in the DBT Bench repository.

Spider2-DBT and Harbor
  The task's instruction (instruction.md) and its original test files
  (tests/native-test.sh, tests/test_dbt.py and tests/config.json) come from
  Spider2-DBT, https://github.com/xlang-ai/Spider2, as Harbor packaged them in
  harborframework/harbor-datasets,
  https://huggingface.co/datasets/harborframework/harbor-datasets.
  tests/test_dbt.py is Harbor's port of Spider2's evaluation code.
  - Harbor's part is under Apache-2.0, whose text is LICENSES/Apache-2.0.txt
    in the DBT Bench repository.
  - Spider2's part is under this notice:

MIT License

Copyright (c) 2024 bird_sql

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
