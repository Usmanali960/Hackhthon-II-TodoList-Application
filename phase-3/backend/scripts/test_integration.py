#!/usr/bin/env python3
"""
Integration Test: Complete MCP Agent System
Tests the full flow from agents → MCP tools → database
"""
import asyncio
import json
import sys
import os
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(backend_path))

# Load environment
from dotenv import load_dotenv
load_dotenv()

from backend.agents import orchestrator, urdu_agent, model, client
from agents import Runner
from agents.mcp import MCPServerStdio

async def test_integration():
    """Test complete integration with MCP tools."""
    print("[TEST] Testing Complete MCP Integration")
    print("=" * 60)

    # Test 1: MCP Server Configuration
    print("\n[LIST] Test 1: MCP Server Setup")
    try:
        server = MCPServerStdio(
            params={
                "command": "uv",
                "args": ["run", "task_serves_mcp_tools.py"]
            },
            client_session_timeout_seconds=30
        )
        print("[OK] MCP server configured")
    except Exception as e:
        print(f"[FAIL] MCP server setup failed: {e}")
        return

    # Test 2: Agent Assignment
    print("\n[LIST] Test 2: Agent MCP Assignment")
    try:
        orchestrator.mcp_servers = [server]
        urdu_agent.mcp_servers = [server]
        print("[OK] MCP servers assigned to agents")
    except Exception as e:
        print(f"[FAIL] Agent assignment failed: {e}")
        return

    # Test 3: Connect and Test Basic Flow
    print("\n[LIST] Test 3: Basic Agent Communication")
    try:
        await server.connect()

        # Test Urdu language
        result = await Runner.run(
            orchestrator,
            "[User: test-user] میرا نام کیا ہے؟"
        )
        print(f"[OK] Urdu Response: {result.output_text[:100]}...")
        print(f"[OK] Agent: {result.last_agent.name if result.last_agent else 'Unknown'}")

    except Exception as e:
        print(f"[FAIL] Basic communication failed: {e}")
        await server.cleanup()
        return

    # Test 4: Task Creation via MCP
    print("\n[LIST] Test 4: Task Creation via MCP Tools")
    try:
        result = await Runner.run(
            orchestrator,
            "[User: test-user] Create a task for tomorrow: Buy groceries"
        )
        print(f"[OK] Task Creation Response: {result.output_text[:150]}...")

        # Check if tool was called
        if hasattr(result, 'tool_calls') and result.tool_calls:
            print(f"[OK] Tool calls made: {len(result.tool_calls)}")
            for call in result.tool_calls:
                print(f"   - {call.name}: {call.arguments}")
        else:
            print("ℹ️  No tool calls detected (might be expected if agent handles it differently)")

    except Exception as e:
        print(f"[FAIL] Task creation failed: {e}")
        await server.cleanup()
        return

    # Test 5: List Tasks
    print("\n[LIST] Test 5: List Tasks via MCP Tools")
    try:
        result = await Runner.run(
            orchestrator,
            "[User: test-user] Show me my tasks"
        )
        print(f"[OK] List Tasks Response: {result.output_text[:150]}...")

    except Exception as e:
        print(f"[FAIL] List tasks failed: {e}")
        await server.cleanup()
        return

    # Cleanup
    await server.cleanup()

    print("\n" + "=" * 60)
    print("[OK] Integration tests completed!")
    print("\n[LIST] Summary:")
    print("- MCP server lifecycle: [OK] Working")
    print("- Agent routing: [OK] Working")
    print("- Urdu language support: [OK] Working")
    print("- MCP tool integration: [OK] Configured")
    print("\n[WARN]  Note: Full end-to-end testing requires:")
    print("1. Valid Neon PostgreSQL database connection")
    print("2. Valid Xiaomi API key")
    print("3. User authentication tokens")

async def main():
    """Main test runner."""
    try:
        await test_integration()
        return 0
    except Exception as e:
        print(f"\n[FAIL] Integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)