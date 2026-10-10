---
name: mcp-server-builder-guide
description: Guides the creation of custom MCP (Model Context Protocol) servers using FastMCP, mcp-framework, or official SDKs to extend agent capabilities with internal APIs and services.
---

## MCP Server Builder Guide

### What is MCP?
The Model Context Protocol (MCP) is an open standard that enables AI agents to connect to external data sources, tools, and services. MCP servers expose resources and tools that agents can discover and invoke dynamically.

### When to Build a Custom MCP Server
- Your team uses an internal API or service not covered by existing MCP servers.
- You need to expose proprietary business logic to AI agents.
- You want to standardize tool access across multiple AI platforms (Claude, Cursor, Windsurf, Copilot).

### Architecture
An MCP server typically exposes:
- **Resources**: Read-only data the agent can reference (docs, schemas, configs).
- **Tools**: Actions the agent can invoke (API calls, file operations, deployments).
- **Prompts**: Pre-defined templates for common tasks.

### Building with Python (FastMCP)

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-service")

@mcp.tool()
def get_customer_orders(customer_id: str) -> list[dict]:
    """Fetch all orders for a customer."""
    return api_client.get(f"/customers/{customer_id}/orders")

@mcp.resource("docs://api-reference")
def get_api_docs() -> str:
    """Return the internal API documentation."""
    return open("docs/api.md").read()

if __name__ == "__main__":
    mcp.run()
```

### Building with Node.js / TypeScript

```typescript
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';

const server = new Server({ name: 'my-service', version: '1.0.0' });

server.setRequestHandler('tools/list', async () => ({
  tools: [{
    name: 'get_customer_orders',
    description: 'Fetch all orders for a customer',
    inputSchema: {
      type: 'object',
      properties: { customer_id: { type: 'string' } },
      required: ['customer_id']
    }
  }]
}));

server.setRequestHandler('tools/call', async (request) => {
  if (request.params.name === 'get_customer_orders') {
    const orders = await apiClient.getOrders(request.params.arguments.customer_id);
    return { content: [{ type: 'text', text: JSON.stringify(orders) }] };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
```

### MCP Server Configuration (Windsurf)
Add to `mcp_config.json`:

```json
{
  "mcpServers": {
    "my-service": {
      "command": "python",
      "args": ["-m", "my_mcp_server"]
    }
  }
}
```

### Best Practices
- Write clear, detailed tool descriptions — the agent uses them to decide when to call the tool.
- Validate all inputs and return structured error messages.
- Keep tool execution fast (< 5 seconds) — agents may time out.
- Return data in a format the LLM can read easily (markdown tables, JSON with context).
- Version your MCP server and document breaking changes.
- Use environment variables for secrets, never hardcode them.

### Security
- Run MCP servers with least-privilege permissions.
- Sanitize all inputs before passing to internal APIs.
- Rate-limit tool calls to prevent abuse.
- Audit tool usage logs for sensitive operations.
- Do not expose destructive operations (delete, modify) without confirmation prompts.

### Testing
- Write unit tests for each tool handler.
- Test the full server with the MCP inspector:
  ```bash
  npx @modelcontextprotocol/inspector node dist/server.js
  ```

### Anti-Patterns
- Do not expose overly broad tools — keep them focused and composable.
- Do not return raw binary data — convert to text or provide a link.
- Do not ignore errors — return helpful error messages to the agent.
- Do not build MCP servers for public APIs that already have official servers.
