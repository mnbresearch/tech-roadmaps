# Data engineer · 6 months

[All roadmaps](../README.md) · You will be able to: build reliable pipelines that move, clean and model data, from batch to streaming, and keep them correct as they grow.

---

## Month 1 · SQL, deeply

**Learn**
- **Basics:** joins, aggregations, subqueries, CTEs. See [SQLBolt](https://sqlbolt.com/).
- **Window functions,** for running totals, ranking and sessionisation. See the [PostgreSQL tutorial on window functions](https://www.postgresql.org/docs/current/tutorial-window.html).
- **Fast analytics on your laptop:** [DuckDB](https://duckdb.org/docs/).

**Build:** answer twenty business questions on a public dataset, such as city taxi trips, with SQL only, including a cohort retention table.

**You are ready when** you can write a query for "the second purchase of each customer" in under five minutes.

## Month 2 · Python for data

**Learn**
- **pandas:** see the [pandas user guide](https://pandas.pydata.org/docs/user_guide/index.html). Know when it runs out of memory.
- **File formats:** CSV, JSON and [Parquet](https://parquet.apache.org/docs/). Columnar storage and why it is faster for analytics.
- **Robust scripts:** logging, retries, config, tests for transformations.

**Build:** a script that pulls from a public API every day, validates the records, and writes partitioned Parquet files.

**You are ready when** a bad record stops the run with a clear error instead of silently corrupting the output.

## Month 3 · Warehouses and modelling

**Learn**
- **Dimensional modelling:** facts, dimensions, slowly changing dimensions.
- **ELT with [dbt](https://docs.getdbt.com/docs/introduction):** models, tests, docs, lineage.
- **A cloud warehouse's free tier,** or DuckDB locally.

**Build:** a dbt project on top of your month 2 data: staging, intermediate and mart layers, with tests on keys and accepted values.

**You are ready when** every model has a test and a one-line description.

## Month 4 · Orchestration

**Learn**
- **DAGs,** scheduling, backfills, idempotent tasks. See the [Apache Airflow fundamentals tutorial](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html).
- **Data quality checks** as part of the pipeline, plus alerting.
- **Containers** for pipelines: see [Docker: Get started](https://docs.docker.com/get-started/).

**Build:** orchestrate the whole pipeline (ingest, validate, transform, test) with a backfill for the last 90 days.

**You are ready when** re-running any day gives exactly the same result.

## Month 5 · Big data and streaming

**Learn**
- **Distributed processing:** partitions, shuffles, skew. See the [Apache Spark quick start](https://spark.apache.org/docs/latest/quick-start.html).
- **Streaming:** topics, partitions, consumer groups, delivery guarantees. See the [Apache Kafka quickstart](https://kafka.apache.org/quickstart).
- **Table formats:** [Apache Iceberg](https://iceberg.apache.org/docs/latest/), and why they matter for lakes.

**Build:** a streaming pipeline that produces events to Kafka and aggregates them in one-minute windows into a table.

**You are ready when** you can explain what happens to your output if a consumer crashes and restarts.

## Month 6 · Production and interviews

**Learn**
- **Cost, governance, data contracts,** and access control for personal data.
- **Data system design:** a clickstream analytics platform, CDC from a production database, a feature store.
- **A structured free course** to fill gaps: [DataTalksClub data engineering zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp).

**Build:** a write-up of your full pipeline: architecture diagram, failure modes, cost estimate, what you would change at 100× the data.

---

## Your portfolio after 6 months

1. An end-to-end batch pipeline: ingestion, dbt models with tests, orchestration and backfills.
2. A streaming demo.
3. A design write-up with honest trade-offs.
