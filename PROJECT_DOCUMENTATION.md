# Complete Project Documentation & Presentation Guide
## Week 1 Architecture & Cloud Capstone: "Opening Night" Live Demo

---

## 1. Executive Summary & Curriculum Context

This project represents the complete technical delivery of the **Week 1 Architecture & Cloud Capstone**, built according to the instructor and candidate guidelines shared by the CEO. 

### The Core Pedagogical Story: The Digital Restaurant ("The Bistro")
The overarching metaphor connects everyday engineering decisions to running a high-volume digital restaurant on **Opening Night**:
- **Monday (Building a House)**: Architectural blueprints and sprint backlog.
- **Tuesday (The Growing City)**: Caching and horizontal autoscaling for traffic surges.
- **Wednesday (The Rented Workshop)**: Cloud infrastructure (AWS), object storage, and least privilege.
- **Thursday (The Shipping Container)**: Hardened multi-stage containerization.
- **Friday (The Restaurant, Fully Staffed)**: Kubernetes orchestration, decoupled probes, and CI/CD pipelines.
- **Friday PM (Opening Night)**: Live terminal demonstration, live audience orders, telemetry verification, and clean teardown.

---

## 2. CEO Curriculum & Guidelines Reference

The project satisfies all specifications detailed in the curriculum guide images:
- **Week 1 PM Guide**: Architecture & Cloud (Monday to Friday schedule and PM exit gate).
- **Friday PM Extended Session**: Capstone Live Deployment Demo specifications.
- **Capstone Prompts & Scenarios**: Exit check matrix and 10-sentence closing script.

*(All original images are preserved in `docs/images/` for easy inclusion in documentation and reports).*

---

## 3. High-Level System Architecture Diagram

```
                                  [ Guests / Demo Audience (HTTP Clients) ]
                                                     │
                                                     ▼ HTTP Requests (Orders, Menu, Health)
                                  [ Cloud Ingress / Load Balancer (Port 80/443) ]
                                                     │
                         ┌───────────────────────────┴───────────────────────────┐
                         │                                                       │
                         ▼                                                       ▼
              [ Pod 1: FastAPI Replica ]                              [ Pod 2: FastAPI Replica ]
              ┌─────────────────────────┐                             ┌─────────────────────────┐
              │  FastAPI Application    │                             │  FastAPI Application    │
              │  - Auth & Validation    │                             │  - Auth & Validation    │
              │  - Order Controller     │                             │  - Order Controller     │
              │  - Health Probes        │                             │  - Health Probes        │
              └────────────┬────────────┘                             └────────────┬────────────┘
                           │                                                       │
                           └───────────────────────────┬───────────────────────────┘
                                                       │
                                      ┌────────────────┴────────────────┐
                                      │                                 │
                                      ▼                                 ▼
                        [ In-Memory / Redis Cache ]            [ Cloud Storage: AWS S3 ]
                        - Active Menu Items                    - Order Receipts Archive
                        - Fast Session / Rate Limit            - Daily Rollup Reports
                        - Live Table State                     - Backup Snapshots
```

---

## 4. Comprehensive Technology Stack & "Why" Justifications

| Technology | Role in Project | Real-World Analogy | Why This Was Chosen (Defense) |
| :--- | :--- | :--- | :--- |
| **Python 3.13** | Core runtime | The Restaurant Kitchen | High developer velocity, vast ecosystem, and native support for async concurrency. |
| **FastAPI** | REST API Framework | The Waiter & Order Dispatcher | Asynchronous non-blocking I/O (`async/await`) handles thousands of concurrent orders without thread starvation; auto-generates Swagger docs at `/docs`. |
| **Pydantic** | Schema & Validation | The Order Inspector | Strictly validates order items, table numbers, and positive pricing; rejects malformed payloads before they reach backend storage. |
| **Redis** | High-Speed Cache | The Chef's Quick Note Board | Sub-millisecond reads for the static menu (`GET /api/v1/menu`), saving server CPU for order processing and ensuring multi-pod cache coherence. |
| **Docker** | Containerization | The Shipping Container | Multi-stage build isolates build tools; non-root user `appuser` (UID 10001) adheres to the principle of least privilege, preventing host escape vulnerabilities. |
| **Kubernetes (K8s)** | Cluster Orchestration | The Restaurant Floor Manager | Self-heals crashed pods; decouples Liveness (restart process) from Readiness (pause traffic during dependency blips); autoscales via HPA from 2 to 10 pods. |
| **AWS Cloud (VPC, EC2, S3)** | Infrastructure | The Rented Workshop | Provisions isolated cloud networking (VPC), elastic compute (EC2), and secure receipt archiving (S3) with zero hardcoded credentials. |
| **Terraform & CloudFormation** | Infrastructure as Code | Structural Blueprint | Declarative provisioning eliminates human error and enables deterministic, one-command clean teardown. |
| **GitHub Actions & Jenkins** | CI/CD Pipelines | The Quality Assembly Line | Enforces automated quality gates (linting, tests, security key scans, container builds, and smoke tests) before any commit reaches production. |
| **Pytest** | Automated Testing | The Food Safety Inspector | Executes 13 unit, integration, and resilience tests in under 1 second, guaranteeing code health before live demos. |

---

## 5. Live Demonstration Sequence (Step-by-Step)

Follow this chronological execution during live presentations:

### Step 1: Pre-Flight Automated Tests
```powershell
python -m pytest tests/ -v
```
* **Expected Result**: All 13 tests execute and pass in `<1.0s`, verifying root endpoint, probes, menu retrieval, order lifecycle, and traffic bursts.

### Step 2: Start the Production Service
```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
* **Expected Result**: Uvicorn binds to `127.0.0.1:8000`, reading configuration strictly from environment variables according to 12-Factor principles.

### Step 3: Probe Diagnostic Verification
```powershell
python scripts/health_check.py
```
* **Expected Result**: Confirms `/healthz/live` (*The Chef is Breathing*), `/healthz/ready` (*The Kitchen is Prepped*), and `/api/v1/menu`.

### Step 4: Live Audience Order Placement
```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/api/v1/orders" `
  -ContentType "application/json" `
  -Body '{"customer_name":"CEO Observer","table_number":1,"items":[{"item_id":"item-01","quantity":2},{"item_id":"item-05","quantity":1}]}'
```
* **Expected Result**: Returns HTTP 201 Created with generated `order_id` (e.g. `ord-c91a4e22`) and calculated total.

### Step 5: Traffic Burst & Telemetry
```powershell
python scripts/demo_traffic.py --count 5
```
* **Expected Result**: Bursts 5 table orders concurrently and displays real-time telemetry: total orders, total revenue, and active tables.

### Step 6: Automated Clean Teardown
```powershell
powershell -ExecutionPolicy Bypass -File scripts/teardown.ps1
```
* **Expected Result**: Confirms zero lingering Docker containers, removed K8s namespaces, and zero active cloud billing liability.

---

## 6. PowerPoint Presentation Deck Reference

A professional 10-slide widescreen presentation deck has been generated directly in your workspace:
- **File Location**: [Capstone_Project_Presentation.pptx](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/Capstone_Project_Presentation.pptx)
- **Slide Breakdown**:
  1. Title Slide: Project Overview & Presenter Metadata
  2. The 5-Day Story Arc (Connecting Stories to Code)
  3. Executive Summary: The Digital Restaurant Problem & Solution
  4. End-to-End System Architecture Diagram & Data Flow
  5. Technology Decisions: FastAPI & Redis Caching
  6. Technology Decisions: Docker Packaging & Kubernetes Orchestration
  7. Technology Decisions: AWS Cloud, IAM Least Privilege & CI/CD
  8. Opening Night Live Demo Execution Runbook
  9. Architectural Defense: "Why Did You Do It This Way?"
  10. Week 1 Closing Script & Transition to Week 2
