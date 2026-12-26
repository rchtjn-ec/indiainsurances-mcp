# IndiaInsurances MCP

Official hosted [Model Context Protocol](https://modelcontextprotocol.io/) server.

- MCP URL: `https://indiainsurances.com/mcp`
- Transport: Streamable HTTP
- Auth: No key. Free.
- Docs: https://indiainsurances.com/for-agents
- Guide: https://indiainsurances.com/llms.txt
- OpenAPI / API: https://indiainsurances.com/api/v1/openapi.json
- Live version: 1.4.0

## Connect

```json
{
  "mcpServers": {
    "indiainsurances": {
      "url": "https://indiainsurances.com/mcp"
    }
  }
}
```

Claude Code:

```bash
claude mcp add --transport http indiainsurances https://indiainsurances.com/mcp
```

## What it does

Free MCP for every IRDAI insurance product, clause by clause, plus doctor, nurse and agent registers. 33 tools, v1.4.0. No API key.

This repository is a listing and starter wrapper. The server itself runs at the URL above.

## Registry

Official MCP Registry name: `com.indiainsurances/mcp`
