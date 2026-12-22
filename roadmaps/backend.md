# Backend engineer · 6 months

[All roadmaps](../README.md) · You will be able to: design, build, test, deploy and operate an HTTP API backed by a database, and explain your choices in a system-design interview.

**Before you start:** you can write small programs in one language. If not, do month 0 first: the [Python tutorial](https://docs.python.org/3/tutorial/) or [A Tour of Go](https://go.dev/tour/).

Pick **one** language for the whole roadmap. Python with FastAPI, Go, Java with Spring and Node with TypeScript are all good choices. Switching halfway costs more than any language difference.

---

## Month 1 · Foundations: the shell, Git, HTTP

**Learn**
- **The command line:** navigation, pipes, permissions, processes, ssh. See [The Missing Semester](https://missing.csail.mit.edu/).
- **Git, properly:** branches, rebase versus merge, resolving conflicts, writing good commit messages. See [Pro Git](https://git-scm.com/book/en/v2), chapters 1 to 3.
- **HTTP:** methods, status codes, headers, cookies, caching, CORS. See [MDN: HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP).
- **JSON and REST conventions:** resources, idempotency, pagination, error formats.

**Build:** a URL shortener with an in-memory store, with a create endpoint, a redirect endpoint and a stats endpoint. Return correct status codes (201, 301 or 302, 404, 422).

**You are ready when** you can explain what happens between typing a URL and seeing a page. Cover DNS, TCP and TLS, the request, and the response.

## Month 2 · Databases

**Learn**
- **SQL:** joins, GROUP BY, window functions, indexes and why they help. Use [SQLBolt](https://sqlbolt.com/) for the basics and the [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html).
- **Modelling:** normalisation, and knowing when to denormalise. Primary and foreign keys.
- **Transactions:** ACID, isolation levels, and what a race condition looks like in SQL.
- **Migrations,** and an ORM *and* raw SQL. You should be able to read the SQL your ORM generates.
- **Reading a query plan:** `EXPLAIN ANALYZE`. See the [PostgreSQL docs on EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html).

**Build:** move the URL shortener to PostgreSQL. Add users, per-user links and click analytics by day. Add an index and show the query-plan difference.

**You are ready when** you can design the tables for a small e-commerce store and defend every index.

## Month 3 · A real API

**Learn**
- **Authentication:** password hashing (argon2 or bcrypt), sessions versus JWTs, OAuth 2.0 at a high level.
- **Validation** and consistent error responses, plus **rate limiting**.
- **Testing:** unit tests, integration tests against a real database in a container, and fixtures.
- **Security:** the [OWASP Top 10](https://top10.owasp.org/). Injection, broken access control and SSRF are the ones to know cold.
- **API documentation:** OpenAPI. Framework docs: [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/), or your framework's equivalent.

**Build:** a task-management API with teams, roles (owner, member, viewer), invitations, and an audit log. Reach at least 80% test coverage on the business logic.

**You are ready when** you can show that a viewer cannot edit a task, with a test that proves it.

## Month 4 · Shipping it

**Learn**
- **Containers:** Dockerfiles, multi-stage builds, docker compose. See [Docker: Get started](https://docs.docker.com/get-started/).
- **CI:** run tests and lint on every push. See [GitHub Actions docs](https://docs.github.com/en/actions).
- **Configuration and secrets:** follow [the Twelve-Factor App](https://12factor.net/).
- **Deploying:** to one cloud VM or a platform-as-a-service, with HTTPS.
- **Observability:** structured logs, metrics, traces. See [OpenTelemetry](https://opentelemetry.io/docs/).

**Build:** deploy the task API with a CI pipeline that tests, builds an image and deploys on merge. Add a `/health` endpoint and a dashboard showing request rate, errors and p95 latency.

**You are ready when** a stranger can clone the repo, run one command, and have it working locally.

## Month 5 · Scale and reliability

**Learn**
- **Caching** with [Redis](https://redis.io/docs/latest/): cache-aside, TTLs, invalidation.
- **Background jobs and queues:** retries, idempotency keys, dead-letter queues.
- **Concurrency** in your language: threads, async, or goroutines.
- **Load testing,** finding the bottleneck, and fixing it.
- **Designing** for failure: timeouts, retries with backoff, circuit breakers.

**Build:** add email notifications through a queue with retries, and a cached "team dashboard" endpoint. Load-test before and after, and write up the numbers.

**You are ready when** you can explain why retrying a payment request without an idempotency key is dangerous.

## Month 6 · System design and interviews

**Learn**
- **Building blocks:** load balancers, replication, sharding, CAP in practice, consistent hashing, CDNs, message queues. See the [System Design Primer](https://github.com/donnemartin/system-design-primer).
- **Classic designs:** a URL shortener at scale, a news feed, chat, a rate limiter, a notification system.
- **Trade-offs:** when microservices help and when they hurt. See [Martin Fowler on microservices](https://martinfowler.com/articles/microservices.html).

**Build:** write a design document for one of your projects at 100× its load. Cover the bottlenecks, the data model changes and the cost.

**You are ready when** you can run a 45-minute design discussion yourself: requirements, estimates, API, data model, high-level design, deep dive, and trade-offs.

---

## Your portfolio after 6 months

1. A deployed API with auth, roles, tests, CI/CD and monitoring, with a README a recruiter can understand.
2. A load-test write-up with real numbers.
3. A design document.

That is stronger evidence than ten tutorial clones.
