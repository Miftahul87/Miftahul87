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

<a href="https://github.com/search?q=is%3Apr+author%3AMiftahul87+-user%3AMiftahul87&type=pullrequests">
<img src="https://img.shields.io/badge/OPEN_SOURCE-333333?style=for-the-badge&logo=github&logoColor=white"/>
</a>

<br/>

<a href="https://github.com/BasedHardware/omi/pulls?q=is%3Apr+author%3AMiftahul87+is%3Amerged">
<img src="https://img.shields.io/github/issues-search/BasedHardware/omi?query=is%3Apr%20author%3AMiftahul87%20is%3Amerged&label=omi%20%C2%B7%20merged%20PRs&style=for-the-badge&logo=github&logoColor=white&labelColor=1f2328&color=8250df" alt="Merged pull requests to BasedHardware/omi"/>
</a>

<a href="https://github.com/BasedHardware/omi/pulls?q=is%3Apr+author%3AMiftahul87">
<img src="https://img.shields.io/github/issues-search/BasedHardware/omi?query=is%3Apr%20author%3AMiftahul87&label=omi%20%C2%B7%20pull%20requests&style=for-the-badge&logo=git&logoColor=white&labelColor=1f2328&color=0d9488" alt="All pull requests to BasedHardware/omi"/>
</a>

</div>

---


## Benchmark & evaluation work

My day job is adversarial: take a domain problem, turn it into an executable task, then build the scorer that decides whether an agent genuinely solved it or merely looked like it did.

| Where | Benchmark | What |
|---|---|---|
| Handshake AI · Project Dynamo | Terminal-Bench 2 | Benchmark task development, authoring tasks that evaluate AI agents working in terminal environments. |
| Handshake AI · Project Insight | Terminal-Bench 4 | Benchmark task development, hands-on across task authoring and grading agent output. |
| Handshake AI · Project LUMIERE | STEM (Engineering) | Engineering-domain task authoring, where a correct answer has to come from the underlying physics rather than from pattern-matching the prompt. |
| Chegg | STEM (Computer Science) | Subject matter expert and STEM task author in computer science, writing and reviewing worked solutions that have to be correct end to end rather than plausible. |
| Alignerr | CFD | CFD task design on OpenFOAM, turning simulation problems into checkable engineering tasks. |
| AfterQuery Experts | Statistical Physics & Thermodynamics | Scientific reasoning task authoring, designing physics problems to evaluate AI models and refining task difficulty based on model performance. |
| Ethara AI · onsite | LLM post-training | LLM post-training. |

Domains I have authored in: data engineering · STEM and engineering · computer science · computational fluid dynamics · statistical physics thermodynamics



## ⚙️ Evaluation Harness Architecture

              ┌──────────────────────────────────────────┐
              │     PROBLEM DEFINITION & TASK DESIGN     │
              │  Instructions | Sandbox | Hidden Tests   │
              └────────────────────┬─────────────────────┘
                                   │
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │             ISOLATED EXECUTION ENVIRONMENT             │
       │  • Reproducible Task Setup & Runtime                   │
       │  • Docker-Based Execution (Network Disabled)           │
       │  • CPU / Memory Caps & Hard Timeouts                   │
       └────────────────────────────┬───────────────────────────┘
                                    │
                    Observation Loop (Tool Execution)
                                    │
                                    ▼
       ┌────────────────────────────────────────────────────────┐
       │                    AGENT UNDER TEST                    │
       │  • Any Model or Agent (Harness Is Agent-Agnostic)      │
       │  • Tool Calls & Candidate Patch                        │
       │  • Execution Logs & Trajectory                         │
       └────────────────────────────┬───────────────────────────┘
                                    │
                        Completion Signal (EXIT)
                                    │
                                    ▼
       ┌────────────────────────────────────────────────────────┐
       │           DETERMINISTIC VERIFICATION ENGINE            │
       │  • Anti-Tamper Diff Gate & AST Validation              │
       │  • Hidden Tests & Regression Validation                │
       │  • Calibrated: Reference = Full, No-Op = Zero          │
       └────────────────────────────┬───────────────────────────┘
                                    │
                                    ▼
       ┌────────────────────────────────────────────────────────┐
       │                 EVALUATION & REPORTING                 │
       │  • Pass / Fail or Continuous Score                     │
       │  • Failure Analysis (Agent vs Verifier vs Infra)       │
       │  • JSON Trajectory Artifacts & Benchmark Metrics       │
       └────────────────────────────────────────────────────────┘

## 🏆 Flagship Evaluation Suites & Benchmarks

<table>
<tr>
<td width="50%" valign="top">

<h3 align="center">🖥️ <a href="https://github.com/Miftahul87/cli-agent-bench">cli-agent-bench</a></h3>
<p align="center"><b>CLI Agent Benchmark Graded by Filesystem End State</b></p>

- **12 Seeded Tasks:** Order-preserving de-dupe, quoted CSV sums, version-aware symlinks, permission fixes, archive exclusions.
- **Verification:** Every task ships a verifier, an oracle and a plausible near-miss that must fail.
- **Measured:** Oracle 60/60, near-miss 0/60, no-op 0/60 across 5 seeds.

<p align="center">
<img src="https://img.shields.io/badge/Tasks-12%20Verified-brightgreen" alt="Tasks">
<img src="https://img.shields.io/badge/Runs-Deterministic-blue" alt="Runs">
</p>

</td>
<td width="50%" valign="top">

<h3 align="center">🛠️ <a href="https://github.com/Miftahul87/swe-task-forge">swe-task-forge</a></h3>
<p align="center"><b>SWE-bench Style Task Authoring & Validation</b></p>

- **Build, Validate, Evaluate:** Derives Fail-to-Pass (F2P) and Pass-to-Pass (P2P) lists by running the tests.
- **14 Checks:** Catches untested fixes, stale test lists, flaky tests, leaked statements and fixes that edit tests.
- **Verified Instances:** 4 bundled examples (`intervals`, `lru`, `semver`, `csvlite`), all 14/14.

<p align="center">
<img src="https://img.shields.io/badge/Format-SWE--bench%20Style-orange" alt="Format">
<img src="https://img.shields.io/badge/F2P%2FP2P-Enforced-brightgreen" alt="F2P/P2P">
</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3 align="center">🧠 <a href="https://github.com/Miftahul87/horizon-bench">horizon-bench</a></h3>
<p align="center"><b>Long-Horizon Reliability & Failure Analysis</b></p>

- **14 to 81 Step Tasks:** Rolling upgrades of 4 to 24 interdependent services with a hidden dependency graph.
- **Failure Metrics:** H50, retention, false-done, first invalid step and services left down.
- **Calibration:** 200 episodes per size with scripted reference agents (oracle, slip, window, random).

<p align="center">
<img src="https://img.shields.io/badge/Horizon-14--81%20Steps-red" alt="Horizon">
<img src="https://img.shields.io/badge/Metrics-H50%20%2B%20Retention-purple" alt="Metrics">
</p>

</td>
<td width="50%" valign="top">

<h3 align="center">🧮 <a href="https://github.com/Miftahul87/rlvr-math-verifiers">rlvr-math-verifiers</a></h3>
<p align="center"><b>RLVR Deterministic Reward Verifiers</b></p>

- **Verifiable Rewards:** Binary reward signals (r ∈ {0.0, 1.0}) for maths answers, stable across runs.
- **Exact Engine:** Rationals, surds, pi and polynomials with no floating point and no SymPy.
- **Extraction:** Handles `\boxed{}`, "answer is" lines and GSM8K-style `####` answers.

<p align="center">
<img src="https://img.shields.io/badge/RLVR-Binary%20Rewards-brightgreen" alt="RLVR">
<img src="https://img.shields.io/badge/Engine-Exact-blue" alt="Engine">
</p>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<h3 align="center">🔧 <a href="https://github.com/Miftahul87/toolcall-eval">toolcall-eval</a></h3>
<p align="center"><b>Outcome-Graded Function Calling Benchmark</b></p>

- **Schema Compliance:** Every call is checked against the tool's JSON Schema before it runs.
- **Outcome Grading:** Final world state is compared with a reference solution; any correct route passes.
- **13 Categories:** Chains, conditionals, retry, abstain, clarify, unsupported tools and injected instructions.

<p align="center">
<img src="https://img.shields.io/badge/Tools-10%20Schema--Checked-yellow" alt="Tools">
<img src="https://img.shields.io/badge/JSON%20Schema-Validated-purple" alt="JSON Schema">
</p>

</td>
<td width="50%" valign="top">

<h3 align="center">🚨 <a href="https://github.com/Miftahul87/incident-engineer-">incident-engineer</a></h3>
<p align="center"><b>Agentic Root-Cause Debugging Workflow</b></p>

- **5-Stage Pipeline:** Triage, investigation, minimal patch, diff review, then the full test suite as the final gate.
- **Measured:** 11 incidents, same cases and verifier: agent 11/11, single-shot baseline 0/11.
- **Guardrails:** At most 3 fix attempts before a human checkpoint; patches that touch tests are rejected.

<p align="center">
<img src="https://img.shields.io/badge/Incidents-11%20Resolved-brightgreen" alt="Incidents">
<img src="https://img.shields.io/badge/Models-DeepSeek%20%2B%20Gemini-blue" alt="Models">
</p>

</td>
</tr>

</table>

### What a task package actually contains

The problem statement is the easy part. A task is only usable as an eval when all five pieces hold together:

| Piece | Why it decides whether the task is worth anything |
|:---|:---|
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
reference solution, and a scorer strict enough that a plausible-looking wrong answer still fails.

## 📡 Live activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Miftahul87/Miftahul87/main/assets/activity-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Miftahul87/Miftahul87/main/assets/activity-light.svg" />
    <img src="assets/activity-light.svg" width="640" alt="Open-source pull request summary" />
  </picture>
</p>

<!-- activity:start -->

**17 pull requests** to repositories I don't own · **4 merged** · 11 open

<details open>
<summary><b><a href="https://github.com/BasedHardware/omi">BasedHardware/omi</a></b> · 17 PRs · 4 merged</summary>

| | Pull request |
|---|---|
| 🟣 merged | [#27896 fix(cli): send naive from-segments timestamps as UTC](https://github.com/BasedHardware/omi/pull/27896) |
| 🟣 merged | [#27891 fix(google-calendar): reject inverted event time range with 400 instead of 500](https://github.com/BasedHardware/omi/pull/27891) |
| 🟣 merged | [#27890 fix(developer-api): fall back to title for blank goal desired_outcome](https://github.com/BasedHardware/omi/pull/27890) |
| 🟣 merged | [#27889 fix(users): validate daily summary hour before persisting other settings](https://github.com/BasedHardware/omi/pull/27889) |
| 🟢 open | [#27985 fix(cli): reject a past --finished-at sent without --started-at](https://github.com/BasedHardware/omi/pull/27985) |
| 🟢 open | [#27984 fix(cli): make goal update --clear-unit actually clear the unit](https://github.com/BasedHardware/omi/pull/27984) |
| 🟢 open | [#27983 fix(goals): fall back to title for blank desired_outcome on goal create](https://github.com/BasedHardware/omi/pull/27983) |
| 🟢 open | [#27982 fix(developer): reject invalid memory visibility before writing content](https://github.com/BasedHardware/omi/pull/27982) |
| 🟢 open | [#27981 fix(email): non-ASCII unsubscribe token returns 400 instead of 500](https://github.com/BasedHardware/omi/pull/27981) |
| 🟢 open | [#27895 fix(cli): keep auth login prompts off stdout in --json mode](https://github.com/BasedHardware/omi/pull/27895) |
| 🟢 open | [#27892 fix(chat): 404 generate-title for an unknown session before calling the LLM](https://github.com/BasedHardware/omi/pull/27892) |
| 🟢 open | [#27887 fix(mcp): reject non-string date and timestamp arguments with -32602](https://github.com/BasedHardware/omi/pull/27887) |
| | [and 5 more →](https://github.com/BasedHardware/omi/pulls?q=is%3Apr+author%3AMiftahul87) |

</details>

<sub>Auto-updated from the GitHub API · last run 10 Dec 2026, 07:09 UTC</sub>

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
  
 ### 02 / OWE-Bench Task Prototype

**Benchmark Task Design for AI Agents**

[GitHub Repository](https://github.com/Miftahul87/owe-task-dependency-resolver)

- Prototype task for Mercor's OpenWorldEngineer benchmark, in the Harbor task format.
- Agents must speed up a slow Python dependency resolver on hidden package graphs.
- Exact verifier: every solution is checked against all constraints, so wrong answers fail.
- Continuous scoring across 64 hidden instances; baseline solves 7, reference solves 41.
- Verifier runs submitted code as an unprivileged user so hidden data cannot be read.

### 03 / Cloud-Native DevOps

**Infrastructure & Deployment Platform**

[GitHub Repository](https://github.com/Miftahul87/cloud-native-devops-)

- Provisioned AWS infrastructure using Terraform.

- Configured VPC, public subnet, security groups and EC2.

- Containerized the application using Docker.

- Configured Nginx as a reverse proxy.

- Implemented automated build and deployment using GitHub Actions.

### 04 / LLM Strategy Agent

**Strategy Generation & Evaluation Harness**

[GitHub Repository](https://github.com/Miftahul87/llm-strategy-agent)

- Built a sandboxed LLM pipeline converting natural-language trading ideas into executable strategy code.

- Implemented static validation and automatic provider failover.

- Developed a 39-case evaluation harness with hidden test data and look-ahead bias detection.

- Recorded 92% pass rate for GPT-OSS-120B versus 28% for Qwen2.5-Coder 7B.

- Built a Numba-based backtesting engine processing 25,000 parameter combinations in under one second.
  
- ### 05 / Deterministic AI Agent Evaluation Harness

**Sandboxed Benchmark & Verification Engine**

[GitHub Repository](https://github.com/Miftahul87/deterministic-agent-eval-harness)

- Built a reproducible evaluation harness for AI coding agents eliminating flaky runs and non-deterministic LLM-as-a-judge scoring.
- Implemented a 4-stage deterministic verification pipeline with anti-tampering diff checks (`TAMPER_DETECTED`) and AST syntax validation before code execution.
- Enforced strict runtime isolation using network-disabled Docker containers (`--network none`), CPU/memory cgroup caps, and `SIGKILL` process-group timeout termination.
- Added dual-mode execution (`docker` and local process-group isolated fallback) with structured JSON trajectory artifacts and automated GitHub Actions CI.
- 
## 📊 Benchmark Design Matrix

| Task / Benchmark | Environment | Failure Modes Targeted | Verification Method | Evidence |
|:---|:---|:---|:---|:---|
| [OWE-Bench task prototype](https://github.com/Miftahul87/owe-task-dependency-resolver) | Harbor task, Python container, no network | Timeouts on large graphs, partial or invalid solutions, reading hidden data | Exact constraint check on 64 hidden instances, continuous score | Baseline 7/64, reference 41/64 |
| [Deterministic Agent Eval Harness](https://github.com/Miftahul87/deterministic-agent-eval-harness) | Network-disabled Docker, CPU and memory caps | Test tampering, runaway loops, invalid syntax | Anti-tamper diff gate, AST check, pytest exit code | Sample tasks with gold patches, CI |
| [Incident Engineer](https://github.com/Miftahul87/incident-engineer-) | Repo, logs and Python sandbox | Wrong diagnosis, patches that do not apply, regressions, edited test files | Static diff gate plus full test suite | 11/11 resolved vs 0/11 baseline |
| [LLM Strategy Agent](https://github.com/Miftahul87/llm-strategy-agent) | Synthetic data, fixed seed | Invalid strategy specs, adversarial requests, overfitting to the training window | Schema validation, chronological holdout, automated tests | Reproducible benchmark command |
| [cli-agent-bench](https://github.com/Miftahul87/cli-agent-bench) | Temp working directory, bash and GNU coreutils, fixed environment | Plausible but wrong shell: `sort -u` de-dupe, lexical version sort, `awk -F,` on quoted CSV | Filesystem end-state verifier per task | Oracle 60/60, near-miss 0/60, no-op 0/60 |
| [swe-task-forge](https://github.com/Miftahul87/swe-task-forge) | Repository snapshot, `git apply`, stdlib test runner | Untested fixes, stale test lists, flaky tests, leaked statements, patches that edit tests | 14 validation checks; tests restored from base before scoring | 4 instances valid 14/14, 9 kinds of bad instance rejected |
| [horizon-bench](https://github.com/Miftahul87/horizon-bench) | Seeded service graph, 4 to 24 services | False "done", invalid actions, breakdown on long plans, services left down | Goal-state check, H50 and retention | 200 episodes per size, scripted reference agents |
| [rlvr-math-verifiers](https://github.com/Miftahul87/rlvr-math-verifiers) | Pure Python, no dependencies | Near-equal decimals, ambiguous multiple answers, format variation | Exact rational, surd and polynomial equivalence | Equivalence and response case files, unit tests |
| [toolcall-eval](https://github.com/Miftahul87/toolcall-eval) | Deterministic shop back end, 10 tools | Guessed arguments, extra calls, invented tools, following injected instructions | JSON Schema check per call, final world-state comparison | Scripted agent reports in `results/` |
| Terminal-Bench 2 and 4 (Handshake AI) | Terminal environment | Incorrect commands, incomplete execution, wrong tool usage | Outcome-based grading of agent output | Client work, not public |
| STEM Engineering (Handshake AI) | Engineering problems | Incorrect physics, invalid assumptions, calculation errors | Reference solution and technical review | Client work, not public |
| CFD / OpenFOAM (Alignerr) | CFD simulation | Incorrect simulation setup, inaccurate outputs | Reference solution and deterministic checks | Client work, not public |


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

- 🚀 **Platforms:** AfterQuery, Handshake AI, AI Research & Evaluation

- 💻 **GitHub:** [github.com/Miftahul87](https://github.com/Miftahul87)


**Open to collaboration in:**

- AI Evaluation & Benchmark Task Authoring

- AI Agent Reliability & Verification

- Backend Engineering & Python

- STEM Engineering & CFD Evaluation

- Cloud Infrastructure & DevOps

- 🔗 **LinkedIn:** [Connect with me](- 🔗 **LinkedIn:** [Md Miftahul Hoda Khan](https://www.linkedin.com/in/md-miftahul-hoda-khan-9621b1249/)
**B.Tech Noida Institute of Engineering and Technology, Greater Noida, 2026**
 
