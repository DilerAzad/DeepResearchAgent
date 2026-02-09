import requests
import urllib.parse


def search_web(query):
    
    # Encode query safely
    encoded_query = urllib.parse.quote(query)
    
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{encoded_query}"
    
    headers = {
        "User-Agent": "AI-Agent/1.0"
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        return "No research data found."
    
    data = response.json()
    
    # Handle disambiguation pages
    if data.get("type") == "disambiguation":
        return "Topic is ambiguous. Please be more specific."
    
    return data.get("extract", "No summary available.")

