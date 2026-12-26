"""Starter helper for the hosted IndiaInsurances MCP server."""

MCP_URL = "https://indiainsurances.com/mcp"
DOCS = "https://indiainsurances.com/for-agents"


def main() -> None:
    print("IndiaInsurances is a hosted MCP server.")
    print("Add this URL in Claude, ChatGPT, Cursor or any Streamable HTTP client:")
    print(MCP_URL)
    print("Docs:", DOCS)


if __name__ == "__main__":
    main()
