# Data notice

DBT Bench v2 redistributes tasks from three public benchmarks: ADE-bench, Spider2-DBT and DEB. This file says where each part comes from and under which terms it ships.

## Which terms apply to what

| Part | Terms |
|---|---|
| Our own code: the added verifier layer, scripts, packaging | Apache-2.0 (`LICENSE`) |
| Task files from ADE-bench ([dbt-labs/ade-bench](https://github.com/dbt-labs/ade-bench)): instructions, dbt projects, native tests, reference solutions | Apache-2.0 |
| Task files from Spider2-DBT ([xlang-ai/Spider2](https://github.com/xlang-ai/Spider2)) | MIT, "Copyright (c) 2024 bird_sql" |
| Task files and data from DEB ([Snowflake-Labs/data-eng-bench](https://github.com/Snowflake-Labs/data-eng-bench)) | Apache-2.0, with DEB's `NOTICE` in `release/third-party-notices/deb-notice.txt` |
| Harbor's packaged copies of these tasks ([harborframework/harbor-datasets](https://huggingface.co/datasets/harborframework/harbor-datasets)) | Apache-2.0 |
| Data: each task's DuckDB database and the expected outputs computed from it | the dataset's license, below |
| Third-party software in the task images | each part's own license, with its text in the image ("Software in the images", below) |

Expected outputs inherit the terms of the data they are computed from. Our changes to upstream files are listed in each task's `CHANGES.md`, at `release/changes/<key>/CHANGES.md`.

Two datasets are **NonCommercial**: f1 and airbnb ship under CC BY-NC-SA 4.0, so the tasks that use them may be used for non-commercial purposes only.

One task, activity001, is a **GPL-3.0 component**. It ships separately: its archive on the Release holds the GPL-3.0 text and the component's notice at its root, the text is also on the Release beside the archive, and `components/gpl-3.0/` holds the text with a README that names the archive and repeats the notice.

## Summary

| Dataset | Tasks in this release | Data license |
|---|---|---|
| 18 Fivetran package fixtures | the 27 tasks in the next table, 3 of them from ADE-bench | Apache-2.0 |
| f1 | ADE-bench: ade-bench-f1002, f1003, f1003-hard, f1009, f1010, f1010-medium, f1011. Spider2: f1001 | CC BY-NC-SA 4.0 |
| airbnb | ADE-bench: ade-bench-airbnb005, airbnb007. Spider2: airbnb002 | CC BY-NC-SA 4.0 |
| ana-eng (Northwind) | ADE-bench: ade-bench-ana-eng003, 004, 005, 006 | BSD-2-Clause notice (MyWind port) |
| hive | hive001 | Apache-2.0; population figures CC BY 4.0 |
| tickit | tickit001, tickit002 | CC BY-SA 4.0 |
| activity | activity001 | GPL-3.0, separate component |
| retail (DEB) | the DEB tasks | Apache-2.0 |

## Datasets

### Fivetran dbt package fixtures: Apache-2.0

These are synthetic integration-test seeds from Fivetran's dbt packages, which the Spider2 authors loaded into DuckDB when they ran each package. The databases also hold model outputs made by running the package code. The data are test fixtures with hashed or made-up names; we found no personal data. Upstream has no `NOTICE` file.

Credit: "Fivetran, *package* *version*, https://github.com/fivetran/*package*".

| Dataset | Tasks | Seeds from (project) | Changed upstream by Spider2 | Database sha256 |
|---|---|---|---|---|
| app_reporting | app_reporting001, 002 | dbt_apple_store_source v0.4.0, dbt_google_play_source v0.4.0 (dbt_app_reporting v0.4.0) | 2 `proceeds_reason` values in `sales_subscription_summary` | 22c633504148… |
| apple_store | apple_store001 | dbt_apple_store_source v0.4.0 (dbt_apple_store v0.4.0) | 5 columns in 2 subscription tables, e.g. spaces stripped from names | 5d90ded2f8e4… |
| google_play | google_play001, 002 | dbt_google_play_source v0.4.0 (dbt_google_play v0.4.0) | none | 746985198ec7… |
| greenhouse | greenhouse001 | dbt_greenhouse_source v0.6.0 (dbt_greenhouse v0.6.0) | none | 4fdaea6783eb… |
| hubspot | hubspot001 | dbt_hubspot_source v0.15.0 (dbt_hubspot v0.18.0) | none | 7cd1964c9480… |
| intercom | intercom001; ADE-bench: ade-bench-intercom001, 002, 003 | dbt_intercom_source v0.8.0 (dbt_intercom v0.9.1) | conversation IDs shortened in 4 tables | 0cce2124b037… (ADE-bench's copy is byte-identical) |
| jira | jira001 | dbt_jira_source v0.7.0 (dbt_jira v0.17.0) | none | 3484367a6a30… |
| lever | lever001 | dbt_lever_source v0.6.0 (dbt_lever v0.6.0) | none | 6e13a13ed16b… |
| marketo | marketo001 | dbt_marketo_source v0.11.0 (dbt_marketo v0.11.0) | none | e774df4afd93… |
| pendo | pendo001 | dbt_pendo_source v0.5.0 (dbt_pendo v0.5.0) | none | 4c8dd6b1eb23… |
| qualtrics | qualtrics001 | dbt_qualtrics_source v0.2.2 (dbt_qualtrics v0.2.0) | none | 1a27d9dbe079… |
| quickbooks | quickbooks001, 002 | dbt_quickbooks_source v0.10.1 (dbt_quickbooks v0.14.1) | none | e48307d56305…; quickbooks002: 186c69b06b94…, the same data |
| recharge | recharge001, 002 | dbt_recharge_source v0.3.1 (dbt_recharge v0.3.0) | none | e12a6fb8a5f8…; recharge002: cf7d7c0d4418…, the same data |
| shopify | shopify002 | dbt_shopify_source v0.12.1 (dbt_shopify v0.13.1) | integer IDs shortened in 12 tables; column `authorization` renamed `authorizationn` | fa63e1eaffbb… |
| shopify_holistic_reporting | shopify_holistic_reporting001 | the project's own seeds, dbt_shopify_holistic_reporting v0.6.0 | IDs shortened in 11 tables; a few phone and date values changed | ab0ce9379407… |
| social_media | social_media001 | dbt_facebook_pages_source v0.3.0, dbt_instagram_business_source v0.2.1, dbt_linkedin_pages_source v0.3.0, dbt_twitter_organic_source v0.3.0 (dbt_social_media_reporting v0.5.0) | large IDs shortened in 9 tables | cd600c54ec8f… |
| workday | workday001, 002 | the project's own seeds, dbt_workday v0.2.0 | none | dcd5016dfe46…; workday002: 059339ae4c17…, the same data |
| xero_new | xero_new001, 002 | dbt_xero_source v0.6.0 (dbt_xero v0.6.2) | `financial_year_end_month` changed from 12 to 2 | a404324b8a69…; xero_new002: dadc0d4c5138…, the same data |

The databases also hold the outputs of the package code. In four 002 tasks the database bytes differ from the 001 copy that was checked, because each copy holds other model-output tables; every table both copies hold is identical (row count, an order-free content hash and the columns, compared on 2026-12-01). quickbooks002 lacks 5 model-output tables of quickbooks001's copy; recharge002 holds 5 more, xero_new002 1 more, and workday002 holds `workday__organization_overview` instead of `workday__job_overview`. The comparison is in each change set's `evidence/d3-dbcmp.json`.

Two of these packages had no LICENSE file at the version Spider2 used. These versions predate the Apache-2.0 license that Fivetran later added to the repositories, and we ship them under that later Apache-2.0 grant:

- **shopify_holistic_reporting v0.6.0** (2024-07-16). Fivetran added Apache-2.0 to the repository on 2024-08-01, and all 39 seed files are byte-identical in the licensed v0.7.0.
- **social_media.** dbt_facebook_pages_source v0.3.0, dbt_instagram_business_source v0.2.1, dbt_linkedin_pages_source v0.3.0 and dbt_social_media_reporting v0.5.0 had no LICENSE at those tags; dbt_twitter_organic_source v0.3.0 had Apache-2.0. Fivetran added Apache-2.0 to the source repositories on 2024-08-01, and to dbt_social_media_reporting in v0.6.0 (2025-03-12). 16 of the 17 seed files are byte-identical at the licensed versions; `instagram_business_media_insights_data.csv` matches only the older one.

For both packages, the solution files are also byte-identical to the Apache-2.0 releases, v0.7.0 and v0.6.0.

### f1: Ergast motor-racing data, CC BY-NC-SA 4.0 (NonCommercial)

- **Source.** The Ergast Motor Racing database: seasons 1950 to 2024, results up to the race of 2024-09-01. It most likely came through the Kaggle upload "Formula 1 World Championship" by Rohan Rao. The dbt project's author added a 6-row `position_descriptions` table. All f1 tasks use one database, f1.duckdb (sha256 4b233007359d…); ADE-bench's copy is byte-identical to Spider2's. In f1001 and ade-bench-f1002 we removed from it the view `finishes_by_driver`, which held one of the answers (their `CHANGES.md`).
- **Terms.** Ergast allowed non-commercial use only ([terms, archived 2024-05-18](https://web.archive.org/web/20240518210519/https://ergast.com/mrd/terms/)). Its successor, Jolpica-F1, licenses the same data under CC BY-NC-SA 4.0 ([TERMS.md](https://github.com/jolpica/jolpica-f1/blob/main/TERMS.md)). Kaggle's CC0 label is not the steward's license. We ship the data and its expected outputs under CC BY-NC-SA 4.0.
- **Credit.** "Ergast Developer API (http://ergast.com/mrd)".

### airbnb: Inside Airbnb Berlin, as prepared for a dbt course, CC BY-NC-SA 4.0 (NonCommercial)

- **Source.** Inside Airbnb's Berlin data (listings, hosts and reviews, about 2021), as prepared for the "Complete dbt (Data Build Tool) Bootcamp" course, which added a sentiment label to each review. The prepared files were republished in [vnpedroso/dbt_postgres_airbnb](https://github.com/vnpedroso/dbt_postgres_airbnb/tree/24718818b8a83cd3f2a43256e1a577f5157577e2/raw_data) as RAW_TABLES.zip, and Spider2's airbnb.duckdb (sha256 5eea7229c617…) equals that zip exactly. ADE-bench's copy (29b83129330b…) removes stray backslashes from 2 listing names.
- **Terms.** Inside Airbnb's data is CC BY 4.0. The prepared files carry no license of their own; the course repository, [zoltanctoth/complete-dbt-bootcamp-zero-to-hero](https://github.com/zoltanctoth/complete-dbt-bootcamp-zero-to-hero), is CC BY-NC-SA 4.0. We ship the data and its expected outputs under CC BY-NC-SA 4.0, with the CC BY 4.0 credit to Inside Airbnb.
- **Credit.** "Inside Airbnb, Berlin, https://insideairbnb.com/get-the-data/ (CC BY 4.0); prepared for the Complete dbt Bootcamp, https://github.com/zoltanctoth/complete-dbt-bootcamp-zero-to-hero (CC BY-NC-SA 4.0)".
- **Citation.** Inside Airbnb's [data policy](https://insideairbnb.com/data-policies/) asks for a formal dataset citation in this form, adapted to the location, collection date and dataset used:

  Inside Airbnb. (2021). *Berlin Airbnb listings, hosts and reviews data, October 2021* [Data set]. Housing Justice Data Lab. https://insideairbnb.com/get-the-data/

  The collection month is inferred: the prepared files keep no scrape date, and the latest review in them is dated 2021-10-22.
- **Where to get the data.** These tables are a 2021 snapshot, kept so that the tasks run. Inside Airbnb asks people not to republish its data and thinks its own site gives the data its best context. For Airbnb data, use https://insideairbnb.com/get-the-data/ and follow its data policies (https://insideairbnb.com/data-policies/), not this copy.
- **Personal data.** The tables hold hosts' and reviewers' first names and review texts, as Inside Airbnb published them from public listings.

### ana-eng: Northwind Traders sample data, BSD-2-Clause notice

- **Source.** The "Northwind Traders" sample data from the Microsoft Access 2007/2010 template, taken from the lower_case schema of [MyWind](https://github.com/dalers/mywind), a MySQL port, exported to CSV and used by a dimensional-modelling dbt project. ADE-bench's analytics_engineering.duckdb (sha256 2d14bd7097fa…) is byte-identical to Spider2's. One customer row is duplicated (30 rows; MyWind has 29).
- **Terms.** Microsoft gives no explicit open license for this template content. The MyWind port is BSD-2-Clause, "Copyright (c) 2014, Dale Scott". We ship the data with MyWind's BSD-2-Clause notice and the credit below.
- **Credit.** "Northwind Traders sample database (Microsoft Access template), Microsoft Corporation; MySQL port MyWind, Copyright (c) 2014, Dale Scott, BSD-2-Clause".

### hive: Cloudera dbt-hive-example, Apache-2.0; population figures CC BY 4.0

- **Source.** The seeds of [cloudera/dbt-hive-example](https://github.com/cloudera/dbt-hive-example/tree/bb1c576b9b981d87f3292fd59445440e33ce0383/dbt_hive_demo/seeds):
  - COVID case and vaccine tables. Their numbers are random: the generator says they are modelled on ECDC's data but "totally random and NOT real".
  - ISO country codes.
  - 2020 populations, which appear to come from the World Bank's World Development Indicators.

  The database is hive.duckdb (sha256 1e8e160b0a29…).
- **Terms.** Apache-2.0, "Copyright 2022 Cloudera, Inc.". Keep that header in `dbt_project.yml` and `raw_covid.yml`.
- **Credit.** For the population figures: "World Bank, World Development Indicators (CC BY 4.0)".

### tickit: Amazon Redshift TICKIT sample database, CC BY-SA 4.0

- **Source.** The TICKIT sample database, a fictional ticket-sales site, from [tickitdb.zip](https://docs.aws.amazon.com/redshift/latest/gsg/samples/tickitdb.zip) on docs.aws.amazon.com, as used by [garystafford/dbt-redshift-demo](https://github.com/garystafford/dbt-redshift-demo). Both tasks use tickit.duckdb (sha256 239b92d28571…). 4 of its 7 tables are value-identical to AWS's files. In the other 3, `date.day` and `date.month` are stored as numbers instead of AWS's codes, and `saletime` and the `\N` null markers in `venueseats` are formatted differently.
- **Terms.** The data has no license of its own. AWS's site terms license the material hosted on docs.aws.amazon.com under CC BY-SA 4.0, so we treat the data as CC BY-SA 4.0, and release the TICKIT data and its expected outputs under CC BY-SA 4.0. The dbt models come from garystafford/dbt-redshift-demo (Apache-2.0).
- **Credit.** "Amazon Web Services, Amazon Redshift TICKIT sample database, https://docs.aws.amazon.com/redshift/latest/dg/c_sampledb.html (CC BY-SA 4.0)". The data are fictional; there is no personal data.

### activity: dbt-activity-schema test data, GPL-3.0, separate component

- **Source.** The integration-test seeds of [tnightengale/dbt-activity-schema](https://github.com/tnightengale/dbt-activity-schema/tree/a56760029b88675164f3b377a725b992adda80b4/integration_tests/seeds): 29 synthetic tables, all value-identical. Spider2's activity001 models are the package's integration-test models. The database is activity.duckdb (sha256 a65a9c8981ce…); we removed from it the two upstream expected-output fixtures `output__aggregate_after_1` and `output__aggregate_all_ever_1`, which held the task's answers (its `CHANGES.md`).
- **Terms.** GPL-3.0, from the repository's LICENSE, which does not say "only" or "or later". The task ships as a separate component: its archive on the Release holds the task directory, the GPL-3.0 text, `spider2__activity001--GPL-3.0.txt`, and the component's notice, `spider2__activity001--NOTICE.txt`, at its root, and the same GPL-3.0 text is a Release asset beside the archive. In this repository, `components/gpl-3.0/` holds the text and a README that names the archive and repeats the notice. Its data, expected outputs and models are GPL-3.0 and cannot be relicensed. Spider2's MIT terms cover the task's instruction and test script, which are Spider2's MIT work, and not the data, expected outputs and package models. The notice gives the upstream commit, our dated changes and Spider2's MIT notice.

### retail: DEB's synthetic retail warehouse, Apache-2.0

- **Source.** Snowflake-Labs/data-eng-bench. We took its tasks at commit [`a3278ad10282`](https://github.com/Snowflake-Labs/data-eng-bench/tree/a3278ad102829a6084dde086244a0ef665a8011c/tasks). DEB's `NOTICE` says the tasks, dbt models, verifiers and the retail dataset (retail.duckdb) are original works by Snowflake. It also says the dataset is a synthetic retail warehouse, with no real customer data and no third-party proprietary data.
- **Terms.** Apache-2.0, "Copyright 2026 Snowflake Inc.". DEB's `NOTICE` ships as `release/third-party-notices/deb-notice.txt`. It is the file at that commit (sha256 9353aad1df76…), and the text quoted here is from it.

## Software in the images

The task images we publish carry third-party software, each part under its own license. The task files and data in an image keep the terms given above. Each image holds the license texts of its software:
- Debian packages, including the Python modules and the Node.js installed as Debian packages: `/usr/share/doc/<package>/copyright`;
- Python packages installed with pip: the license files in each package's `*.dist-info` directory;
- dbt packages: each package's `LICENSE`, in `/opt/dbt-bench/dbt-packages/<package>/`;
- the Python interpreter: `/usr/local/lib/python3.<minor>/LICENSE.txt`;
- Node.js in the ADE-bench images: `/usr/local/LICENSE`, with npm's and corepack's in `/usr/local/lib/node_modules/`;
- software installed without its license text: `/opt/dbt-bench/licenses/<component>-<version>/`, dbt packages under `/opt/dbt-bench/licenses/dbt-packages/`. Each directory has a `SOURCE` file saying where its texts come from, and `/opt/dbt-bench/licenses/index.json` lists every component. This covers the DuckDB command-line tool (MIT), ripgrep (MIT or Unlicense) and, in the ADE-bench images, yq (MIT). It also covers the Python packages dbt-core (Apache-2.0) and duckdb (MIT), and in the DEB images pytimeparse and pytest-json-ctrf (both MIT). pytest-json-ctrf publishes no license text of its own, so its directory holds SPDX's MIT text and a note.

Six dbt packages in social_media001's image are Fivetran releases that predate their repositories' license: facebook_pages 0.3.0, facebook_pages_source 0.3.0, instagram_business 0.2.1, instagram_business_source 0.2.1, linkedin_pages 0.3.0 and linkedin_pages_source 0.3.0. Fivetran added Apache-2.0 to each repository on 2024-08-01, and we ship these versions under that later Apache-2.0 grant. Their texts are in `/opt/dbt-bench/licenses/dbt-packages/`, because the packages themselves have none.

The dbt packages in the images are 43 versions of 32 packages. None of these releases has a `NOTICE` file.

| Package | Versions | License |
|---|---|---|
| [apple_store](https://github.com/fivetran/dbt_apple_store) | 0.4.0 | Apache-2.0 |
| [apple_store_source](https://github.com/fivetran/dbt_apple_store_source) | 0.4.0 | Apache-2.0 |
| [dbt_activity_schema](https://github.com/tnightengale/dbt-activity-schema) | 0.4.1 | GPL-3.0, only in activity001's image (see activity, above) |
| [dbt_date](https://github.com/calogica/dbt-date) | 0.10.1 | Apache-2.0 |
| [dbt_utils](https://github.com/dbt-labs/dbt-utils) | 0.8.0, 0.9.2, 1.0.0, 1.1.1, 1.3.0, 1.3.2, 1.3.3, 1.4.1 | Apache-2.0 |
| [facebook_pages](https://github.com/fivetran/dbt_facebook_pages) | 0.3.0 | Apache-2.0, the later grant (above) |
| [facebook_pages_source](https://github.com/fivetran/dbt_facebook_pages_source) | 0.3.0 | Apache-2.0, the later grant (above) |
| [fivetran_utils](https://github.com/fivetran/dbt_fivetran_utils) | 0.4.10, 0.4.11, 0.4.13 | Apache-2.0 |
| [google_play](https://github.com/fivetran/dbt_google_play) | 0.4.0 | Apache-2.0 |
| [google_play_source](https://github.com/fivetran/dbt_google_play_source) | 0.4.0 | Apache-2.0 |
| [greenhouse_source](https://github.com/fivetran/dbt_greenhouse_source) | 0.6.0 | Apache-2.0 |
| [hubspot_source](https://github.com/fivetran/dbt_hubspot_source) | 0.15.0 | Apache-2.0 |
| [instagram_business](https://github.com/fivetran/dbt_instagram_business) | 0.2.1 | Apache-2.0, the later grant (above) |
| [instagram_business_source](https://github.com/fivetran/dbt_instagram_business_source) | 0.2.1 | Apache-2.0, the later grant (above) |
| [intercom_source](https://github.com/fivetran/dbt_intercom_source) | 0.8.0, 0.8.1 | Apache-2.0 |
| [jira_source](https://github.com/fivetran/dbt_jira_source) | 0.7.0 | Apache-2.0 |
| [klaviyo](https://github.com/fivetran/dbt_klaviyo) | 0.7.2 | Apache-2.0 |
| [klaviyo_source](https://github.com/fivetran/dbt_klaviyo_source) | 0.7.1 | Apache-2.0 |
| [lever_source](https://github.com/fivetran/dbt_lever_source) | 0.6.0 | Apache-2.0 |
| [linkedin_pages](https://github.com/fivetran/dbt_linkedin_pages) | 0.3.0 | Apache-2.0, the later grant (above) |
| [linkedin_pages_source](https://github.com/fivetran/dbt_linkedin_pages_source) | 0.3.0 | Apache-2.0, the later grant (above) |
| [marketo_source](https://github.com/fivetran/dbt_marketo_source) | 0.11.0 | Apache-2.0 |
| [pendo_source](https://github.com/fivetran/dbt_pendo_source) | 0.5.0 | Apache-2.0 |
| [qualtrics_source](https://github.com/fivetran/dbt_qualtrics_source) | 0.2.2 | Apache-2.0 |
| [quickbooks_source](https://github.com/fivetran/dbt_quickbooks_source) | 0.10.1 | Apache-2.0 |
| [recharge_source](https://github.com/fivetran/dbt_recharge_source) | 0.3.1 | Apache-2.0 |
| [shopify](https://github.com/fivetran/dbt_shopify) | 0.13.2 | Apache-2.0 |
| [shopify_source](https://github.com/fivetran/dbt_shopify_source) | 0.12.1 | Apache-2.0 |
| [spark_utils](https://github.com/dbt-labs/spark-utils) | 0.3.0, 0.3.5 | Apache-2.0 |
| [twitter_organic](https://github.com/fivetran/dbt_twitter_organic) | 0.3.0 | Apache-2.0 |
| [twitter_organic_source](https://github.com/fivetran/dbt_twitter_organic_source) | 0.3.0 | Apache-2.0 |
| [xero_source](https://github.com/fivetran/dbt_xero_source) | 0.6.0 | Apache-2.0 |

### Modified upstream files

Spider2's authors changed 12 files of six of these packages for DuckDB; three of the changes are whitespace only. We ship these files as Spider2 left them. Each stays under its package's Apache-2.0 license, whose `LICENSE` is in the same store directory. The exception is facebook_pages_source, whose `LICENSE` is at `/opt/dbt-bench/licenses/dbt-packages/facebook_pages_source-0.3.0/LICENSE`. The images of quickbooks001 and quickbooks002 each carry the same three quickbooks_source files.

| File in the image | Package, upstream release | What Spider2 changed |
|---|---|---|
| `/opt/dbt-bench/dbt-packages/facebook_pages_source-c633ec2b7a053/models/stg_facebook_pages__post_history.sql` | facebook_pages_source v0.3.0 | builds `post_url` with plain `concat()` and `split_part(cast(id as varchar), ...)` instead of the `dbt.concat` and `dbt.split_part` macros |
| `/opt/dbt-bench/dbt-packages/fivetran_utils-cc27a986a85a4/macros/json_extract.sql` | fivetran_utils v0.4.10 | whitespace only: two blank lines added at the end |
| `/opt/dbt-bench/dbt-packages/fivetran_utils-cc27a986a85a4/macros/json_parse.sql` | fivetran_utils v0.4.10 | adds `duckdb__json_parse` (DuckDB's `json_extract` with a `'$.'` path) |
| `/opt/dbt-bench/dbt-packages/greenhouse_source-c78e6860c7ba4/macros/get_scheduled_interview_columns.sql` | greenhouse_source v0.6.0 | names the columns `end_time` and `start_time` instead of `end` and `start` |
| `/opt/dbt-bench/dbt-packages/greenhouse_source-c78e6860c7ba4/models/stg_greenhouse__scheduled_interview.sql` | greenhouse_source v0.6.0 | reads `end_time` and `start_time` instead of the warehouse-quoted `end` and `start` |
| `/opt/dbt-bench/dbt-packages/greenhouse_source-c78e6860c7ba4/models/tmp/stg_greenhouse__scorecard_attribute_tmp.sql` | greenhouse_source v0.6.0 | whitespace only: the final newline removed |
| `/opt/dbt-bench/dbt-packages/hubspot_source-c86f136f50451/macros/get_contact_merge_audit_columns.sql` | hubspot_source v0.15.0 | types `contact_id` and `user_id` as string instead of int |
| `/opt/dbt-bench/dbt-packages/hubspot_source-c86f136f50451/models/stg_hubspot__contact_merge_audit.sql` | hubspot_source v0.15.0 | whitespace only: a trailing space removed and `{%- endif %}` moved to its own line (renders the same SQL) |
| `/opt/dbt-bench/dbt-packages/qualtrics_source-cc59325267838/models/stg_qualtrics__directory_contact.sql` | qualtrics_source v0.2.2 | casts `phone` to varchar before `REGEXP_REPLACE` |
| `/opt/dbt-bench/dbt-packages/quickbooks_source-c5e640822a4f1/models/stg_quickbooks__estimate.sql` (quickbooks001) and `/opt/dbt-bench/dbt-packages/quickbooks_source-cf8e2003c9f43/models/stg_quickbooks__estimate.sql` (quickbooks002) | quickbooks_source v0.10.1 | `date_trunc('day', cast(x as date))` instead of `cast(dbt.date_trunc('day', x) as date)`, for `due_date` and `transaction_date` |
| `/opt/dbt-bench/dbt-packages/quickbooks_source-c5e640822a4f1/models/stg_quickbooks__refund_receipt.sql` (quickbooks001) and `/opt/dbt-bench/dbt-packages/quickbooks_source-cf8e2003c9f43/models/stg_quickbooks__refund_receipt.sql` (quickbooks002) | quickbooks_source v0.10.1 | the same `date_trunc` change for `transaction_date`, and one line's indentation |
| `/opt/dbt-bench/dbt-packages/quickbooks_source-c5e640822a4f1/models/stg_quickbooks__sales_receipt.sql` (quickbooks001) and `/opt/dbt-bench/dbt-packages/quickbooks_source-cf8e2003c9f43/models/stg_quickbooks__sales_receipt.sql` (quickbooks002) | quickbooks_source v0.10.1 | the same `date_trunc` change for `transaction_date` |

## Not in this release

| Task | Why |
|---|---|
| asset001 | The upstream repository has no license, and the data includes Reddit comments. |
| maturity001 | The upstream repository (dbt Labs' mock data) has no license. The task can come back if dbt Labs grants one. |
| flicks001 | Marked broken. The data was scraped from JustWatch and includes IMDb and TMDB scores and synopses, so its terms are unclear. |
| tpch001 | Marked broken at phase-3 triage: its expected outputs were wrong. Its data is the same kind of TPC-H-style data as tpch002's, in its own database. |
| tpch002 | Marked broken. The TPC-H-style data was not shown to come from TPC's dbgen. No result from this benchmark is a TPC-H result. |

Tasks marked broken during triage are not in the release either; their datasets were not checked.

This release starts from 133 of the 236 tasks in the three upstream benchmarks: 55 of Spider2-DBT's 68, 14 of ADE-bench's 65 (16 task keys here, with the variants f1003-hard and f1010-medium): every one of its 13 tasks that ask for a new model, by instruction text and start state, and one that asks for a repair; 23 of its 65 carry the tag `model-creation` or `analysis`, and the other 9 of those were not reviewed for this release. And the 64 DEB tasks whose task.toml category is `analytics`. The other 103 (13 from Spider2-DBT, 51 from ADE-bench, 39 from DEB) were not reviewed for this release; leaving them out says nothing about their quality. So the release is mostly about writing new dbt models: of the 95 upstream tasks it draws on, 91 ask for a model to be built and 4 for one to be repaired. Seven DEB tasks are described as fixing a broken or wrong model, but five of them supply the full specification to rebuild against, and none of the 95 asks for an in-place repair whose fault the agent must diagnose unaided. It has none of the upstream tasks on refactoring existing models, incremental models and snapshots, or project upkeep such as package upgrades and unit tests.

## Our changes

Every task we changed has a `CHANGES.md`, at `release/changes/<key>/CHANGES.md`, listing our changes:
- expected-output cells, each with its reason and evidence;
- sentences added to the instruction;
- a replaced reference solution;
- the added verifier layer.

Two examples where the data or expected outputs changed:
- quickbooks001: the expected outputs keep the cents that the source payments carry.
- shopify_holistic_reporting001: the expected outputs were regenerated after a project variable was fixed.

These 14 tasks changed their data or expected outputs. The ids are the changes in each task's `CHANGES.md`, where
D1 marks a change to the expected outputs and D2 a change to the start data.
- ade__ade-bench-f1002 [f1]:
  - C1 (D1): the expected-output seed `solution__most_podiums.csv`, in `tests/seeds/` and `seeds/`;
  - C4 (D2): the start DuckDB.
- spider2__activity001 [activity], C1 (D2): the start DuckDB no longer holds two upstream test fixtures that equal the
  expected outputs.
- spider2__f1001 [f1]:
  - C1 (D2): the start DuckDB no longer holds a view equal to a deliverable;
  - C5 (D1): `tests/gold.duckdb`.
- spider2__quickbooks001 [quickbooks], C5 (D1): `tests/gold.duckdb`.
- spider2__shopify_holistic_reporting001 [shopify_holistic_reporting], C6 (D1): `tests/gold.duckdb`.
- spider2__social_media001 [social_media], C3 (D1): `tests/gold.duckdb`.
- DEB [retail], expected outputs changed through the reference solution (D1 with T2):
  - deb__dbt-abc-classification C7;
  - deb__dbt-basket-composition-analysis C4, C5;
  - deb__dbt-customer-cohort-retention C5, C8;
  - deb__dbt-fix-paid-search-attribution C7;
  - deb__dbt-hr-analytics C8;
  - deb__dbt-order-interval-metrics C9;
  - deb__dbt-product-sales-velocity C8;
  - deb__dbt-test-orders-filter C5.

Pinned, not edited: in ade__ade-bench-f1009, f1010, f1010-medium and f1011 [f1], C1 (E4) pins the start DuckDB to the
bytes of one validated build, because upstream's build-time dbt run broke a tie differently on every build. Nothing in
the data was edited.

Not listed:
- The V3 entries on native test files (ana-eng003 C1, ana-eng005 C1, intercom001-003 C2, f1001 C7) change how outputs
  are compared, not the outputs.
- Every task's added layer ships its own expected rows (`tests/next-v2/expected/`, the V2 entries), computed from the
  unchanged data.

## License texts

- `LICENSES/` holds the full texts, from SPDX's license-list-data v3.29.0: Apache-2.0, MIT (with "Copyright (c) 2024
  bird_sql"), BSD-2-Clause (with MyWind's notice, "Copyright (c) 2014, Dale Scott" and "All rights reserved."),
  CC-BY-4.0, CC-BY-SA-4.0 and CC-BY-NC-SA-4.0.
- The GPL-3.0 text is `components/gpl-3.0/GPL-3.0.txt`. It is also at the root of activity001's archive and beside
  that archive on the Release, as `spider2__activity001--GPL-3.0.txt`. The component's notice is
  `spider2__activity001--NOTICE.txt` beside it in the archive, and is repeated in `components/gpl-3.0/README.md`.
- DEB's `NOTICE` is `release/third-party-notices/deb-notice.txt`.
- `release/sources-v2.json` gives each of these files' source URL, the SPDX release and sha256.

## How this was checked

The check was done on 2026-11-24 and 11-25. For each Spider2 and ADE-bench database, the Harbor copy (harborframework/harbor-datasets at bae16d3bc8b1) was compared table by table, column by column, with the candidate upstream files. The evidence for each dataset is kept with the release records. The benchmarks' own licenses were read from GitHub on 2026-11-26.

The database of every Spider2 task in this release was hashed in the task's base (the Harbor copy at 82d1fb0c144d, or the earlier release we built on): 26 are the bytes checked above, and the four 002 copies named in the Fivetran table hold the same data. ade-bench-f1002 downloads f1.duckdb when its image is built. Inside Airbnb's data policy was read on 2026-12-01.

Also on 2026-12-01, DEB's `NOTICE` and `LICENSE` were read at the commit we took. The `NOTICE` is byte-identical to master's on that day.
