<div align="center">

# M4STCLAW v3.6 — Autonomous Agent Mesh OS
### 9-Chain Task Router, Multi-Provider Waterfall, 3-Tier Cognitive Memory & 20-Tool FastMCP Server

[![CI](https://github.com/m4stanuj/M4STCLAW/actions/workflows/ci.yml/badge.svg)](https://github.com/m4stanuj/M4STCLAW/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](pyproject.toml)
[![Scrapling Anti-Bot](https://img.shields.io/badge/Stealth_Scraper-Scrapling-FF6F00?style=for-the-badge)](https://github.com/D4Vinci/Scrapling)
[![FastMCP](https://img.shields.io/badge/FastMCP-20_Tools-8b5cf6?style=for-the-badge)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](LICENSE)

<br/>

<img src="assets/m4stclaw-hero-banner.jpg" alt="M4STCLAW Autonomous Agent Mesh Hero Banner" width="100%" />

<br/>

**M4STCLAW** is a local-first Python + FastAPI + FastMCP autonomous agent operating system architected by **Mast Anuj ([@m4stanuj](https://github.com/m4stanuj))**. Designed for zero-local-VRAM workstations and free-tier APIs, it routes requests across 9 specialized task chains (`speed`, `reasoning`, `code`, `vision`, `research`, `agent`, `write`, `pentest`, `offline`), rotates provider API keys with cooldown tracking, preserves context across Working -> Episodic -> Semantic memory tiers, and exposes 20 MCP tools to IDE clients.

[Quick Start](#quick-start) • [Architecture](#system-architecture) • [Capabilities](#capabilities--trade-offs) • [Demos](#demos) • [FastMCP Tools](#fastmcp-tool-ecosystem-20-tools) • [Dashboard & Endpoints](#local-dashboard--optional-tunnels)

</div>

---

## System Architecture

M4STCLAW orchestrates multi-agent execution, memory recall, and provider fallback cleanly with zero Docker or Redis dependencies required for core runtime:

<div align="center">
<img src="assets/m4stclaw-mesh-demo.gif" alt="M4STCLAW Autonomous Agent Mesh Live Flow" width="95%" />
<br/><br/>
<img src="assets/m4stclaw-architecture.jpg" alt="M4STCLAW 3-Tier Architecture Diagram" width="95%" />
</div>

```mermaid
graph TD
    User([User / MCP Client / FastAPI UI]) --> Router[Task Router: 9 Word-Boundary Chains]

    subgraph "Core Orchestration & Memory"
        Router --> Mesh[MeshOrchestrator: Coder -> Auditor -> Tester]
        Router --> Cache[Semantic Jaccard Cache >= 0.82]
        Router --> Mem[3-Tier Memory: Working / Episodic / Semantic]
        Router --> FastMCP[FastMCP Server: 20 Registered Tools]
    end

    subgraph "Execution & Free-Tier Waterfall"
        Router --> Waterfall[Key-Rotated Waterfall: Cerebras, Groq, NVIDIA NIM, Gemini, DeepSeek, Ollama]
        FastMCP --> Scrapling[Scrapling Stealth Fetch & Search]
        FastMCP --> LocalTools[Sandboxed Shell, Playwright, Vision OCR, Scope-Locked Pentest]
    end
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the complete module map and security boundaries.

---

## Capabilities & Trade-Offs

How M4STCLAW combines specialized open-source primitives inside one cohesive local runtime:

| Capability | Focused Single-Purpose Tools | **M4STCLAW v3.6 (Local Mesh)** |
| :--- | :--- | :--- |
| **Anti-Bot Web Extraction** | Standalone crawler scripts | Built-in `scrapling_fetch` & `scrapling_search` MCP tools + HTTP fallback |
| **Task-Aware Provider Routing** | Single-provider client SDK | Word-boundary classifier routing across 9 chains & 11-provider fallback |
| **API Key Rotation & Cooldowns** | Manual `.env` key swaps | Thread-safe key rotation with automatic per-key rate-limit cooldowns |
| **3-Tier Cognitive Memory** | Vector DB only | Working (`T1`), cross-session Episodic logs (`T2`), Chroma + TF-IDF Semantic (`T3`) |
| **Multi-Agent Verification Loop** | One-shot prompt completion | `MeshOrchestrator` cyclic `Coder -> Auditor -> Tester` quality refinement |
| **MCP Protocol Surface** | Separate servers per tool | Single FastMCP server exposing 20 tools + FastAPI UI on `127.0.0.1:8000` |
| **Local-First Runtime** | Docker + external cache required | Pure Python `>=3.11` with local SQLite/JSON/Chroma persistence |

---

## Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/m4stanuj/M4STCLAW.git
cd M4STCLAW
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
```

### 2. Configure API Keys (`.env`)

Copy `.env.template` to `.env` and add keys only for the providers you want to activate (free tiers supported; `offline` chain targets local Ollama):

```env
CEREBRAS_API_KEY=...
GROQ_API_KEY=...
NVIDIA_API_KEY=...
GEMINI_API_KEY=...
DEEPSEEK_API_KEY=...
```

### 3. Run the Dashboard & MCP Server

```bash
python -m m4stclaw.start
```

Open the local coordinator UI at `http://127.0.0.1:8000`.

<div align="center">
<img src="assets/m4stclaw-demo.svg" alt="M4STCLAW Interactive Workflow Preview" width="95%" />
</div>

### 4. Run Tests & Lint

```bash
pytest tests/ -v
ruff check m4stclaw tests
```

---

## Demos

Run the offline-safe quickstart demo (exercises 3-tier memory, 9-chain task routing, provider waterfall configuration, and `MeshOrchestrator` without requiring live API keys):

```bash
python demos/quickstart_demo.py
```

---

## Local Dashboard & Optional Tunnels

By default, M4STCLAW binds strictly to localhost (`127.0.0.1:8000`) with CORS restricted to localhost origins:

| Service | Default Local Address | Purpose |
| :--- | :--- | :--- |
| **Coordinator UI & REST API** | `http://127.0.0.1:8000` | Web dashboard, chain inspector, key status & SSE health checks |
| **FastMCP Tool Server** | Mounted via `server_definitions.py` | 20 MCP tools for Antigravity IDE, Claude Desktop, OpenCode, or Cursor |
| **Optional n8n Webhook Target** | `http://127.0.0.1:5678/webhook/agent-trigger` | Local webhook target for `n8n_agent_trigger` background automations |

If remote access is needed, pair `127.0.0.1:8000` with an authenticated Cloudflare Access Tunnel rather than committing ephemeral public quick-tunnel URLs.

---

## FastMCP Tool Ecosystem (20 Tools)

Registered directly in [`m4stclaw/servers/server_definitions.py`](m4stclaw/servers/server_definitions.py):

- **Routing & Cache (3):** `router_classify`, `router_status`, `llm_query`
- **3-Tier Memory (6):** `memory_get_session`, `memory_set_session`, `memory_add_episodic`, `memory_search_episodic`, `memory_add_semantic`, `memory_query_semantic`
- **Execution, Browser, Scraping & Mesh (6):** `shell_execute`, `browser_visit`, `vision_analyze`, `scrapling_fetch`, `scrapling_search`, `mesh_run`
- **Security & Automation (5):** `pentest_nmap`, `pentest_nuclei`, `pentest_shodan` (scope-locked to allowlisted targets), `composio_action`, `n8n_agent_trigger`

---

## Security & Code Compliance

- **Zero Hardcoded Secrets:** API keys are loaded from `.env` and masked in UI responses.
- **Command Allow-Listing:** `shell_handler.py` blocks shell metacharacters (`;`, `&&`, `|`, `` ` ``, `$()`).
- **Scope-Locked Security Scans:** `pentest_handler.py` enforces target allow-listing (`localhost` by default).
- **Air-Gapped Memory Fallback:** Falls back cleanly to deterministic TF-IDF cosine similarity when vector embeddings are unavailable.

---

## Author & Attribution

- **Architect:** Mast Anuj ([@m4stanuj](https://github.com/m4stanuj))
- **Stealth Scraping Engine:** [Scrapling](https://github.com/D4Vinci/Scrapling)
- **License:** [MIT](LICENSE)

<div align="center">
<b>M4STCLAW OS — Built by @m4stanuj</b>
</div>
