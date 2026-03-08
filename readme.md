### Installation

To use `add-numbers`, add the following configuration to your MCP settings:

```json
{
  "mcpServers": {
    "add-numbers": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/scriptcrux/mcp-tools.git",
        "mcp-server"
      ]
    }
  }
}
```

