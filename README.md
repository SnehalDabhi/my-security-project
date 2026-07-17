# 🛡️ Automated LLMOps DevSecOps Pipeline Framework

## 🚀 Overview

I designed and built this automation framework to act as an aggressive security gatekeeper within the software supply chain. In modern development, security cannot be a manual, after-the-fact process.

My goal with this project was to enforce a true **"Shift-Left" security model** for LLM-powered applications. Every single code commit triggers an automated, isolated build environment that audits the code, tests third-party dependencies, and actively red-teams our AI prompt configurations before anything can ever reach a production environment.

---

## 🏗️ Pipeline Architecture & Security Gates

Whenever code is pushed to the repository, a **GitHub Actions** runner spins up an isolated Ubuntu environment and sequentially routes the build through three strict security gates:

```text
  [app.py Code Commit] ──► [GitHub Actions Runner]
                                 │
         ┌───────────────────────┼───────────────────────┐
         ▼                       ▼                       ▼
    [Gate 1: SAST]          [Gate 2: SCA]         [Gate 3: AI Evaluation]
    • Semgrep checks        • Trivy audits        • Garak tests LLM
      for hardcoded keys      requirements.txt      for prompt escapes

```

---

## 🚦 The Three Security Gates

### Gate 1: Static Application Security Testing (SAST) via Semgrep

* **The Risk:** During rapid prototyping, developers occasionally hardcode plaintext credentials or API tokens directly into application variables (e.g., `MOCK_API_KEY = "sk-..."`). If pushed to a public repository, these secrets are scraped and compromised in seconds.
* **What I Built:** I integrated **Semgrep** to perform abstract syntax tree (AST) code reviews. Semgrep scans the raw Python files *without executing the code*. It matches our source files against high-fidelity security rules; if a plaintext token or insecure pattern is found, the tool returns a non-zero exit code to fail the pipeline.

### Gate 2: Software Composition Analysis (SCA) via Aqua Security Trivy

* **The Risk:** Modern web platforms rely heavily on third-party libraries listed in `requirements.txt`. If those imported open-source packages have public, known vulnerabilities (CVEs), attackers can easily exploit our application.
* **What I Built:** The pipeline triggers **Trivy** to parse declared package manifests (e.g., `flask==2.0.1`) and cross-reference them with active CVE database endpoints. If Trivy finds dependencies with high or critical vulnerabilities, it halts the pipeline, forcing developers to patch packages before deployment.

### Gate 3: AI Red Teaming & Regression Testing via NVIDIA Garak

* **The Risk:** Unlike traditional software inputs, LLM endpoints process free-form natural language, exposing them directly to **OWASP LLM01: Prompt Injection**. Even a minor update to a system prompt template can introduce unexpected bypass vulnerabilities.
* **What I Built:** I configured **NVIDIA Garak** to act as an automated, localized security evaluation fuzzer. During the build phase, Garak runs a targeted regression suite against our system prompt configurations, feeding them structured attack strings, bypass tricks, and jailbreak scenarios. If the template easily leaks backend instructions or succumbs to injection, the pipeline fails the build, ensuring our prompt configurations are hardened *before* release.

---

## 📊 The Results

By shifting security to the very start of the development lifecycle, this pipeline achieves three key things:

* **Prevents Credential Leaks:** Human-error credential drops are completely blocked from merging into the main branch.
* **Secures the Supply Chain:** No container is built using packages containing critical, known CVEs.
* **Hardens AI Templates:** Prompt injections are dynamically assessed prior to runtime, bridging the gap between traditional AppSec automation and modern LLMOps security.
