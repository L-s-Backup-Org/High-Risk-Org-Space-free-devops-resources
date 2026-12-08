# Free DevOps Resources


A curated, source-verified list of developer tools and services that offer a **permanent free tier**.


> **Scope:** Only tools with a free tier that does not expire are included. Capped (limited) resources are fine. Every entry links to the vendor's pricing page so you can double-check current limits — pricing and limits change, so treat the numbers as a point-in-time snapshot (verified 2026-12-08).


## How to use this repo


- **`free-devops-tools.json`** is the machine-readable source of truth. Each entry has `name`, `url`, `free_tier`, `permanent`, `use_case`, `pros`, `cons`, and `source` (vendor URLs).

- The **README** below is a human-readable summary generated from that JSON.

- To regenerate the README from the JSON: see `generate_readme.py`.


## Summary


| Category | # Tools | Tools |
|---|---:|---|
| Cloud Infrastructure & Hosting | 7 | Cloudflare, Fly.io, Oracle Cloud (Always Free), Google Cloud (Always Free), Render, Vercel, Netlify |
| Containers & Orchestration | 6 | Docker (Docker Engine), Docker Hub, k3s, Kind, Minikube, Kubernetes |
| CI / CD | 5 | GitHub Actions, GitLab, CircleCI, Buildkite, Jenkins |
| Monitoring & Observability | 5 | Sentry, UptimeRobot, Healthchecks.io, Grafana Cloud, Datadog |
| Project Management | 3 | Linear, Trello, OpenProject |
| Databases | 4 | Neon, MongoDB Atlas, Supabase, Cloudflare D1 |
| Secrets & Security | 3 | Infisical, Doppler, Vault |
| Analytics | 1 | PostHog |

**34 tools across 8 categories.**


## Categories


### Cloud Infrastructure & Hosting


#### Cloudflare

🔗 [Cloudflare](https://www.cloudflare.com/plans/free/)

**Free tier:** Free plan: unlimited bandwidth, free SSL, CDN, and DDoS protection. Workers: 100,000 requests/day with 10 ms CPU time per invocation (no charge for duration). Pages: 500 builds/month, 100 custom domains, 1 build at a time. R2 object storage: 10 GB/month and 1 million Class A operations free, with no egress fees.

**Use case:** CDN, reverse proxy, DDoS protection, edge compute (Workers), static site hosting (Pages), and object storage (R2).

**Pros**
- Unlimited bandwidth on the free plan
- Free SSL + DDoS protection
- 100,000 Workers requests/day
- R2 object storage with no egress fees

**Cons**
- Workers limited to 10 ms CPU per invocation
- Pages limited to 500 builds/month
- R2 free storage capped at 10 GB

*Verified against: https://www.cloudflare.com/plans/free/, https://developers.cloudflare.com/workers/platform/pricing/, https://developers.cloudflare.com/pages/platform/limits/*


#### Fly.io

🔗 [Fly.io](https://docs.fly.io/about/free-plan)

**Free tier:** Free plan (does not expire): $1 credit at account creation (no card required, expires after 7 days); with a card, $5 of usage every month. Limits: up to 3 machines (no performance machines), volumes up to 5 GB each, 3 Sprites, one Managed Postgres cluster on the $4 Developer plan, 1 member. When the $5 runs out, the org moves to Pay As You Go and the whole month is billed at standard rates.

**Use case:** Deploying and scaling containerized apps and managed Postgres clusters.

**Pros**
- Simple VM/container deployment model
- Managed Postgres option
- No charge at the $5 monthly floor (with card)

**Cons**
- Only $5 of usage per month included
- Up to 3 machines, volumes capped at 5 GB each
- Billed at standard rates once the $5 monthly allowance is exhausted

*Verified against: https://docs.fly.io/about/free-plan*


#### Oracle Cloud (Always Free)

🔗 [Oracle Cloud (Always Free)](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm)

**Free tier:** Permanent always-free resources in the home region for the life of the account: 2 AMD micro VMs (1/8 OCPU, 1 GB RAM, up to 50 Mbps), Ampere A1 Arm up to 2 OCPUs / 12 GB (1,500 OCPU-hours + 9,000 GB-hours/month), 200 GB block storage total + 5 volume backups, 2 Autonomous AI Databases (1 OCPU, 20 GB each), one 50 GB MySQL HeatWave server, 10 TB outbound data/month, object storage 20 GB combined (free-only accounts) + 50,000 API requests/month.

**Use case:** Always-free compute (VMs), storage, databases, and generous outbound bandwidth for running long-lived services.

**Pros**
- Genuinely permanent always-free tier
- Generous ARM compute (up to 2 OCPU / 12 GB)
- 10 TB outbound data/month (no egress fees)
- Free autonomous databases and HeatWave

**Cons**
- Free VMs are small (micro / ARM)
- Limited to home region
- Free-only accounts have reduced object-storage and API limits

*Verified against: https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm*


#### Google Cloud (Always Free)

🔗 [Google Cloud (Always Free)](https://docs.cloud.google.com/free/docs/always-free-usage-limits)

**Free tier:** Permanent always-free tier (no end date), per billing account per month: Compute Engine 1 e2-micro VM + 30 GB standard disk + 1 GB out (us-west1/us-central1/us-east1, card needed, IPv4 $0.005/hr ~ $3.65/mo); Cloud Run 2M requests / 180,000 vCPU-sec / 360,000 GiB-sec; BigQuery 1 TiB queries + 10 GiB storage (sandbox, no card); Cloud Storage 5 GB-months + 5,000 Class A + 50,000 Class B ops; Firestore 1 GiB / 50k reads / 20k writes / 20k deletes per day (Firebase Spark); Pub/Sub 10 GiB; App Engine standard 28 F1 + 9 B1 instance-hours/day; GKE 1 free Autopilot/zonal Standard cluster per month; Cloud Monitoring 50 GiB logs + 1M time series. Cloud SQL: 30-day trial only.

**Use case:** Always-free compute, serverless (Cloud Run/App Engine), storage, data (BigQuery/Firestore), and one free Kubernetes cluster per month.

**Pros**
- Permanent always-free tier across many services
- One free GKE cluster per month
- No card needed for BigQuery sandbox and some services
- Broad service coverage (compute, storage, data, serverless)

**Cons**
- Most always-free items require an active billing account (card)
- Public IPv4 on e2-micro costs ~$3.65/month
- Cloud SQL is trial-only, not always-free

*Verified against: https://docs.cloud.google.com/free/docs/always-free-usage-limits, https://cloud.google.com/free*


#### Render

🔗 [Render](https://render.com/docs/free)

**Free tier:** Free web services: 750 instance-hours per workspace per month, 512 MB RAM, spin down after 15 minutes without inbound traffic. Postgres free: 256 MB RAM / 1 GB storage but expires after 30 days. Key Value (Redis): 25 MB in-memory only (50 connections). Unlimited static sites. No persistent disk, no SSH, no scaling past 1 instance; SMTP ports 25/465/587 blocked. Bandwidth overage suspends free services without a payment method.

**Use case:** Deploying web services, static sites, and (briefly) a free Postgres database.

**Pros**
- Simple PaaS with automatic scaling and zero-config
- Unlimited static sites
- Free web service instance hours monthly

**Cons**
- Free web services spin down after 15 min idle (~1 min to wake)
- Free Postgres expires after 30 days
- No persistent disk, no SSH, single instance only
- Bandwidth overage suspends services without a payment method

*Verified against: https://render.com/docs/free, https://render.com/pricing*


#### Vercel

🔗 [Vercel](https://vercel.com/docs/plans/hobby)

**Free tier:** Hobby plan (free, no billing cycles): 100 GB Fast Data Transfer, 10 GB Fast Origin Transfer, 1,000,000 CDN requests, 4 CPU-hrs active, 360 GB-hrs provisioned memory, 1,000,000 function invocations, 5,000 image transformations, 50k web analytics events/mo, 50k workflow events/mo, 1 GB workflow data written. 200 projects, 100 deployments/day, 300 s max function duration, 2 build vCPUs / 8 GB build memory / 64 GB build disk, 50 domains/project. Over-limit features pause (most 30 days, web analytics 7 days).

**Use case:** Frontend frameworks (Next.js, etc.), serverless functions, static site hosting, and image processing.

**Pros**
- Excellent for frontend / Next.js workloads
- 1M function invocations and 100 GB data transfer free
- Fast global CDN, zero-config deployments

**Cons**
- Hobby plan pauses over-limit features (30 days for most)
- 300 s max function duration
- Limited to 200 projects and 100 deployments/day

*Verified against: https://vercel.com/docs/plans/hobby, https://vercel.com/docs/limits*


#### Netlify

🔗 [Netlify](https://www.netlify.com/pricing/)

**Free tier:** Free plan ($0 forever): 300 credits per month with hard limits (no overage, no rollover on Free). 500 projects, 1 concurrent build, unlimited deploy previews, Agent Runners, Netlify Database (3 databases, 20 branches/DB, 48 compute units/billing period, 5 GB written, 5 GB DB bandwidth, 5 GB storage per DB), Blob storage, global CDN, form submissions free/unlimited, 1 free member + 1 Team Owner, unlimited free Git Contributors on public repos, 1 preview server, 1-day analytics/RUM retention, functions log retention 24 h. Compute billed at 10 credits per GB-hour with 1024 MB memory.

**Use case:** Static site hosting, serverless functions, and (limited) database and blob storage.

**Pros**
- Unlimited deploy previews and form submissions
- Global CDN, no egress fees
- Credit-based free plan with no overage billing

**Cons**
- 300 credits/month hard limit (no rollover)
- 1 concurrent build at a time
- Netlify Database storage limited to 5 GB per DB

*Verified against: https://docs.netlify.com/pricing/, https://www.netlify.com/pricing/*


### Containers & Orchestration


#### Docker (Docker Engine)

🔗 [Docker (Docker Engine)](https://www.docker.com/products/docker-engine/)

**Free tier:** Free, open-source container runtime (Docker Engine, Apache 2.0) with no vendor usage, node, or image limits — self-hosted on your own infrastructure. Docker Desktop is free for individual developers and small organizations (under 10 employees or $1M revenue).

**Use case:** Building, testing, and running containerized apps locally or on your own servers.

**Pros**
- Free, open source (Apache 2.0)
- No usage or node limits
- Industry-standard container runtime
- Local development with docker compose

**Cons**
- You must provide and pay for the infrastructure
- Docker Desktop free tier limited to small orgs
- No managed hosting included

*Verified against: https://www.docker.com/products/docker-engine/, https://www.docker.com/pricing/*


#### Docker Hub

🔗 [Docker Hub](https://docs.docker.com/docker-hub/usage/)

**Free tier:** Docker Personal (free): unlimited public repositories, 1 private repository, 200 image pulls per 6 hours (authenticated), 100 pulls per 6 hours per IP address (unauthenticated). No pull consumption charges.

**Use case:** Storing and sharing container images.

**Pros**
- Unlimited public repositories
- No pull consumption charges
- Free personal account
- World's largest public registry

**Cons**
- 200 pulls per 6 hours for personal users
- Only 1 private repository
- Fair-use throttling possible

*Verified against: https://docs.docker.com/docker-hub/usage/, https://www.docker.com/products/docker-hub/*


#### k3s

🔗 [k3s](https://k3s.io/)

**Free tier:** Free, open-source lightweight Kubernetes distribution (Apache 2.0) with no vendor limits. Single-node cluster that runs in as little as ~50 MB of RAM, designed for resource-constrained environments.

**Use case:** Running a lightweight Kubernetes cluster on a single server or laptop.

**Pros**
- Free, open source
- Lightweight (runs in ~50 MB RAM)
- Single-node cluster
- Ideal for small / edge deployments

**Cons**
- Not full Kubernetes (some features removed)
- Self-hosted, no managed offering
- No HA by default

*Verified against: https://k3s.io/*


#### Kind

🔗 [Kind](https://kind.sigs.k8s.io/)

**Free tier:** Free, open-source tool (Apache 2.0) for creating local Kubernetes clusters inside Docker containers. No usage limits. Requires Docker to run.

**Use case:** Testing Kubernetes apps and operators locally.

**Pros**
- Free, open source
- Creates local k8s clusters in Docker
- Great for CI / testing
- Lightweight and fast

**Cons**
- Local only (not production)
- Requires Docker
- Not suited for production workloads

*Verified against: https://kind.sigs.k8s.io/*


#### Minikube

🔗 [Minikube](https://minikube.sigs.k8s.io/)

**Free tier:** Free, open-source tool (Apache 2.0) for spinning up a local Kubernetes cluster. No usage limits. Supports multiple drivers (Docker, VM, etc.).

**Use case:** Learning and development with a local Kubernetes cluster.

**Pros**
- Multiple drivers (Docker, VM, etc.)
- Good for learning / development

**Cons**
- Local only (not production)
- Performance limited by the host
- Not for production workloads

*Verified against: https://minikube.sigs.k8s.io/*


#### Kubernetes

🔗 [Kubernetes](https://kubernetes.io/)

**Free tier:** Free, open-source container orchestration (Apache 2.0) with no vendor usage or cluster limits — self-hosted on your own infrastructure. (Managed variants such as GKE, AKS, and EKS have separate free tiers.)

**Use case:** Container orchestration and cluster management on your own infrastructure.

**Pros**
- Free, open source (Apache 2.0)
- No vendor usage or cluster limits
- Industry-standard orchestration

**Cons**
- Self-hosted; you operate the cluster
- Complex to set up and maintain
- No managed hosting unless you use a cloud provider's offering

*Verified against: https://kubernetes.io/*


### CI / CD


#### GitHub Actions

🔗 [GitHub Actions](https://docs.github.com/en/actions/pricing)

**Free tier:** Public repositories: unlimited workflows and runners (with fair-use limits). Private repos on the Free plan: $12 included compute per month, 500 MB artifact storage, 10 GB cache. Hosted-runner pricing decreased effective Jan 1, 2026; self-hosted-runner charges effective Mar 1, 2026.

**Use case:** Continuous integration, continuous deployment, and automated workflows for GitHub repositories.

**Pros**
- Free for public repositories
- Deep GitHub integration (issues, PRs, secrets)
- Huge ecosystem of community actions

**Cons**
- Private repos limited to $12 included compute/month
- 500 MB artifact and 10 GB cache limits on Free
- Self-hosted runners now incur charges (Mar 1, 2026)

*Verified against: https://docs.github.com/en/actions/pricing, https://docs.github.com/en/actions/using-workflows/using-a-workflow-with-a-private-repository*


#### GitLab

🔗 [GitLab](https://docs.gitlab.com/ee/subscription/pricing.html)

**Free tier:** Free tier: 5 users per top-level group, 400 compute minutes/month, 10 GiB repository size, 500 jobs per pipeline, 10 pipeline schedules/project, 1 GB artifacts, 100 MiB attachments, SAST included. Premium from $29/user/month (yearly).

**Use case:** Version control, CI/CD pipelines, issue tracking, and code review in one platform.

**Pros**
- All-in-one: Git, CI/CD, issues, and code review
- SAST included on Free
- 400 compute minutes/month included

**Cons**
- 5 users per top-level group on Free
- 400 compute minutes/month is low for busy projects
- 10 GiB repository size cap

*Verified against: https://docs.gitlab.com/ee/subscription/pricing.html, https://gitlab.com/pricing*


#### CircleCI

🔗 [CircleCI](https://circleci.com/pricing/)

**Free tier:** Free: $0, no credit card required. 30,000 credits/month (up to 6,000 small Docker build minutes at 5 credits/min), 5 active users, 30 concurrent jobs (1 macOS), 5 self-hosted runner tasks, flaky test detection for 5 tests, all premium features. Credits expire monthly. Open source (public repos): 400,000 credits/month (Linux/Arm/Docker, ~80,000 build minutes). Performance plan from $15/month.

**Use case:** CI/CD pipelines for open source and small private projects.

**Pros**
- No credit card required
- All premium features included on Free
- 400,000 credits/month for open source (public repos)

**Cons**
- 30,000 credits/month for private repos (~6,000 small Docker build minutes)
- Only 5 active users
- Credits expire monthly (no rollover)

*Verified against: https://circleci.com/pricing/, https://support.circleci.com/hc/en-us/articles/360033398513, https://freetiertracker.com/s/circleci*


#### Buildkite

🔗 [Buildkite](https://buildkite.com/pricing/)

**Free tier:** Free: up to 2,000 minutes/month of hosted build time, up to 10 concurrent jobs, 1 GB storage, 1 workflow, up to 250 agents. Pro: 10 GB storage, 4,000 minutes/month included, unlimited concurrent jobs, volume discounts. Enterprise: custom storage.

**Use case:** Self-managed and hosted CI/CD pipelines with flexible agent management.

**Pros**
- 2,000 minutes/month of hosted build time free
- Flexible self-hosted agents
- Clean, fast pipeline UX

**Cons**
- 2,000 minutes/month is a modest allowance
- Only 1 workflow on Free
- 1 GB storage limit

*Verified against: https://buildkite.com/pricing/, https://buildkite.com/pricing/feature-comparison/*


#### Jenkins

🔗 [Jenkins](https://www.jenkins.io/)

**Free tier:** Free, open-source CI/CD server (MIT license) with no vendor usage or node limits — self-hosted on your own infrastructure. Plugins are free (many are open source).

**Use case:** Self-hosted CI/CD with a highly extensible plugin ecosystem.

**Pros**
- Free, open source (MIT)
- Massive plugin ecosystem
- Runs on any hardware, no vendor lock-in

**Cons**
- Self-hosted; you manage the server and plugins
- Security and maintenance are on you
- Steeper learning curve than managed CI

*Verified against: https://www.jenkins.io/, https://www.jenkins.io/doc/*


### Monitoring & Observability


#### Sentry

🔗 [Sentry](https://sentry.io/pricing/)

**Free tier:** Free: 1 user, 5,000 errors/month. Team plan $26/month (yearly), Business $80/month (yearly).

**Use case:** Error tracking, debugging, and performance monitoring for applications.

**Pros**
- Free tier is genuinely useful for a single developer
- Excellent error grouping and tracebacks
- Broad SDK support (JavaScript, Python, Go, etc.)

**Cons**
- Only 5,000 errors/month on Free
- Limited to 1 user on Free
- Team and Business plans are per-user priced

*Verified against: https://sentry.io/pricing/, https://maple.dev/guides/sentry-pricing/*


#### UptimeRobot

🔗 [UptimeRobot](https://uptimerobot.com/pricing)

**Free tier:** Free: 50 monitors, 5-minute checks, 4 monitor types (website/keyword/ping/port), email + mobile alerts, 5 integrations, 1 status page, NA check location, 3-month retention, REST API 10 req/min. No credit card required, usable commercially. Paid: Solo, Team $65/month (200 monitors, 15s), Scale $149/month (500 monitors, 15s).

**Use case:** Uptime monitoring and status pages for websites and services.

**Pros**
- 50 monitors free
- Free status page
- Commercial use allowed, no credit card

**Cons**
- 5-minute check interval on Free
- Only 1 status page
- 3-month retention on Free

*Verified against: https://uptimerobot.com/pricing, https://uptimerobot.com/knowledge-hub/monitoring/what-is-uptimerobot*


#### Healthchecks.io

🔗 [Healthchecks.io](https://healthchecks.io/pricing/)

**Free tier:** Hobbyist free: 20 cron jobs, 100 log entries/job, $0, no card required. Not a website uptime monitor — it checks that your scheduled jobs have reported in. Supporter $5/month (same limits), Business $20/month (100 jobs, 1000 entries, 50 SMS/WhatsApp, 20 phone-call credits), Business Plus $80/month (1000 jobs). Annual billing −20%. Multiple accounts = abuse.

**Use case:** Cron job and scheduled-task monitoring (watchdog for jobs that must report in on time).

**Pros**
- Free tier is a real product (20 cron jobs)
- No credit card required
- Simple, focused on cron reliability

**Cons**
- Not a website uptime monitor
- Only 20 cron jobs on Free
- 100 log entries per job

*Verified against: https://healthchecks.io/pricing/, https://freetiertracker.com/s/healthchecks-io, https://stacksfree.com/blog/healthchecks-free-tier-guide-2026*


#### Grafana Cloud

🔗 [Grafana Cloud](https://grafana.com/pricing/)

**Free tier:** Free (always free, no charges ever, no credit card required): 10,000 active metric series/month, 50 GB logs ingested/month, 50 GB traces ingested/month, 50 GB profiles ingested/month, 3 active users, 14-day retention for metrics, logs, traces, profiles, and k6 performance tests. Community support. Pro from $19/month + usage.

**Use case:** Metrics, logs, traces, profiling, and dashboards (observability platform).

**Pros**
- Genuinely free forever with useful limits
- All Grafana Cloud services included on Free
- No credit card required

**Cons**
- 14-day retention is the practical limit
- 10,000 active series is low for large systems
- 3 active users on Free

*Verified against: https://grafana.com/pricing/, https://grafana.com/docs/grafana-cloud/platform/pricing-and-usage/usage-limits/, https://devshot.co/blog/grafana-cloud-pricing*


#### Datadog

🔗 [Datadog](https://datadoghq.com/pricing)

**Free tier:** Free: up to 5 Basic hosts, 1-day metric retention, core dashboards, unlimited alerts, unlimited users. Does NOT include APM, logs, RUM, synthetics, Cloud Security, Observability Pipelines, custom metrics overages, or Bits AI. Per-host per-product billing for paid tiers.

**Use case:** Infrastructure monitoring, metrics, and dashboards for a small number of hosts.

**Pros**
- 5 hosts free with core dashboards
- Unlimited alerts and users
- Well-known, feature-rich platform

**Cons**
- Only 5 Basic hosts
- 1-day metric retention on Free
- No APM, logs, RUM, or synthetics on Free

*Verified against: https://datadoghq.com/pricing, https://last9.io/blog/datadog-free-tier, https://activepieces.com/blog/datadog-free-tier*


### Project Management


#### Linear

🔗 [Linear](https://linear.app/pricing)

**Free tier:** Free: unlimited members, 2 teams, 250 issues, 10 MB uploads. Basic $10/user/month (yearly), Business $16/user/month (yearly).

**Use case:** Issue tracking, project management, and product management for small teams.

**Pros**
- Unlimited members on Free
- Fast, modern UI
- 2 teams included

**Cons**
- 250 issues cap on Free
- 10 MB upload limit
- Paid plans are per-user priced

*Verified against: https://linear.app/pricing, https://linear.app*


#### Trello

🔗 [Trello](https://trello.com/en/pricing)

**Free tier:** Free: up to 10 collaborators per Workspace, up to 10 boards, unlimited cards, unlimited Power-Ups per board, unlimited storage (10 MB/file), 250 Workspace command runs/month, custom backgrounds & stickers, unlimited activity log, assignee/due dates, mobile apps, 2FA. Standard $5/user/month (yearly), Premium $10/user/month (yearly).

**Use case:** Kanban-style project management and task tracking for small teams.

**Pros**
- Unlimited cards and Power-Ups
- 10 collaborators free
- Simple, familiar kanban interface

**Cons**
- Only 10 boards on Free
- 10 MB file limit
- 250 Workspace automation runs/month

*Verified against: https://trello.com/en/pricing, https://support.atlassian.com/trello/answers/489598-trello-board-limits*


#### OpenProject

🔗 [OpenProject](https://openproject.org/community-edition)

**Free tier:** Community: free, GPLv3, unlimited users and projects, self-hosted/on-premises only, community support (tickets, forum, user guides). Enterprise from €5.95/user/month (25 minimum users). Requires server admin knowledge; no DEB packages for Ubuntu 24.04 (use Docker Compose); DEB packages up to Ubuntu 22.04; HTTPS on by default but does not handle certificates (use nginx proxy).

**Use case:** Self-hosted project management with Gantt charts, time tracking, and budgeting.

**Pros**
- Free, open source (GPLv3)
- Unlimited users and projects
- Gantt charts, time tracking, budgeting

**Cons**
- Self-hosted only (no free cloud)
- Requires server admin knowledge
- Community support only (no SLA)

*Verified against: https://openproject.org/community-edition, https://openproject.org/pricing*


### Databases


#### Neon

🔗 [Neon](https://neon.com/faqs/free-plan-limits-and-quotas)

**Free tier:** Free: $0; 100 projects; 10 branches/project; 100 CU-hours/project/month; 1 GB storage/project (20 GB total); 5 GB egress/project/month; scale-to-zero after 5 min; autoscale to 2 CU (~8 GB RAM); 6-hr instant restore (1 GB cap); 1 manual snapshot; Better Auth up to 60k MAU/project; 1-day monitoring; community support; no overage billing.

**Use case:** Serverless Postgres with scale-to-zero and branching for development and small production workloads.

**Pros**
- 100 projects free
- Scale-to-zero (no charge when idle)
- Branching for dev/test
- No overage billing

**Cons**
- 100 CU-hours/project/month is modest
- 1 GB storage/project (20 GB total)
- 5 GB egress/project/month

*Verified against: https://neon.com/faqs/free-plan-limits-and-quotas, https://neon.com/pricing, https://neon.com/docs/introduction/plans*


#### MongoDB Atlas

🔗 [MongoDB Atlas](https://www.mongodb.com/pricing)

**Free tier:** Free (M0): 512 MB storage, shared RAM/vCPU, free forever, 32 MB sort memory, up to 100 ops/s, one free cluster per project, MongoDB 8.0, replication factor 3, no backups (private preview). M2 $9/month, M5 $25/month.

**Use case:** Managed NoSQL (MongoDB) database for small projects and development.

**Pros**
- Free forever (M0)
- Managed (no server management)
- Replication factor 3 included

**Cons**
- Only 512 MB storage
- Shared RAM/vCPU
- Up to 100 ops/s
- No backups on Free (private preview)

*Verified against: https://www.mongodb.com/pricing, https://docs.mongodb.com/atlas/reference/free-shared-limitations/*


#### Supabase

🔗 [Supabase](https://supabase.com/pricing)

**Free tier:** Free: unlimited API, 50k MAU, 500 MB DB, 5 GB egress, 1 GB storage, 500k Edge Function invocations, 2M Realtime messages, 200 peak connections, 2 active projects, paused after 1 week inactivity. Pro from $25/month.

**Use case:** BaaS: Postgres database, authentication, storage, realtime, and edge functions.

**Pros**
- Full BaaS: DB + auth + storage + realtime + functions
- Unlimited API on Free
- 50k MAU free

**Cons**
- Only 2 active projects
- 500 MB DB and 1 GB storage
- Pauses after 1 week of inactivity

*Verified against: https://supabase.com/pricing, https://supabase.com*


#### Cloudflare D1

🔗 [Cloudflare D1](https://developers.cloudflare.com/d1/platform/pricing/)

**Free tier:** Free: 5M rows read/day, 100k rows written/day, 5 GB storage (total), 10 databases, 500 MB max DB size, 7-day Time Travel, 50 queries/Worker invocation, 100 columns/table, 2 MB max row size, no egress fees.

**Use case:** Lightweight relational database for serverless / edge applications (pair with Workers).

**Pros**
- No egress fees
- 5 GB storage free
- 7-day Time Travel
- Integrates with Workers

**Cons**
- 100k rows written/day cap
- 500 MB max DB size
- 50 queries per Worker invocation

*Verified against: https://developers.cloudflare.com/d1/platform/pricing/, https://developers.cloudflare.com/d1/platform/limits/*


### Secrets & Security


#### Infisical

🔗 [Infisical](https://infisical.com/pricing)

**Free tier:** Free: 5 identities, unlimited projects, 3 environments, 10 secret syncs, $0, no audit-log retention. Self-hosted OSS core is free. Paid from $23/month, 14-day trial. (Projects limit raised 3 → Unlimited on 2026-08-03.)

**Use case:** Secrets management and configuration for applications and CI/CD pipelines.

**Pros**
- Free cloud tier with unlimited projects
- Self-hosted OSS core available
- 5 identities free

**Cons**
- Only 3 environments on Free
- 10 secret syncs on Free
- No audit-log retention on Free

*Verified against: https://infisical.com/pricing, https://infisical.com/blog/secrets-manager-pricing, https://outmano.com/tools/infisical/pricing*


#### Doppler

🔗 [Doppler](https://www.doppler.com/pricing)

**Free tier:** Free Developer plan: free for 3 users, 10 projects, 4 environments, 5 config syncs, 50 service tokens, 3 days activity logs, no credit card required. Permanent free tier.

**Use case:** Secrets and configuration management for applications and CI/CD.

**Pros**
- Free for 3 users and 10 projects
- No credit card required
- Simple secrets + config management

**Cons**
- Only 4 environments on Free
- 5 config syncs
- 3 days activity log retention

*Verified against: https://www.doppler.com/pricing, https://www.doppler.com/pricing*


#### Vault

🔗 [Vault](https://www.vaultproject.io/)

**Free tier:** Free, open-source secrets management and encryption tool (Apache 2.0) with no vendor usage or node limits — self-hosted on your own infrastructure. HashiCorp's Vault OSS is free; the Enterprise edition adds extra features.

**Use case:** Centralized secrets management, dynamic secrets, and encryption for infrastructure.

**Pros**
- Free, open source (Apache 2.0)
- No usage or node limits
- Industry-standard secrets management

**Cons**
- Self-hosted; you manage the cluster
- Operational complexity (HA setup, etc.)
- No managed hosting on the free OSS edition

*Verified against: https://www.vaultproject.io/, https://www.vaultproject.io/docs/*


### Analytics


#### PostHog

🔗 [PostHog](https://posthog.com/pricing)

**Free tier:** Free: 1M analytics events/month, 5,000 session replays/month, 1M feature flag requests/month, 100k exceptions/month, 1,500 survey responses/month, 10 GB logs, 1 project, 1-year retention, unlimited team members, no credit card required. Permanent free tier (does not expire).

**Use case:** Product analytics, session replay, feature flags, and error tracking.

**Pros**
- 1M events/month free
- Unlimited team members
- Product analytics + session replay + feature flags + errors in one

**Cons**
- Only 1 project on Free
- 5,000 session replays/month
- 10 GB log storage

*Verified against: https://posthog.com/pricing, https://posthog.com*


---


*Data verified on 2026-12-08. Free tiers and their limits change over time — always confirm on the linked vendor pricing page before relying on them.*
