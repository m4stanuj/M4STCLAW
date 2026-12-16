"""Offline-safe quickstart demo for M4STCLAW.

Exercises:
1. 9-chain task router (`classify_task`)
2. Multi-provider waterfall / fallback configuration (`TASK_CHAINS`)
3. 3-tier cognitive memory (Working T1, Episodic T2, Semantic T3)
4. Multi-agent `MeshOrchestrator` initialization (no live API keys required)
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="m4stclaw_demo_") as tmpdir:
        os.environ["M4STCLAW_CONFIG"] = str(Path(tmpdir))

        from m4stclaw.core import fallback, memory, router
        from m4stclaw.core.mesh import MeshOrchestrator

        print("=== M4STCLAW Offline Quickstart Demo ===")

        # 1. Task Router (9 chains)
        sample_prompts = [
            "Write a Python function to parse JSON safely",
            "Explain step-by-step why cosine similarity works",
            "Scan localhost port 8000 with nmap",
            "Quick tldr of MCP protocol",
        ]
        print("\n[1] Task Router Classification:")
        for prompt in sample_prompts:
            chain = router.classify_task(prompt)
            providers = [p[0] for p in fallback.TASK_CHAINS.get(chain, [])]
            print(f"  - '{prompt}' -> chain='{chain}' | waterfall={providers}")

        # 2. Provider Waterfall Configuration
        print("\n[2] Provider Waterfall Summary:")
        print(f"  - Total chains: {len(fallback.TASK_CHAINS)}")
        print(f"  - Total fallback providers: {len(fallback.ALL_PROVIDERS)}")

        # 3. 3-Tier Cognitive Memory (T1 Working, T2 Episodic, T3 Semantic)
        print("\n[3] 3-Tier Cognitive Memory:")
        memory.set_working_value("demo_session", {"mode": "offline", "status": "active"})
        t1_val = memory.get_working_value("demo_session")
        print(f"  - T1 Working: {t1_val}")

        memory.add_episodic_log(
            task_type="code",
            query="Offline demo task",
            response="Verified 3-tier memory pipeline.",
            success=True,
        )
        t2_hits = memory.search_episodic_logs(keyword="Offline demo", limit=2)
        print(f"  - T2 Episodic hits: {len(t2_hits)}")

        memory.add_semantic_memory(
            "M4STCLAW routes tasks across 9 chains with 3-tier cognitive memory.",
            metadata={"source": "quickstart_demo"},
        )
        t3_hits = memory.query_semantic_memory("9 chains cognitive memory", limit=2)
        print(f"  - T3 Semantic hits: {len(t3_hits)}")

        # 4. Mesh Orchestrator Config
        print("\n[4] Mesh Orchestrator:")
        logs: list[tuple[str, str]] = []
        orchestrator = MeshOrchestrator(log_callback=lambda agent, msg: logs.append((agent, msg)))
        orchestrator._emit_log("system", "MeshOrchestrator initialized in offline demo mode.")
        print(f"  - Captured mesh log entries: {len(logs)}")

        print("\nDemo completed successfully (offline-safe, zero API keys needed).")


if __name__ == "__main__":
    main()
