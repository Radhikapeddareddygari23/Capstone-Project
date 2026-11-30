# Instructor Class Delivery Guide: Week 1 Architecture & Cloud Capstone

> **Delivery Mode**: Live Interactive Lecture & Terminal Walkthrough  
> **Target Audience**: Software Engineering / DevOps Candidates  
> **Core Motto**: *"This afternoon nobody presents slides about a deployment. You deploy, live, and the room places orders."*

---

## 1. Opening Hook & Classroom Framing (10 Minutes)

### Spoken Script / Cue:
> *"Welcome everyone. All week long, we've been building a restaurant in rehearsal.  
> On Monday, we planned the work on a board.  
> On Tuesday, we designed the city infrastructure.  
> On Wednesday, we rented the workshop in the cloud.  
> On Thursday, we containerised our ingredients.  
> On Friday morning, we staffed the kitchen with pods and pipelines.  
> Today is **Opening Night**. In the real world, a dress rehearsal can be faked with screenshots and slide decks. Opening night cannot. Today, we don't look at slides. We deploy live, the room places orders, we inspect telemetry, we answer for our architectural choices, and we clean up after ourselves before leaving."*

---

## 2. The 5-Day Conceptual Journey (Connecting Theory to Code)

Walk the students through each day of the week, showing **what they learned**, **the story anchor**, and **where it lives in this codebase**:

```
 Monday               Tuesday              Wednesday            Thursday             Friday               Friday PM
[Building a House] -> [The Growing City] -> [Rented Workshop] -> [Shipping Container] -> [Fully Staffed] -> [Opening Night]
  Architecture          Scale & Cache         AWS Cloud            Docker               Kubernetes           Live Demo &
  & Jira Board          (Redis + HPA)         (IAM & S3)           (Non-Root)           (Pods, Svc, CI/CD)   Real Orders
```

---

### Monday: Software Design & Agile SDLC
- **Story Anchor**: *Building a House* (Laying the foundation, architectural blueprints, structural framing).
- **Core Concept**: Before writing code, you design system boundaries, API contracts, and organize work into an Agile backlog.
- **Where it lives in the project**:
  - `ARCHITECTURE.md`: The defended one-page design document with high-level component diagrams, Twelve-Factor principles, and API specs.
  - `PROJECT_BOARD.md`: The simulated Jira sprint board with epics (CAP-101 to CAP-107), user stories, and strict Definition of Done (DoD).
- **Classroom Teaching Point**:
  > *"Show the candidates that senior engineers don't start in the terminal. They start with an architecture diagram and user stories. If it isn't defined on the board, it doesn't get deployed to production."*

---

### Tuesday: System Design for Concurrency & High Traffic
- **Story Anchor**: *The Growing City* (Traffic lanes, zoning laws, water reservoirs).
- **Core Concept**: Handling traffic surges without crashing. Separating stateless compute from stateful caching, preventing database bottlenecks, and autoscaling.
- **Where it lives in the project**:
  - `app/services/cache.py`: Cache-aside design using Redis with automatic local in-memory fallback.
  - `app/routes/menu.py`: Reading `/api/v1/menu` from cache rather than hitting backend storage repeatedly.
  - `k8s/hpa.yaml`: Horizontal Pod Autoscaler scaling from 2 to 10 pods when CPU utilization crosses 70%.
- **Classroom Teaching Point**:
  > *"Ask the room: 'What happens when 500 guests order at the same second?' Explain that caching static menu reads preserves CPU cycles for critical order processing, and HPA automatically brings more workers into the kitchen."*

---

### Wednesday: AWS Cloud Fundamentals & Security
- **Story Anchor**: *The Rented Workshop* (Leasing space, issuing keycards, fire safety protocols).
- **Core Concept**: Cloud infrastructure as code, strict least-privilege IAM policies, object storage (S3), and automated cost teardown.
- **Where it lives in the project**:
  - `infra/main.tf` & `infra/cloudformation.yaml`: Declarative infrastructure (VPC, Subnets, Security Groups, S3, EC2).
  - `infra/iam-policy.json`: Explicit least-privilege IAM policy allowing only `s3:PutObject` and `s3:GetObject` on specific bucket ARNs (zero broad `*` admin wildcards).
  - `app/services/storage.py`: Cloud receipt archiving into AWS S3 with local disk fallback.
- **Classroom Teaching Point**:
  > *"Emphasize zero key exposure. No AWS keys hardcoded in Git. Ask: 'Why did we scope IAM to just one bucket?' Because if a container is compromised, the attacker can only read receipts, not wipe the entire company's AWS account."*

---

### Thursday: Docker Containerization
- **Story Anchor**: *The Shipping Container* (Standardized, tamper-evident cargo box that fits any ship, train, or truck).
- **Core Concept**: Multi-stage builds, non-root execution, minimal attack surface, eliminating "it works on my machine".
- **Where it lives in the project**:
  - `Dockerfile`:
    - Stage 1 (`builder`): Compiles dependencies into `/opt/venv`.
    - Stage 2 (`runtime`): Copies only the clean virtual environment into `python:3.13-slim`.
    - User creation: Creates `appuser` (UID 10001) and drops root.
    - `HEALTHCHECK`: Built-in health probe.
  - `docker-compose.yml`: Local orchestrator spinning up the API and Redis together.
- **Classroom Teaching Point**:
  > *"Point out the non-root user. Explain: 'Running containers as root is like handing the restaurant keys to a temp dishwasher. If they get hacked, the host OS is compromised.'"*

---

### Friday AM: Kubernetes Orchestration & CI/CD Pipelines
- **Story Anchor**: *The Restaurant, Fully Staffed* (Head chefs, line cooks, runners, assembly line).
- **Core Concept**: Self-healing pods, decoupled health vs readiness probes, rolling updates with zero downtime, and automated pipelines.
- **Where it lives in the project**:
  - `k8s/deployment.yaml`: 3 replicas, resource requests/limits, pod anti-affinity across nodes.
  - `app/routes/health.py`:
    - `/healthz/live`: Is the process deadlocked? (If failed, restart container).
    - `/healthz/ready`: Is the kitchen prepped? (If failed, pull out of load balancer; do NOT restart).
  - `.github/workflows/ci-cd.yml` & `Jenkinsfile`: Automated pipeline stages (Lint -> Test -> Security Audit -> Container Build -> K8s Apply -> Smoke Test).
- **Classroom Teaching Point**:
  > *"Contrast liveness and readiness probes. If your Redis cache blips, you don't kill the API pods — that creates a crash-restart storm. You simply flip readiness to 503 so traffic pauses until the cache returns."*

---

### Friday PM: Opening Night (The Live Demo)
- **Story Anchor**: *Opening Night* (Real guests, real kitchen orders, live telemetry).
- **Core Concept**: Demonstrating live execution, handling audience requests, fielding defense questions, and executing clean teardown.
- **Where it lives in the project**:
  - `scripts/demo_traffic.py`: Simulates the room placing live orders.
  - `scripts/health_check.py`: Diagnostic pre-flight check.
  - `DEMO_RUNBOOK.md`: The exact live run script.
  - `scripts/teardown.sh` / `scripts/teardown.ps1`: Automated cleanup script.

---

## 3. Live Classroom Demonstration Walkthrough (How to Run it Live)

Open your terminal in front of the candidates and follow this 5-step sequence:

```powershell
# 1. Show the Quality Gate (Passes in <1s)
python -m pytest tests/ -v

# 2. Build the Container Live
docker build -t bistro-api:latest .

# 3. Start the Stack
docker compose up -d

# 4. Verify Probes
python scripts/health_check.py

# 5. Place a Live Order from the Floor
Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/v1/orders" `
  -ContentType "application/json" `
  -Body '{"customer_name":"Candidate Class Guest","table_number":7,"items":[{"item_id":"item-01","quantity":2}]}'

# 6. Fire Real Room Traffic & Show Live Telemetry
python scripts/demo_traffic.py --count 5
```

---

## 4. Teaching Candidates How to Field the "Why?" Question

In the exit gate, each candidate must answer one "why did you do it this way?" question. Teach them these 4 defense formulas:

1. **"Why decoupled Liveness and Readiness probes?"**
   - *Answer*: *"Liveness checks if the process is alive. Readiness checks if downstream dependencies (Redis/S3) are available. If Redis is restarting, liveness keeps the pod alive, while readiness pulls it from the load balancer. If we combined them, K8s would kill healthy pods in a cascading restart loop."*
2. **"Why multi-stage Docker build with an unprivileged non-root user?"**
   - *Answer*: *"The builder stage isolates compilers and build tools so the final image stays slim (~150MB). Running as UID 10001 (`appuser`) ensures that even if an attacker achieves remote code execution inside the container, they cannot access the host kernel or write to root directories."*
3. **"Why external Redis cache over Python in-memory cache?"**
   - *Answer*: *"Our API runs across 3 or more pods. In-memory caching means Pod A and Pod B would have desynchronized views of menu availability and tables. Redis provides a centralized, cluster-wide cache while keeping our API containers 100% stateless."*
4. **"Why declarative teardown scripts?"**
   - *Answer*: *"In cloud environments, zombie resources (unattached EBS volumes, orphan EC2s, lingering NAT gateways) burn budgets silently. An automated teardown script proves engineering discipline and ensures zero billing liability."*

---

## 5. The 10-Sentence Week 1 Retelling (Closing Script)

Use this script verbatim to close the class:

> 1. *"On Monday morning, we stocked the pantry with foundational Python data structures, and by Monday evening, we built the house with system architecture and our Jira sprint board.*  
> 2. *On Tuesday morning, we containerised individual ingredients, and by Tuesday evening, we designed the growing city with load balancing, caching, and horizontal autoscaling.*  
> 3. *On Wednesday morning, we wrote guest lists with HTTP client requests, and by Wednesday evening, we rented the workshop in AWS with IAM roles and S3 storage.*  
> 4. *On Thursday morning, we forged database connections in the workshop, and by Thursday evening, we packed our API into the shipping container with hardened multi-stage Docker builds.*  
> 5. *On Friday morning, we rehearsed kitchen operations with automated testing, and by Friday evening, our restaurant was fully staffed across Kubernetes pods and CI/CD pipelines.*  
> 6. *Tonight, on Opening Night, we opened the doors, took live orders from our guests, defended our architectural choices, and cleaned up every table before leaving.*  
> 7. *In Week 2, our data layer moves from mock archives to live PostgreSQL database migrations.*  
> 8. *In Week 2, our microservice boundaries split into asynchronous message queues like RabbitMQ and Kafka.*  
> 9. *In Week 2, our telemetry advances into distributed OpenTelemetry tracing and Prometheus/Grafana alerting.*  
> 10. *Every skill you proved today is the concrete foundation for the distributed systems you will deploy next week."*
