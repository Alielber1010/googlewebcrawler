"""
MCP Server for Google Programmable Search API
Hosted on port 8051 with streaming HTTP support
"""

import os
from typing import Optional
from fastmcp import FastMCP
import httpx
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("Google Programmable Search API")

# API Configuration
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please set it in .env file.")

BASE_URL = "https://www.googleapis.com/customsearch/v1"


@mcp.tool()
def search(
    query: str,
    num_results: int = 10,
    search_engine_id: Optional[str] = None,
    safe_search: str = "active",
    language: Optional[str] = None,
    country: Optional[str] = None,
    date_restrict: Optional[str] = None,
    file_type: Optional[str] = None,
    image_size: Optional[str] = None,
    image_type: Optional[str] = None,
    rights: Optional[str] = None,
) -> dict:
    """
    Perform a web search using Google Programmable Search API.
    
    Args:
        query: The search query string
        num_results: Number of results to return (1-10, default: 10)
        search_engine_id: Custom search engine ID (if not set globally)
        safe_search: Safe search level (active, moderate, off)
        language: Restrict results to specific language (e.g., 'en', 'es')
        country: Restrict results to specific country (e.g., 'us', 'uk')
        date_restrict: Restrict results by date (e.g., 'd1' for past day, 'w1' for past week)
        file_type: Restrict to specific file type (e.g., 'pdf', 'docx')
        image_size: For image search - size filter (e.g., 'large', 'medium', 'icon')
        image_type: For image search - type filter (e.g., 'photo', 'clipart')
        rights: Filter by usage rights (e.g., 'cc_publicdomain', 'cc_attribute')
    
    Returns:
        Dictionary containing search results with items, total results, and metadata
    """
    engine_id = search_engine_id or os.getenv("SEARCH_ENGINE_ID")
    if not engine_id:
        return {
            "error": "Search engine ID is required. Set it via search_engine_id parameter or SEARCH_ENGINE_ID environment variable."
        }
    
    # Validate num_results
    num_results = max(1, min(10, num_results))
    
    params = {
        "key": API_KEY,
        "cx": engine_id,
        "q": query,
        "num": num_results,
        "safe": safe_search,
    }
    
    # Add optional parameters
    if language:
        params["lr"] = f"lang_{language}"
    if country:
        params["cr"] = f"country{country}"
    if date_restrict:
        params["dateRestrict"] = date_restrict
    if file_type:
        params["fileType"] = file_type
    if image_size:
        params["imgSize"] = image_size
    if image_type:
        params["imgType"] = image_type
    if rights:
        params["rights"] = rights
    
    try:
        with httpx.Client() as client:
            response = client.get(BASE_URL, params=params, timeout=30.0)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as e:
        return {
            "error": f"HTTP error: {e.response.status_code}",
            "message": e.response.text
        }
    except Exception as e:
        return {
            "error": f"Request failed: {str(e)}"
        }


@mcp.tool()
def image_search(
    query: str,
    num_results: int = 10,
    search_engine_id: Optional[str] = None,
    image_size: Optional[str] = None,
    image_type: Optional[str] = None,
    safe_search: str = "active",
) -> dict:
    """
    Perform an image search using Google Programmable Search API.
    
    Args:
        query: The search query string
        num_results: Number of results to return (1-10, default: 10)
        search_engine_id: Custom search engine ID (if not set globally)
        image_size: Size filter (large, medium, icon, xlarge, xxlarge, huge)
        image_type: Type filter (clipart, face, lineart, stock, photo, animated)
        safe_search: Safe search level (active, moderate, off)
    
    Returns:
        Dictionary containing image search results
    """
    engine_id = search_engine_id or os.getenv("SEARCH_ENGINE_ID")
    if not engine_id:
        return {
            "error": "Search engine ID is required. Set it via search_engine_id parameter or SEARCH_ENGINE_ID environment variable."
        }
    
    num_results = max(1, min(10, num_results))
    
    params = {
        "key": API_KEY,
        "cx": engine_id,
        "q": query,
        "num": num_results,
        "searchType": "image",
        "safe": safe_search,
    }
    
    if image_size:
        params["imgSize"] = image_size
    if image_type:
        params["imgType"] = image_type
    
    try:
        with httpx.Client() as client:
            response = client.get(BASE_URL, params=params, timeout=30.0)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as e:
        return {
            "error": f"HTTP error: {e.response.status_code}",
            "message": e.response.text
        }
    except Exception as e:
        return {
            "error": f"Request failed: {str(e)}"
        }


@mcp.tool()
def set_search_engine_id(engine_id: str) -> dict:
    """
    Set the default search engine ID for all searches.
    
    Args:
        engine_id: The custom search engine ID from Google
    
    Returns:
        Confirmation message
    """
    os.environ["SEARCH_ENGINE_ID"] = engine_id
    return {
        "success": True,
        "message": f"Search engine ID set to: {engine_id}",
        "engine_id": engine_id
    }


@mcp.tool()
def get_search_engine_id() -> dict:
    """
    Get the currently configured search engine ID.
    
    Returns:
        Dictionary with the current search engine ID
    """
    engine_id = os.getenv("SEARCH_ENGINE_ID")
    return {
        "engine_id": engine_id,
        "is_set": engine_id is not None
    }


if __name__ == "__main__":
    # Run the server on port 8051 with streaming HTTP support
    # Note: streamable-http transport on port 8051
    # Can also run via: fastmcp run mcp_server.py --transport streamable-http --port 8051
    mcp.run(transport="streamable-http", port=8051)

