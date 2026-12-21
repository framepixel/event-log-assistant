# event-log-assistant

Ask questions about a business process in plain language. An LLM turns the question into SQL, the app runs it on a process event log, and the answer is shown together with the SQL behind it.

**Status:** planning. The pipeline and app below are the design, not existing code. Update this file as parts are built.

## Version 1

```
OCEL 2.0 JSON -> Python loader -> Snowflake (raw) -> dbt (staging, marts) -> DuckDB file
                                                                                |
                     question -> LLM -> SQL -> read-only run on DuckDB -> answer + SQL
```

1. **Load:** Python reads the event log and loads it into raw Snowflake tables.
2. **Model:** dbt turns the raw tables into clean staging models and marts, with tests and documentation.
3. **Export:** the tables the app needs are copied to a DuckDB file.
4. **Ask:** a FastAPI service turns questions into SQL and runs it.
5. **Evaluate:** a fixed question set measures how often the answers are right.
6. **Deploy:** Docker image on Azure.

After version 1: MLflow for evaluation runs, a Power BI dashboard on the marts, a BPMN model of the process.

## Decisions

- **Snowflake with dbt 2.x.** This replaces the Postgres in `project_plan.md`, because dbt 2.0.20 does not support Postgres by default.
- **The live app reads DuckDB, not Snowflake.** The demo stays cheap, keeps working without a warehouse, and needs no Snowflake credentials in the cloud.
- **SQL, not OCPQ.** SQL is more widely used, and dbt marts can hide the many joins that object-centric logs need.
- **LLMs are called through an OpenAI-compatible API.** Base URL, model and key come from environment variables, so Ollama (local development) and Hugging Face Inference Providers (deployed app) share the same code.

## Data

Both logs use OCEL 2.0, where one event can relate to many objects of different types. The files are not committed.

| File | Size | Events | Objects | Source |
| --- | --- | --- | --- | --- |
| `order-management.json` | 12 MB | 21,008 | 10,840 | [Zenodo](https://doi.org/10.5281/zenodo.18373906) |
| `bpic2017-ocel2.json` | 2.3 GB | 1,202,267 | 106,162 | [ocpq-eval](https://github.com/aarkue/ocpq-eval/blob/main/bpic2017-ocel2.zip) |

- Build everything on the order log first. BPI Challenge 2017 is the scaling step.
- Never read `bpic2017-ocel2.json` whole, in Python or in an editor. Stream it and split it into smaller files before loading.
- Top-level keys are `eventTypes`, `objectTypes`, `events` and `objects`. Relationships are nested inside events and objects. In the order log there are 147,463 event-to-object and 28,391 object-to-object links.
- BPI 2017 writes missing values as the text `"Unknown"` and stores many numbers as strings. Clean both in staging.
- Joining events to several object types at once multiplies rows. Check the grain (what one row represents) before counting or summing.

## dbt conventions

- Staging: `stg_<source>__<entity>`, one model per raw table, only renaming, casting and cleaning. Materialized as views.
- Marts: `dim_<entity>` and `fct_<process>`, materialized as tables. State the grain in the model description.
- Read raw tables through `source()` and models through `ref()`. Never hard-code a database or schema name.
- Every model has a unique and not-null test on its key. Every mart column has a description, because the LLM prompt uses them.
- Use a dedicated Snowflake role for dbt, not `ACCOUNTADMIN`, and an X-Small warehouse with auto-suspend.

## Question-to-SQL rules

- Models run on Snowflake, but generated SQL runs on DuckDB. Prompt for DuckDB syntax.
- Generated SQL is untrusted: allow a single `SELECT`, on a read-only connection, with a timeout and a row limit.
- Always show the SQL with the answer. If a query fails or the question cannot be answered from the data, say so instead of guessing.

## Evaluation rules

- Main question: does the LLM answer more accurately on the dbt marts than on the raw tables?
- Write new questions. Do not reuse questions from the NLxOCPQ thesis benchmark, which covers the same logs.
- Compare query results, not SQL text. A query that runs is not necessarily right, and a failed query scores 0.
- Report a trivial baseline next to every score.
- Keep separate development and test questions, and never tune prompts on the test set.
- Save the model name, prompt version and date with each result.

## Setup

Windows with PowerShell. dbt is installed in `.venv` (Python 3.14):

```powershell
.\.venv\Scripts\Activate.ps1
dbt debug   # run inside a dbt project folder
```

Snowflake credentials live in `~/.dbt/profiles.yml`, outside the repo. App settings go in `.env`, which Git ignores.

## Never commit

Event log files, `.env`, `profiles.yml`, dbt `target/` and `logs/` folders, or personal documents. Add files by name instead of using `git add .`.
