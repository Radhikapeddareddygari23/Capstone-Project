"""
Generates a complete, professional PowerPoint presentation (.pptx)
for the Week 1 Architecture & Cloud Capstone Live Demonstration.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme colors
    PRIMARY = RGBColor(16, 42, 77)      # Deep Navy
    SECONDARY = RGBColor(25, 118, 210)  # Tech Blue
    ACCENT = RGBColor(0, 150, 136)      # Teal
    BG_LIGHT = RGBColor(245, 247, 250)  # Off-white / light slate
    TEXT_DARK = RGBColor(33, 33, 33)    # Charcoal
    WHITE = RGBColor(255, 255, 255)

    def add_header(slide, title_text, category="WEEK 1 ARCHITECTURE & CLOUD CAPSTONE"):
        # Header background banner
        header_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(1.2))
        header_box.fill.solid()
        header_box.fill.fore_color.rgb = PRIMARY
        header_box.line.color.rgb = PRIMARY

        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.8)
        tf.margin_top = Inches(0.15)

        p1 = tf.paragraphs[0]
        p1.text = category.upper()
        p1.font.size = Pt(11)
        p1.font.bold = True
        p1.font.color.rgb = ACCENT

        p2 = tf.add_paragraph()
        p2.text = title_text
        p2.font.size = Pt(24)
        p2.font.bold = True
        p2.font.color.rgb = WHITE

    # --------------------------------------------------------------------------
    # Slide 1: Title Slide
    # --------------------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = PRIMARY
    bg1.line.color.rgb = PRIMARY

    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(4.0))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "CLOUD-NATIVE RESTAURANT ORDER API"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE

    p = tf1.add_paragraph()
    p.text = 'Week 1 Architecture & Cloud Capstone: "Opening Night" Live Demo'
    p.font.size = Pt(22)
    p.font.color.rgb = ACCENT
    p.space_after = Pt(24)

    p = tf1.add_paragraph()
    p.text = "A Complete Walkthrough of Software Design, Caching, AWS Cloud, Docker, Kubernetes & CI/CD"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(180, 205, 237)

    p = tf1.add_paragraph()
    p.text = "\nPresenter: Vishnu Vardhan Reddy | Role: Technical Lead / Architect"
    p.font.size = Pt(14)
    p.font.color.rgb = WHITE

    # --------------------------------------------------------------------------
    # Slide 2: The 5-Day Story Arc
    # --------------------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "The Weekly Curriculum Arc: Connecting Stories to Code")
    
    col_w = Inches(2.2)
    gap = Inches(0.2)
    top_pos = Inches(1.8)
    
    days = [
        ("Mon", "Building a House", "Software Design\nAgile SDLC (Jira)\nOne-Page Architecture", "ARCHITECTURE.md\nPROJECT_BOARD.md"),
        ("Tue", "The Growing City", "High Concurrency\nRedis Cache-Aside\nAutoscaling (HPA)", "cache.py\nk8s/hpa.yaml"),
        ("Wed", "Rented Workshop", "AWS Cloud (VPC, EC2)\nS3 Object Storage\nLeast-Privilege IAM", "infra/main.tf\niam-policy.json"),
        ("Thu", "Shipping Container", "Docker Packaging\nMulti-stage Build\nNon-Root User", "Dockerfile\ndocker-compose.yml"),
        ("Fri", "Fully Staffed", "Kubernetes Pods/Svc\nLiveness/Readiness\nCI/CD Pipelines", "k8s/deployment.yaml\nJenkinsfile")
    ]
    
    for i, (day, anchor, topic, code) in enumerate(days):
        left_pos = Inches(0.8) + i * (col_w + gap)
        box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, top_pos, col_w, Inches(4.8))
        box.fill.solid()
        box.fill.fore_color.rgb = BG_LIGHT
        box.line.color.rgb = SECONDARY
        
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.2)
        
        p = tf.paragraphs[0]
        p.text = day.upper()
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = SECONDARY
        
        p = tf.add_paragraph()
        p.text = f'"{anchor}"'
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.space_after = Pt(12)
        
        p = tf.add_paragraph()
        p.text = topic
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(14)
        
        p = tf.add_paragraph()
        p.text = "Implemented In:"
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = ACCENT
        
        p = tf.add_paragraph()
        p.text = code
        p.font.size = Pt(10)
        p.font.color.rgb = SECONDARY

    # --------------------------------------------------------------------------
    # Slide 3: Executive Summary & The Digital Restaurant Metaphor
    # --------------------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Executive Summary: The Digital Restaurant (\"The Bistro\")")

    left_box = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    left_box.fill.solid()
    left_box.fill.fore_color.rgb = BG_LIGHT
    left_box.line.color.rgb = RGBColor(220, 224, 230)
    tf = left_box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4)
    tf.margin_top = Inches(0.3)

    p = tf.paragraphs[0]
    p.text = "The Real-World Business Problem"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(12)

    bullets = [
        "A modern high-volume restaurant needs a zero-downtime online ordering API.",
        "Guests place food and beverage orders from their mobile phones.",
        "Sudden dining room surges (Opening Night) must not crash the backend.",
        "Orders must be validated, calculated, cached, and archived to cloud storage.",
        "Zero downtime, zero exposed secrets, and self-healing resilience."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = f"•  {b}"
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(8)

    right_box = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    right_box.fill.solid()
    right_box.fill.fore_color.rgb = BG_LIGHT
    right_box.line.color.rgb = RGBColor(220, 224, 230)
    tf = right_box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4)
    tf.margin_top = Inches(0.3)

    p = tf.paragraphs[0]
    p.text = "Our Architectural Solution"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(12)

    sol_bullets = [
        "Stateless Python API: Built with FastAPI for async non-blocking throughput.",
        "Strict Schema Validation: Pydantic models prevent malformed orders.",
        "In-Memory Cache Layer: Redis cache-aside eliminates repeated menu reads.",
        "Automated Scaling: Kubernetes Horizontal Pod Autoscaler handles rushes.",
        "Hardened Packaging: Multi-stage Docker container runs as non-root UID 10001.",
        "Cloud Archive & Teardown: AWS S3 receipt vault + automated cost destruction."
    ]
    for b in sol_bullets:
        p = tf.add_paragraph()
        p.text = f"✔  {b}"
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(8)

    # --------------------------------------------------------------------------
    # Slide 4: System Architecture Diagram
    # --------------------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "End-to-End System Architecture & Data Flow")

    arch_box = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    arch_box.fill.solid()
    arch_box.fill.fore_color.rgb = BG_LIGHT
    arch_box.line.color.rgb = SECONDARY
    tf = arch_box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.5)
    tf.margin_top = Inches(0.4)

    steps = [
        ("1. Client Ingress Layer", "Guests / Demo Audience send HTTP POST /orders or GET /menu -> Cloud Load Balancer / Ingress."),
        ("2. Kubernetes Cluster Pods", "3 stateless FastAPI replicas execute under pod anti-affinity across multiple worker nodes."),
        ("3. High-Speed Cache (Redis)", "Menu and active table state served in <2ms via Redis cache-aside, protecting primary compute."),
        ("4. Resiliency & Health Probes", "K8s actively queries /healthz/live (Process alive) and /healthz/ready (Dependencies prepped)."),
        ("5. Cloud Archive & Teardown", "Receipts archived to AWS S3 bucket with least-privilege IAM; torn down with zero residual cost.")
    ]

    for title, desc in steps:
        p = tf.add_paragraph() if tf.paragraphs[0].text else tf.paragraphs[0]
        p.text = f"▶  {title}"
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = SECONDARY
        p.space_after = Pt(2)

        p = tf.add_paragraph()
        p.text = f"    {desc}"
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(10)

    # --------------------------------------------------------------------------
    # Slide 5: Tech Stack & Justifications (Part 1 - App & Cache)
    # --------------------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Technology Decisions & Justifications: API & Caching")

    box_a = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    box_a.fill.solid()
    box_a.fill.fore_color.rgb = BG_LIGHT
    box_a.line.color.rgb = SECONDARY
    tf = box_a.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.3)

    p = tf.paragraphs[0]
    p.text = "Python 3.13 + FastAPI + Pydantic"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(10)

    p = tf.add_paragraph()
    p.text = "Why Not Flask or Django?"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = SECONDARY

    p = tf.add_paragraph()
    p.text = "• Asynchronous Concurrency: Native async/await allows high request throughput without worker thread starvation."
    p.font.size = Pt(12)
    p.space_after = Pt(6)

    p = tf.add_paragraph()
    p.text = "• Strict Type Safety: Pydantic validates table numbers, positive prices, and item IDs automatically."
    p.font.size = Pt(12)
    p.space_after = Pt(6)

    p = tf.add_paragraph()
    p.text = "• Self-Documenting: Generates interactive Swagger documentation at /docs out of the box."
    p.font.size = Pt(12)

    box_b = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    box_b.fill.solid()
    box_b.fill.fore_color.rgb = BG_LIGHT
    box_b.line.color.rgb = SECONDARY
    tf = box_b.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.3)

    p = tf.paragraphs[0]
    p.text = "Redis In-Memory Caching"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(10)

    p = tf.add_paragraph()
    p.text = "Why Not Python In-Memory Dictionary?"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = SECONDARY

    p = tf.add_paragraph()
    p.text = "• Multi-Pod Cache Coherence: Local dictionaries cause cache drift across 10 scaled pods. Redis provides a centralized truth."
    p.font.size = Pt(12)
    p.space_after = Pt(6)

    p = tf.add_paragraph()
    p.text = "• Sub-Millisecond Latency: Serves menu reads in <2ms, freeing up backend cycles for cooking orders."
    p.font.size = Pt(12)
    p.space_after = Pt(6)

    p = tf.add_paragraph()
    p.text = "• Resilient Fallback: Built with automatic in-memory fallback so tests pass even without a running Redis server."
    p.font.size = Pt(12)

    # --------------------------------------------------------------------------
    # Slide 6: Tech Stack & Justifications (Part 2 - Docker & K8s)
    # --------------------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Technology Decisions: Containerization & Kubernetes")

    box_c = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    box_c.fill.solid()
    box_c.fill.fore_color.rgb = BG_LIGHT
    box_c.line.color.rgb = SECONDARY
    tf = box_c.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.3)

    p = tf.paragraphs[0]
    p.text = "Multi-Stage Hardened Dockerfile"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(10)

    p = tf.add_paragraph()
    p.text = "Why Multi-Stage & Non-Root?"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = SECONDARY

    p = tf.add_paragraph()
    p.text = "• Builder Stage: Compiles wheels and pip dependencies in isolation."
    p.font.size = Pt(12)
    p.space_after = Pt(6)

    p = tf.add_paragraph()
    p.text = "• Slim Runtime: Copies only the clean virtual environment into python:3.13-slim (~150MB vs 800MB standard)."
    p.font.size = Pt(12)
    p.space_after = Pt(6)

    p = tf.add_paragraph()
    p.text = "• Security (Least Privilege): Drops root privileges; executes as unprivileged appuser (UID 10001)."
    p.font.size = Pt(12)

    box_d = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    box_d.fill.solid()
    box_d.fill.fore_color.rgb = BG_LIGHT
    box_d.line.color.rgb = SECONDARY
    tf = box_d.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.3)

    p = tf.paragraphs[0]
    p.text = "Kubernetes Orchestration & HPA"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(10)

    p = tf.add_paragraph()
    p.text = "Why Decoupled Probes & HPA?"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = SECONDARY

    p = tf.add_paragraph()
    p.text = "• Decoupled Liveness vs Readiness: Liveness restarts crashed processes. Readiness pauses traffic during dependency blips."
    p.font.size = Pt(12)
    p.space_after = Pt(6)

    p = tf.add_paragraph()
    p.text = "• Horizontal Pod Autoscaling (HPA): Scales from 2 to 10 pods when CPU utilization crosses 70%."
    p.font.size = Pt(12)
    p.space_after = Pt(6)

    p = tf.add_paragraph()
    p.text = "• Pod Anti-Affinity: Spreads pods across separate nodes to prevent single points of failure."
    p.font.size = Pt(12)

    # --------------------------------------------------------------------------
    # Slide 7: Tech Stack & Justifications (Part 3 - AWS & CI/CD)
    # --------------------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Technology Decisions: AWS Cloud, IAM & CI/CD")

    box_e = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    box_e.fill.solid()
    box_e.fill.fore_color.rgb = BG_LIGHT
    box_e.line.color.rgb = SECONDARY
    tf = box_e.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.3)

    p = tf.paragraphs[0]
    p.text = "AWS Infrastructure as Code (Terraform)"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(10)

    p = tf.add_paragraph()
    p.text = "• Declarative Networking: Provisions VPC, public subnets, internet gateway, and security groups."
    p.font.size = Pt(12)
    p.space_after = Pt(8)

    p = tf.add_paragraph()
    p.text = "• Least-Privilege IAM: Restricts S3 permissions strictly to PutObject and GetObject on the receipts bucket only (zero * admin wildcards)."
    p.font.size = Pt(12)
    p.space_after = Pt(8)

    p = tf.add_paragraph()
    p.text = "• Clean Teardown Record: Automated teardown scripts destroy all resources, ensuring zero linger or cloud costs."
    p.font.size = Pt(12)

    box_f = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.6), Inches(4.8))
    box_f.fill.solid()
    box_f.fill.fore_color.rgb = BG_LIGHT
    box_f.line.color.rgb = SECONDARY
    tf = box_f.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.3)

    p = tf.paragraphs[0]
    p.text = "CI/CD Automation (GitHub Actions & Jenkins)"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = PRIMARY
    p.space_after = Pt(10)

    p = tf.add_paragraph()
    p.text = "• Stage 1 - Quality Gate: Runs flake8 linter and pytest suite with coverage (13 tests passing)."
    p.font.size = Pt(12)
    p.space_after = Pt(8)

    p = tf.add_paragraph()
    p.text = "• Stage 2 - Security Audit: Scans repo to guarantee zero exposed AWS keys or passwords before building."
    p.font.size = Pt(12)
    p.space_after = Pt(8)

    p = tf.add_paragraph()
    p.text = "• Stage 3 - Build & Deploy: Packages multi-stage container and triggers automated smoke tests."
    p.font.size = Pt(12)

    # --------------------------------------------------------------------------
    # Slide 8: Live Demo Execution
    # --------------------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Opening Night Live Demonstration: Execution Flow")

    demo_box = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    demo_box.fill.solid()
    demo_box.fill.fore_color.rgb = BG_LIGHT
    demo_box.line.color.rgb = SECONDARY
    tf = demo_box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4)
    tf.margin_top = Inches(0.3)

    commands = [
        ("Step 1: Automated Quality Gate", "python -m pytest tests/ -v", "13 unit and resilience tests pass in <1 second."),
        ("Step 2: Launch Production Service", "python -m uvicorn app.main:app --host 127.0.0.1 --port 8000", "Stateless ASGI server binds to port 8000."),
        ("Step 3: Probe Diagnostic Verification", "python scripts/health_check.py", "Validates Liveness, Readiness, Cache, and Stats."),
        ("Step 4: Live Audience Order Serving", "Invoke-RestMethod -Method Post http://127.0.0.1:8000/api/v1/orders", "Processes real order called out by room guest."),
        ("Step 5: Simulated Traffic Surge", "python scripts/demo_traffic.py --count 5", "Bursts 5 concurrent table orders and outputs telemetry."),
        ("Step 6: Clean Teardown Verification", "powershell -ExecutionPolicy Bypass -File scripts/teardown.ps1", "Verifies 0 lingering EC2 instances or S3 buckets.")
    ]

    for title, cmd, result in commands:
        p = tf.add_paragraph() if tf.paragraphs[0].text else tf.paragraphs[0]
        p.text = f"•  {title}:  {cmd}"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY

        p = tf.add_paragraph()
        p.text = f"     Output: {result}"
        p.font.size = Pt(11)
        p.font.color.rgb = SECONDARY
        p.space_after = Pt(6)

    # --------------------------------------------------------------------------
    # Slide 9: The "Why?" Defense Bank
    # --------------------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Architectural Defense: \"Why Did You Do It This Way?\"")

    qa_box = s9.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    qa_box.fill.solid()
    qa_box.fill.fore_color.rgb = BG_LIGHT
    qa_box.line.color.rgb = SECONDARY
    tf = qa_box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4)
    tf.margin_top = Inches(0.3)

    qas = [
        ("Q: Why separate Liveness and Readiness probes?",
         "Liveness restarts deadlocked processes. Readiness pulls pods out of the load balancer during temporary dependency blips without killing them, preventing cascading restart storms."),
        ("Q: Why run as an unprivileged non-root user in Docker?",
         "Running as root allows attackers who achieve remote code execution to compromise the host kernel. User appuser (UID 10001) isolates the container to least-privilege runtime access."),
        ("Q: Why use an external Redis cache instead of local Python memory?",
         "Local dictionaries become desynchronized across 10 horizontally scaled pods. Redis provides a centralized, coherent cache while keeping compute pods 100% stateless."),
        ("Q: Why maintain automated teardown scripts?",
         "Idle cloud resources silently generate massive billing liability. Automated teardown proves engineering cost discipline and guarantees zero leftover cloud charges.")
    ]

    for q, a in qas:
        p = tf.add_paragraph() if tf.paragraphs[0].text else tf.paragraphs[0]
        p.text = q
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = PRIMARY

        p = tf.add_paragraph()
        p.text = f"Defense: {a}"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(8)

    # --------------------------------------------------------------------------
    # Slide 10: Conclusion & Week 2 Transition
    # --------------------------------------------------------------------------
    s10 = prs.slides.add_slide(blank_layout)
    bg10 = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg10.fill.solid()
    bg10.fill.fore_color.rgb = PRIMARY
    bg10.line.color.rgb = PRIMARY

    tb10 = s10.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(4.5))
    tf10 = tb10.text_frame
    tf10.word_wrap = True

    p = tf10.paragraphs[0]
    p.text = "WEEK 1 SUMMARY & WHAT WEEK 2 ASKS"
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.space_after = Pt(16)

    p = tf10.add_paragraph()
    p.text = "From Pantry to Opening Night: 12 Stories Connected"
    p.font.size = Pt(18)
    p.font.color.rgb = ACCENT
    p.space_after = Pt(20)

    summary_pts = [
        "✔ Week 1 Mastered: Software Design, Jira SDLC, Redis Caching, AWS Cloud, Docker Containers & Kubernetes.",
        "✔ Opening Night Executed: Zero slides, live deployments, real requests served, clean teardown verified.",
        "➜ Week 2 Preview: Relational PostgreSQL database migrations, asynchronous RabbitMQ/Kafka queues, and OpenTelemetry distributed tracing."
    ]

    for pt in summary_pts:
        p = tf10.add_paragraph()
        p.text = pt
        p.font.size = Pt(14)
        p.font.color.rgb = RGBColor(220, 230, 245)
        p.space_after = Pt(12)

    # Output file path
    output_path = os.path.join(os.getcwd(), "Capstone_Project_Presentation.pptx")
    prs.save(output_path)
    print(f"[OK] Presentation generated successfully at: {output_path}")

if __name__ == "__main__":
    create_deck()
