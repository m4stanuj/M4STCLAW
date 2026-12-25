"""Tests verifying FastMCP tool registrations and local offline tool contracts."""

from m4stclaw.servers.server_definitions import (
    mcp,
    memory_get_session,
    memory_set_session,
    router_classify,
    router_status,
)

EXPECTED_TOOLS = {
    "router_classify",
    "router_status",
    "llm_query",
    "memory_get_session",
    "memory_set_session",
    "memory_add_episodic",
    "memory_search_episodic",
    "memory_add_semantic",
    "memory_query_semantic",
    "shell_execute",
    "browser_visit",
    "vision_analyze",
    "scrapling_fetch",
    "pentest_nmap",
    "pentest_nuclei",
    "pentest_shodan",
    "composio_action",
    "mesh_run",
    "scrapling_search",
    "n8n_agent_trigger",
}


def test_fastmcp_registers_all_twenty_tools() -> None:
    """Verify the unified FastMCP server registers the exact documented tool set."""
    tool_names = set(mcp._tool_manager._tools.keys())
    assert EXPECTED_TOOLS.issubset(tool_names)
    assert len(tool_names) == 20


def test_offline_mcp_tools_smoke() -> None:
    """Verify router and session memory MCP tools operate deterministically offline."""
    assert router_classify("debug python sql bug") == "code"
    assert memory_set_session("pytest_probe", "ok") == "Key 'pytest_probe' set to 'ok'."
    assert memory_get_session("pytest_probe") == "ok"
    assert isinstance(router_status(), str)
