from app.services.search_service import search_web


search_tools = [
    {
        "type": "function",
        "name": "search_web",
        "description": "Search the web for research information",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query"
                }
            },
            "required": ["query"]
        }
    }
]


def execute_tool(name, arguments):

    if name == "search_web":
        return search_web(arguments["query"])

    return "Unknown tool"
