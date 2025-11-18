import requests

def restrictions():
    url = "https://data.international.gc.ca/travel-voyage/index-alpha-eng.json"
    response = requests.get(url)
    data = response.json()
    filtered = []
    countries = data["data"]

    for code, info in countries.items():
        if info.get("advisory-state", 0) >= 2:
            filtered.append(info["country-iso"])
    
    return filtered


