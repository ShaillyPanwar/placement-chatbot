import requests

def web_search(query):
    try:
        url = f"https://api.duckduckgo.com/?q={query}&format=json"
        response = requests.get(url).json()

        # Try abstract
        if response.get("AbstractText"):
            return response["AbstractText"]

        # Try related topics
        related = response.get("RelatedTopics", [])
        if related:
            for item in related:
                if "Text" in item:
                    return item["Text"]

        return "I couldn't find a direct answer, but this topic relates to general concepts available online."

    except:
        return "Error fetching web results."