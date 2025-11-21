from langchain.tools import tool
from serpapi.google_search import GoogleSearch


@tool
def amazon_search(query: str) -> str:
    """Search for skincare products on Amazon using SerpAPI."""
    params = {
        "engine": "amazon",
        "amazon_domain": "amazon.in",
        "type": "search",
        "api_key": "03ec50597808892c94defcbe27e21287a5f9b890db5411b80078ebc6bd3747d6",  # Set your key as env variable
        "k": query,
    }


    search = GoogleSearch(params)
    results = search.get_dict()
    products = results.get("organic_results", [])  #get the value associated with the key "organic_results"

    if not products:
        return f"No Amazon results found for: {query}"

    # Format the top 2 results
    output = ""
    for product in products[:10]:  # Get top 10
        #Gets the "title" of the product.
        title = product.get("title", "No title")

        # Handle price as string or dict
        price_data = product.get("price", "No price")
        if isinstance(price_data, dict):  #If it's a dict, get "raw" price
            price = price_data.get("raw", "No price")
        else:
            price = price_data

        link = product.get("link", "No link")
        output += f"{title} - {price}\n{link}\n\n"

    return output.strip()