#!/usr/bin/env python3
"""测试@kubb/mcp包"""

import sys
sys.path.insert(0, '/app/auto-mcp-upload/scripts')

import asyncio
from mcp_local_tester import UniversalMCPTester

async def main():
    tester = UniversalMCPTester(
        command="npx",
        args=["-y", "@kubb/mcp"],
        timeout=30
    )
    
    success = await tester.run_test()
    
    if success:
        print("\n✅ 测试成功！MCP服务器可以正常调用list_tools")
        sys.exit(0)
    else:
        print("\n❌ 测试失败！请检查服务器配置和构建")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())