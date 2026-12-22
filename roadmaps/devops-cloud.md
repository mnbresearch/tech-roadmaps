# DevOps / cloud engineer · 6 months

[All roadmaps](../README.md) · You will be able to: automate how software is built, deployed and run, and keep it observable and recoverable.

---

## Month 1 · Linux and networking

**Learn**
- **Linux:** the filesystem, users and permissions, processes, systemd, package managers. See [The Linux Command Line](https://www.linuxcommand.org/tlcl.php) (free book) and [The Missing Semester](https://missing.csail.mit.edu/).
- **Networking:** IP, subnets, DNS, TCP versus UDP, TLS, HTTP, load balancers, firewalls.
- **Shell scripting** and [Git](https://git-scm.com/book/en/v2).

**Build:** set up a Linux VM from scratch. Add a non-root user, ssh keys only, a firewall, nginx serving a site over HTTPS, and log rotation.

**You are ready when** you can debug "the site is down" with `curl`, `dig`, `ss` and the logs.

## Month 2 · Containers

**Learn**
- **Images,** layers, multi-stage builds, compose, registries. See [Docker: Get started](https://docs.docker.com/get-started/).
- **Container security basics:** non-root users, minimal base images, scanning.

**Build:** containerise a three-tier app (web, API, database) with compose, health checks and persistent volumes.

**You are ready when** your image is small, runs as non-root, and rebuilds quickly after a code change.

## Month 3 · CI/CD

**Learn**
- **Pipelines:** test, build, scan, deploy. See [GitHub Actions docs](https://docs.github.com/en/actions).
- **Branching and release strategies;** blue/green and canary deployments.
- **Secrets management** in CI.

**Build:** a pipeline that tests every pull request, builds and pushes an image on merge, and deploys automatically, with a one-click rollback.

**You are ready when** a bad deploy can be undone in under five minutes.

## Month 4 · Cloud and infrastructure as code

**Learn**
- **One cloud's core services:** compute, networking (VPC, subnets, security groups), storage, IAM, managed databases. Use a free tier, such as [AWS Free Tier](https://aws.amazon.com/free/).
- **Infrastructure as code** with [Terraform](https://developer.hashicorp.com/terraform/tutorials): state, modules, plans.
- **Cost:** budgets and alerts. Set them up first.

**Build:** provision your whole environment with Terraform: network, VM or container service, database, DNS. Destroy it and recreate it from code.

**You are ready when** `terraform destroy` followed by `terraform apply` brings everything back.

## Month 5 · Kubernetes

**Learn**
- **Pods, deployments, services, ingress, config maps, secrets, probes, resource limits.** See [Kubernetes basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/).
- **Helm** or Kustomize, and GitOps ideas.

**Build:** run your app on a local cluster (kind or minikube) with rolling updates, autoscaling and zero-downtime deploys.

**You are ready when** you can explain what Kubernetes does when a pod's liveness probe fails.

## Month 6 · Observability and reliability

**Learn**
- **Metrics, logs, traces:** see [Prometheus](https://prometheus.io/docs/introduction/overview/) and [Grafana](https://grafana.com/docs/grafana/latest/getting-started/).
- **SLOs, error budgets, alerting** that does not wake people for nothing, incident response and blameless postmortems. See [Google's SRE book](https://sre.google/sre-book/table-of-contents/), free online.

**Build:** dashboards and alerts for your app based on SLOs. Then break it on purpose and write the postmortem.

---

## Your portfolio after 6 months

1. Infrastructure as code for a real app that can be rebuilt from scratch.
2. A CI/CD pipeline with rollbacks.
3. A Kubernetes deployment with monitoring, and a written postmortem.
