# Assignment 3 — Write an MCP Server

## Host, client and server

- **Host:** the application the person interacts with, such as an MCP-capable desktop assistant or editor.
- **Client:** the host-side connector that manages the protocol connection to a particular MCP server.
- **Server:** this project's Python process, which exposes agriculture tools and a document-list resource.

## Exposed capabilities

Tools:
- `lookup_agriculture_guidance(query, top_k)` — RAG lookup with source and chunk labels.
- `calculate_field_water(area_hectares, water_mm)` — water-volume calculation.
- `save_note_after_confirmation(filename, content, confirmed)` — file-writing side effect guarded by explicit confirmation.

Resource:
- `agriculture://documents` — lists the document filenames indexed in Chroma.

A **tool** is an action the model invokes; a **resource** is read-only context a host can fetch. The resource lists available document names; it does not run a search.

## Run

Install `requirements.txt`, configure `.env`, ensure Chroma is available, then:
```bash
python mcp_server.py
```
The server uses stdio transport by default through FastMCP. Configure an MCP-compatible host with the absolute path to the Python executable and `mcp_server.py`. Example configuration:
```json
{
  "mcpServers": {
    "agriculture-knowledge-agent": {
      "command": "/absolute/path/to/.venv/bin/python",
      "args": ["/absolute/path/to/week-4-agents-and-mcp/mcp_server.py"]
    }
  }
}
```
On Windows, use the absolute path to `.venv\Scripts\python.exe`.

## Error handling and evidence

Each tool catches exceptions and returns a readable error string instead of crashing the host session. After connecting to a real MCP host, test one lookup, one calculation and the `agriculture://documents` resource. Capture a screenshot from the actual host and save it as `03-mcp-server/mcp-host-working.png`. No screenshot is fabricated in this bundle.
