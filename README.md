<h1 align="center">Md Miftahul Hoda Khan </h1>
<div align="center">

<h3>AI evaluation · task and verifier authoring · backend engineering</h3>
<img src="https://readme-typing-svg.demolab.com?font=Courier+Prime&weight=700&size=38&duration=3000&pause=1000&color=FFFFFF&center=true&vCenter=true&width=900&lines=%3E+I+build+the+gates+agents+have+to+pass." alt="> I build the gates agents have to pass." />


<br/>



<br/><br/>

<p>
<p>
  I convert complex technical challenges into reproducible evaluation tasks: the runtime<br/>
  sandbox, the gold patch, and the deterministic verifier across data engineering, STEM, and CFD.
</p>

</p>

<br/>

<a href="https://linkedin.com/in/md-miftahul-hoda-khan-9621b1249">
<img src="https://img.shields.io/badge/LINKEDIN-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/>
</a>

<a href="https://github.com/Miftahul87">
<img src="https://img.shields.io/badge/GITHUB-181717?style=for-the-badge&logo=github&logoColor=white"/>
</a>

<a href="https://github.com/BasedHardware/omi/pull/26898">
  <img
    src="https://img.shields.io/badge/OPEN_SOURCE-333333?style=for-the-badge&logo=github&logoColor=white"/>


</div>

---

## Benchmark & evaluation work

My day job is adversarial: take a domain problem, turn it into an executable task, then build the
scorer that decides whether an agent genuinely solved it or merely looked like it did.

| Where | Benchmark | What |
| --- | --- | --- |
| **Handshake AI** · Project Dynamo | Terminal-Bench 2 | Benchmark task development, authoring tasks that evaluate AI agents working in terminal environments. |
| **Handshake AI** · Project Insight | Terminal-Bench 4 | Benchmark task development, hands-on across task authoring and grading agent output. |
| **Handshake AI** · Project LUMIERE | STEM (Engineering) | Engineering-domain task authoring, where a correct answer has to come from the underlying physics rather than from pattern-matching the prompt. |
| **Chegg** | STEM (Computer Science) | Subject matter expert and STEM task author in computer science, writing and reviewing worked solutions that have to be correct end to end rather than plausible. |
| **Alignerr** | | CFD task design on **OpenFOAM**, turning simulation problems into checkable engineering tasks. |
| **Ethara AI** · onsite | | LLM post-training. |

**Domains I have authored in:** data engineering · STEM and engineering · computer science · computational fluid dynamics

## ⚙️ Evaluation Harness Architecture

              ┌──────────────────────────────────────────┐
              │    PROBLEM DEFINITION & TASK DESIGN      │
              │  Requirements | Expected Output | Tests  │
              └────────────────────┬─────────────────────┘
                                   │
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │              ISOLATED EXECUTION ENVIRONMENT            │
       │  • Reproducible Task Setup & Runtime                   │
       │  • Docker-Based Execution                              │
       │  • Controlled Environment & Resource Limits            │
       └────────────────────────────┬───────────────────────────┘
                                    │
                         Observation Loop (Tool Execution)
                                    │
                                    ▼
       ┌────────────────────────────────────────────────────────┐
       │               AUTONOMOUS AGENT WORKFLOW                │
       │  • Multi-Agent Triage & Investigation                  │
       │  • Tool Calling & Evidence-Based Debugging             │
       │  • Execution Logs & Agent Outputs                      │
       └────────────────────────────┬───────────────────────────┘
                                    │
                         Completion Signal (EXIT)
                                    │
                                    ▼
       ┌────────────────────────────────────────────────────────┐
       │             DETERMINISTIC VERIFICATION ENGINE          │
       │  • Reference Solution & Automated Tests                │
       │  • AST Validation & Integrity Checks                   │
       │  • Hidden Tests & Regression Validation                │
       └────────────────────────────┬───────────────────────────┘
                                    │
                                    ▼
       ┌────────────────────────────────────────────────────────┐
       │                EVALUATION & REPORTING                  │
       │  • Pass / Fail Results                                 │
       │  • Failure Analysis & Test Coverage                    │
       │  • Benchmark Performance Metrics                       │
       └────────────────────────────────────────────────────────┘



### What a task package actually contains

The problem statement is the easy part. A task is only usable as an eval when all five pieces hold
together:

| Piece | Why it decides whether the task is worth anything |
| --- | --- |
| **Runnable environment** | Containerised and deterministic. If it drifts between runs, every score it produces is noise. |
| **Instructions** | Unambiguous about the goal and silent about the method, or you are testing reading comprehension instead of engineering. |
| **Automated scorer** | Checks the outcome, not the shape of the output. String-matching a solution grades style, not correctness. |
| **Reference solution** | Proves the task is solvable at all, and sets the ceiling the scorer must award full marks to. |
| **Validation evidence** | Shows the whole thing behaves: reference scores full, a no-op scores zero, and the gap between them is real. |

### How I calibrate

A task that every agent passes measures nothing, and one that nothing can pass is usually a broken
verifier rather than a hard problem. So the first job after building is to attack my own task:

- **Both ends pinned.** The reference solution must score full marks and a do-nothing attempt must
  score zero. If the no-op scores above zero, the scorer is reading something it should not.
- **Near-misses must fail.** A plausible, confidently-wrong answer is the case that matters. If it
  passes, the scorer is checking appearance rather than outcome.
- **Hidden cases stay hidden.** Grading assets and expected outputs live outside the environment the
  agent can see. An agent that can read the answer key is not being evaluated.
- **Failure analysis separates causes.** When an agent fails, the question is whether it reasoned
  badly, whether the verifier is wrong, or whether the infrastructure broke. Grading agent output at
  Handshake is mostly this: reading trajectories and telling those three apart.

The part that matters is not the problem statement. It is the environment that runs reproducibly, the
reference solution, and a scorer strict enough that a plausible-looking wrong answer still fails.-


<!-- activity:end -->

---

## Projects

### 01 / Incident Engineer

**Agentic Root-Cause Debugging**

[GitHub Repository](https://github.com/Miftahul87/incident-engineer-)

- Built a two-agent debugging system with a triage agent and an investigator agent.

- Implemented tool-based investigation using logs, grep, test execution and sandboxed Python.

- Designed a verification gate that accepts fixes only after the complete test suite passes.

- Evaluated against 11 incidents: 11/11 resolved compared with 0/11 for the single-prompt baseline.

- Average execution: approximately 5 minutes and $0.0079 per task.

### 02 / Cloud-Native DevOps

**Infrastructure & Deployment Platform**

[GitHub Repository](https://github.com/Miftahul87/cloud-native-devops-)

- Provisioned AWS infrastructure using Terraform.

- Configured VPC, public subnet, security groups and EC2.

- Containerized the application using Docker.

- Configured Nginx as a reverse proxy.

- Implemented automated build and deployment using GitHub Actions.

### 03 / LLM Strategy Agent

**Strategy Generation & Evaluation Harness**

[GitHub Repository](https://github.com/Miftahul87/llm-strategy-agent)

- Built a sandboxed LLM pipeline converting natural-language trading ideas into executable strategy code.

- Implemented static validation and automatic provider failover.

- Developed a 39-case evaluation harness with hidden test data and look-ahead bias detection.

- Recorded 92% pass rate for GPT-OSS-120B versus 28% for Qwen2.5-Coder 7B.

- Built a Numba-based backtesting engine processing 25,000 parameter combinations in under one second.
  
- ### 04 / Deterministic AI Agent Evaluation Harness

**Sandboxed Benchmark & Verification Engine**

[GitHub Repository](https://github.com/Miftahul87/deterministic-agent-eval-harness)

- Built a reproducible evaluation harness for AI coding agents eliminating flaky runs and non-deterministic LLM-as-a-judge scoring.
- Implemented a 4-stage deterministic verification pipeline with anti-tampering diff checks (`TAMPER_DETECTED`) and AST syntax validation before code execution.
- Enforced strict runtime isolation using network-disabled Docker containers (`--network none`), CPU/memory cgroup caps, and `SIGKILL` process-group timeout termination.
- Added dual-mode execution (`docker` and local process-group isolated fallback) with structured JSON trajectory artifacts and automated GitHub Actions CI.
- 
## 📊 Comprehensive Benchmark Design Matrix

| Benchmark Domain | Environment Type | Primary Failure Modes Tested | Verification Method | Evidence |
|---|---|---|---|---|
| Terminal-Bench 2 | Terminal Environment | Incorrect commands, incomplete task execution | Task Outcome Grading | Benchmark Task Authoring |
| Terminal-Bench 4 | Terminal Environment | Incorrect tool usage, incomplete agent solutions | Agent Output Evaluation | Task Authoring & Grading |
| STEM Engineering | Engineering Problems | Incorrect physics, invalid assumptions, calculation errors | Reference Solution & Technical Review | Engineering Task Authoring |
| STEM Computer Science | Programming Tasks | Logical errors, incorrect implementation, incomplete solutions | Worked Solution Review | End-to-End Solution Validation |
| CFD / OpenFOAM | CFD Simulation Environment | Incorrect simulation setup, inaccurate engineering outputs | Reference Solution & Deterministic Checking | CFD Task Design |
| LLM Post-Training | Dataset & Prompt Workflow | Poor output quality, prompt-related failures | Failure Case Analysis & Model Behaviour Review | Dataset Refinement |
| Incident Engineering | Logs, Git & Python Sandbox | Incorrect diagnosis, invalid patches, regression failures | Full Test Suite & Verification Gate | 11/11 Incidents Resolved |
| LLM Strategy Agent | Synthetic Data & Backtesting | Invalid strategy specifications, adversarial inputs, look-ahead bias | Schema Validation, Holdout Testing & Automated Tests | Evaluation Harness |
| AI Agent Evaluation Harness | Isolated Docker Runtime | Non-deterministic execution, file tampering, invalid syntax | AST Validation, Diff Checks & Deterministic Grading | 4-Stage Verification |
| Cloud-Native DevOps | AWS, Docker & Terraform | Infrastructure configuration and deployment failures | GitHub Actions CI/CD & Deployment Workflow | Automated Deployment |



---

## Stack

| | |
| --- | --- |
| **Languages** | Python · Java · SQL · JavaScript |
| **Backend** | FastAPI · Spring Boot · Django REST · REST API design |
| **Data** | PostgreSQL · MySQL · MongoDB |
| **Infra** | Docker · GitHub Actions · Terraform · AWS (EC2, VPC) · Linux |
| **Evaluation** | Task and verifier design · reproducible environments · scorer calibration · failure analysis |
| **Simulation** | OpenFOAM · CFD task design |


---

## 📊 GitHub Telemetry & Engineering Activity


<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Miftahul87&show_icons=true&theme=tokyonight&hide_border=true&include_all_commits=true" width="49%" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Miftahul87&layout=compact&theme=tokyonight&hide_border=true&langs_count=6" width="49%" />
</p>


### Currently learning

Kubernetes · CUDA and GPU kernel profiling · Lean 4 for certificate-based verification · distributed
data processing at scale

## Find me

## 📬 Contact & Engagements
- 📧 **Email:** [mdmiftahulhodakhan@gmail.com](mailto:mdmiftahulhodakhan@gmail.com)

- 🤝 **Focus Areas:** AI Evaluation, Benchmark Design, Task Authoring & Agent Reliability

- 🚀 **Platforms:** Mercor, Handshake AI, AI Research & Evaluation

- 💻 **GitHub:** [github.com/Miftahul87](https://github.com/Miftahul87)


**Open to collaboration in:**

- AI Evaluation & Benchmark Task Authoring

- AI Agent Reliability & Verification

- Backend Engineering & Python

- STEM Engineering & CFD Evaluation

- Cloud Infrastructure & DevOps

- 🔗 **LinkedIn:** [Connect with me](- 🔗 **LinkedIn:** [Md Miftahul Hoda Khan](https://www.linkedin.com/in/md-miftahul-hoda-khan-9621b1249/)
**B.Tech Noida Institute of Engineering and Technology, Greater Noida, 2026**
 
