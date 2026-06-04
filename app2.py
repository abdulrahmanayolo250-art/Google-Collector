import os
from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

SERP_API_KEY = "1ff1a437d5c88715fe0bee80d638a7c82e7fc2525823666137a92e8505903f36"
SERP_API_URL = "https://serpapi.com/search"


def normalize_link(link):
    if not link:
        return None
    return link.split('?')[0].rstrip('/')


def fetch_search_results(query, max_results=300):
    if max_results is None:
        max_results = 300

    try:
        max_results = int(max_results)
    except (TypeError, ValueError):
        max_results = 300

    max_results = max(1, min(max_results, 300))

    results = []
    seen = set()
    page = 0

    # Paginate through results (SERP API returns ~10 results per page)
    while len(results) < max_results:
        start = page * 10
        params = {
            "q": query,
            "api_key": SERP_API_KEY,
            "num": 10,
            "start": start
        }

        try:
            response = requests.get(SERP_API_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching results: {e}")
            break

        # Extract results from SERP API response
        organic_results = data.get("organic_results", [])
        
        if not organic_results:
            break
        
        for item in organic_results:
            if len(results) >= max_results:
                break
                
            link = item.get("link")
            key = normalize_link(link)
            if not key or key in seen:
                continue

            seen.add(key)
            results.append({
                "title": item.get("title"),
                "link": link,
                "snippet": item.get("snippet")
            })

        page += 1

    return results


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/search-page")
def search_page():
    query = request.args.get("q")
    if not query:
        return "<p>No query entered. <a href='/'>Go back</a></p>", 400

    max_results = request.args.get("max_results", 300)
    results = fetch_search_results(query, max_results=max_results)

    html = f"<h1>Results for: {query}</h1>"
    html += f"<p>Showing {len(results)} results (requested up to {max_results}).</p>"
    if not results:
        html += "<p>No results found.</p>"

    for item in results:
        html += f"""
        <div style='margin-bottom:20px'>
            <a href='{item['link']}' target='_blank'>
                <h3>{item['title']}</h3>
            </a>
            <p>{item['snippet']}</p>
        </div>
        """

    html += "<p><a href='/'>Back to search</a></p>"
    return html

@app.route("/search")
def search():
    query = request.args.get("q")

    if not query:
        return jsonify({"error": "No query entered"}), 400

    max_results = request.args.get("max_results", 300)
    results = fetch_search_results(query, max_results=max_results)

    return jsonify({
        "query": query,
        "total_results": len(results),
        "results": results
    })

if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "False").lower() in ("1", "true", "yes")
    app.run(host=host, port=port, debug=debug)