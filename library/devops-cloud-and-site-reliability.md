# DevOps, Cloud & Site Reliability

> Legend: 🟢 Beginner | 🟡 Intermediate | 🔴 Advanced

### Containers & Orchestration

| Difficulty | Project | What You'll Learn | Stack |
|------------|---------|-------------------|-------|
| 🟢 | [Containerize a Python App with Docker](https://docs.docker.com/get-started/02_our_app/) | Dockerfiles, layers, multi-stage builds | Docker |
| 🟡 | [Deploy a Local Kubernetes Cluster](https://kubernetes.io/docs/tutorials/kubernetes-basics/) | Pods, services, deployments, ingress | kind/minikube, kubectl |
| 🟡 | [Build a Helm Chart for Your App](https://helm.sh/docs/intro/quickstart/) | Templating, values, releases | Helm, Kubernetes |
| 🔴 | [Set Up a Service Mesh with Istio](https://istio.io/latest/docs/setup/getting-started/) | mTLS, traffic management, observability | Istio, Kubernetes |
| 🔴 | [Build a GitOps Pipeline with ArgoCD](https://argo-cd.readthedocs.io/en/stable/getting_started/) | Declarative CD, sync waves, rollbacks | ArgoCD, Kubernetes |

### CI/CD & Automation

| Difficulty | Project | What You'll Learn | Stack |
|------------|---------|-------------------|-------|
| 🟢 | [Set Up GitHub Actions for Testing](https://docs.github.com/en/actions/quickstart) | Workflows, matrices, artifacts | GitHub Actions |
| 🟡 | [Build a Jenkins Pipeline from Scratch](https://www.jenkins.io/doc/pipeline/tour/getting-started/) | Groovy, stages, agents, parallel jobs | Jenkins, Docker |
| 🟡 | [Implement Trunk-Based Development](https://trunkbaseddevelopment.com/) | Feature flags, automated releases | GitHub Actions, LaunchDarkly |
| 🔴 | [Build a Self-Hosted CI/CD Runner on ARM](https://docs.github.com/en/actions/hosting-your-own-runners/managing-self-hosted-runners/about-self-hosted-runners) | Runner management, security hardening | GitHub Actions, ARM, Docker |

### Infrastructure as Code

| Difficulty | Project | What You'll Learn | Stack |
|------------|---------|-------------------|-------|
| 🟡 | [Provision AWS Infrastructure with Terraform](https://developer.hashicorp.com/terraform/tutorials/aws-get-started) | State, modules, remote backends | Terraform, AWS |
| 🟡 | [Automate Server Config with Ansible](https://docs.ansible.com/ansible/latest/getting_started/index.html) | Playbooks, roles, inventories | Ansible, Linux |
| 🔴 | [Build a Multi-Cloud Abstraction Layer](https://www.pulumi.com/docs/get-started/) | Pulumi, state management, policies | Pulumi, TypeScript |

### Observability & Monitoring

| Difficulty | Project | What You'll Learn | Stack |
|------------|---------|-------------------|-------|
| 🟡 | [Set Up Prometheus + Grafana Stack](https://prometheus.io/docs/tutorials/getting_started/) | Metrics, PromQL, dashboards | Prometheus, Grafana |
| 🟡 | [Build a Centralized Logging Pipeline](https://www.elastic.co/guide/en/elastic-stack-get-started/current/get-started-elastic-stack.html) | Log aggregation, parsing, alerts | ELK / Loki |
| 🔴 | [Implement Distributed Tracing with Jaeger](https://www.jaegertracing.io/docs/1.50/getting-started/) | OpenTelemetry, spans, sampling | Jaeger, OpenTelemetry |
| 🔴 | [Build an SLO Dashboard](https://sre.google/workbook/implementing-slos/) | Error budgets, burn rates, alerting | Prometheus, Grafana, PagerDuty |

### Serverless & Cloud Native

| Difficulty | Project | What You'll Learn | Stack |
|------------|---------|-------------------|-------|
| 🟡 | [Build a Serverless API with AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/getting-started.html) | API Gateway, IAM, cold starts | AWS Lambda, Python |
| 🟡 | [Deploy a Static Site on Cloudflare Pages](https://developers.cloudflare.com/pages/get-started/guide/) | Edge functions, KV storage | Cloudflare, Workers |
| 🔴 | [Build an Event-Driven Architecture with EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-get-started.html) | Event buses, rules, targets | AWS, SNS, SQS |
