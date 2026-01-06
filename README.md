# Google Programmable Search API MCP Server

MCP server for Google Programmable Search API, hosted on port 8051 with streaming HTTP support.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure your API key:
   - The `.env` file contains your Google API key
   - If you need to change it, edit the `GOOGLE_API_KEY` value in `.env`

3. Get your Custom Search Engine ID:
   - Go to [Google Custom Search](https://programmablesearchengine.google.com/)
   - Create a new search engine or use an existing one
   - Copy the Search Engine ID (CX)
   - Optionally add it to `.env` as `SEARCH_ENGINE_ID`

4. Run the server:
```bash
# Direct execution (runs on port 8051 with streamable-http)
python mcp_server.py

# Or using fastmcp CLI
fastmcp run mcp_server.py --transport streamable-http --port 8051
```

The server will start on port 8051 with streaming HTTP support.

## Configuration

The API key is stored in the `.env` file. You need to set your Search Engine ID either:
- Adding `SEARCH_ENGINE_ID=your-id` to the `.env` file
- Using the `set_search_engine_id` function
- Or by setting the `SEARCH_ENGINE_ID` environment variable

## Available Functions

- `search`: Perform web searches with various filters
- `image_search`: Search for images
- `set_search_engine_id`: Set the default search engine ID
- `get_search_engine_id`: Get the current search engine ID

## API Limits

- Up to 100 free searches per day
- 10 results per request maximum

## Usage Example

```python
# Set your search engine ID first
set_search_engine_id("your-engine-id")

# Perform a search
results = search(query="Python programming", num_results=5)

# Image search
images = image_search(query="sunset", image_size="large")
```

