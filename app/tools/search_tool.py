# import requests
# import json
# import os
# from urllib.parse import urlparse
# from dotenv import load_dotenv

# load_dotenv()
# SERPER_API_KEY = os.getenv("SERPER_API_KEY")

# # --- CONFIG: TRUSTED SOURCES PER SECTOR ---
# # These sites will be boosted to the top of the list if found.
# PRIORITY_DOMAINS = {
#     "real_estate": ["99acres", "magicbricks", "housing.com", "nobroker", "commonfloor"],
#     "healthcare": ["practo", "apollo", "1mg", "tatahealth", "lybrate", "maxhealthcare"],
#     "tourism": ["tripadvisor", "makemytrip", "booking.com", "goibibo", "yatra", "expedia"]
# }

# def get_source_name(url):
#     """
#     Extracts a clean source name (e.g., '99acres' from 'https://www.99acres.com/...')
#     """
#     try:
#         domain = urlparse(url).netloc
#         # Remove www. and .com/.in for cleaner reading
#         name = domain.replace("www.", "").split('.')[0]
#         return name, domain
#     except:
#         return "Website", "unknown"

# def perform_search(query: str, sector: str):
#     print(f"DEBUG: Searching Google for '{query}' in sector '{sector}'")

#     url = "https://google.serper.dev/search"
#     payload = json.dumps({
#         "q": query,
#         "gl": "in",   # India results
#         "num": 10     # Fetch more results so we can sort the best ones
#     })
#     headers = {
#         'X-API-KEY': SERPER_API_KEY,
#         'Content-Type': 'application/json'
#     }

#     try:
#         response = requests.post(url, headers=headers, data=payload)
#         data = response.json()
        
#         final_output = []
        
#         # 1. DIRECT ANSWERS (Always High Priority)
#         if "answerBox" in data:
#             box = data["answerBox"]
#             ans = box.get("answer") or box.get("snippet")
#             if ans:
#                 final_output.append(f"🧠 DIRECT ANSWER: {ans}")

#         if "places" in data:
#             for place in data["places"][:2]: # Top 2 places
#                 name = place.get("title")
#                 rating = place.get("rating", "N/A")
#                 addr = place.get("address", "")
#                 final_output.append(f"📍 PLACE: {name} ({rating}⭐) - {addr}")

#         # 2. ORGANIC RESULTS (With Re-Ranking Logic)
#         organic_results = []
        
#         if "organic" in data:
#             for item in data["organic"]:
#                 title = item.get("title", "No Title")
#                 link = item.get("link", "")
#                 snippet = item.get("snippet", "No details")
#                 source_name, full_domain = get_source_name(link)
                
#                 # Check if this result is from a "Trusted Source"
#                 is_trusted = False
#                 # Normalize sector input just in case
#                 clean_sector = sector.lower().replace(" ", "_")
                
#                 if clean_sector in PRIORITY_DOMAINS:
#                     for trusted_key in PRIORITY_DOMAINS[clean_sector]:
#                         if trusted_key in full_domain:
#                             is_trusted = True
#                             break
                
#                 result_str = f"🔗 SOURCE: {source_name} {'(⭐TRUSTED)' if is_trusted else ''} | TITLE: {title} | DETAILS: {snippet}"
                
#                 # Store as a tuple: (Priority Score, String)
#                 # Score 0 = Trusted (First), Score 1 = Normal (Last)
#                 score = 0 if is_trusted else 1
#                 organic_results.append((score, result_str))

#         # 3. SORT & SELECT
#         # Sorts by score (0 first, then 1). This puts Trusted sites at the top.
#         organic_results.sort(key=lambda x: x[0])
        
#         # Take the top 4 sorted results
#         top_picks = [res[1] for res in organic_results[:4]]
#         final_output.extend(top_picks)

#         if not final_output:
#             return "No specific data found online."

#         # Join and Return
#         result_text = "\n".join(final_output)
#         print(f"DEBUG: Sending sorted results to Vapi -> \n{result_text[:200]}...")
#         return result_text

#     except Exception as e:
#         print(f"SEARCH ERROR: {e}")
#         return "Technical error during search."

# import requests
# import json
# import os
# from urllib.parse import urlparse
# from dotenv import load_dotenv

# load_dotenv()
# SERPER_API_KEY = os.getenv("SERPER_API_KEY")

# # --- CONFIG: TRUSTED SOURCES ---
# PRIORITY_DOMAINS = {
#     "real_estate": ["99acres", "magicbricks", "housing.com", "nobroker", "commonfloor", "squareyards"],
#     "healthcare": ["practo", "apollo", "1mg", "tatahealth", "lybrate", "maxhealthcare", "fortis"],
#     "tourism": ["tripadvisor", "makemytrip", "booking.com", "goibibo", "yatra", "holidify", "thrillophilia"]
# }

# def get_source_name(url):
#     try:
#         domain = urlparse(url).netloc
#         name = domain.replace("www.", "").split('.')[0]
#         return name.upper()
#     except:
#         return "WEB"

# def perform_search(query: str, sector: str):
#     print(f"DEBUG: Searching '{query}' in '{sector}'")

#     url = "https://google.serper.dev/search"
#     payload = json.dumps({
#         "q": query,
#         "gl": "in",
#         "num": 10  # Fetch 10 results
#     })
#     headers = {
#         'X-API-KEY': SERPER_API_KEY,
#         'Content-Type': 'application/json'
#     }

#     try:
#         response = requests.post(url, headers=headers, data=payload)
#         data = response.json()
        
#         final_output = []

#         # 1. ORGANIC RESULTS (The Real Links)
#         if "organic" in data:
#             organic_results = []
#             for item in data["organic"]:
#                 title = item.get("title", "No Title")
#                 link = item.get("link", "")
#                 snippet = item.get("snippet", "No details")
#                 source_name = get_source_name(link)
                
#                 # Check priority
#                 is_trusted = False
#                 clean_sector = sector.lower().replace(" ", "_")
#                 if clean_sector in PRIORITY_DOMAINS:
#                     for trusted in PRIORITY_DOMAINS[clean_sector]:
#                         if trusted in link:
#                             is_trusted = True
#                             break
                
#                 # FORMAT: SOURCE | TITLE | DETAILS | URL
#                 # We use a special separator "||" to make parsing easier on frontend
#                 result_str = f"SOURCE: {source_name} || TITLE: {title} || DETAILS: {snippet} || URL: {link}"
                
#                 # Sort: Trusted first
#                 score = 0 if is_trusted else 1
#                 organic_results.append((score, result_str))

#             # Sort and take top 8 (User requested more than 4)
#             organic_results.sort(key=lambda x: x[0])
#             top_picks = [res[1] for res in organic_results[:8]]
#             final_output.extend(top_picks)

#         if not final_output:
#             return "No data found."

#         return "\n".join(final_output)

#     except Exception as e:
#         print(f"SEARCH ERROR: {e}")
#         return "Technical error."

# import requests
# import json
# import os
# from urllib.parse import urlparse
# from dotenv import load_dotenv

# load_dotenv()
# SERPER_API_KEY = os.getenv("SERPER_API_KEY")

# PRIORITY_DOMAINS = {
#     "real_estate": ["99acres", "magicbricks", "housing.com", "nobroker", "commonfloor", "squareyards"],
#     "healthcare": ["practo", "apollo", "1mg", "tatahealth", "lybrate", "maxhealthcare", "fortis"],
#     "tourism": ["tripadvisor", "makemytrip", "booking.com", "goibibo", "yatra", "holidify", "thrillophilia"]
# }

# def get_source_name(url):
#     try:
#         domain = urlparse(url).netloc
#         name = domain.replace("www.", "").split('.')[0]
#         return name.upper()
#     except:
#         return "WEB"

# def perform_search(query: str, sector: str):
#     print(f"DEBUG: Searching '{query}' in '{sector}'")

#     url = "https://google.serper.dev/search"
#     payload = json.dumps({ "q": query, "gl": "in", "num": 10 })
#     headers = { 'X-API-KEY': SERPER_API_KEY, 'Content-Type': 'application/json' }

#     try:
#         response = requests.post(url, headers=headers, data=payload)
#         data = response.json()
        
#         final_output = []
#         organic_results = []

#         if "organic" in data:
#             for item in data["organic"]:
#                 title = item.get("title", "No Title")
#                 link = item.get("link", "")
#                 snippet = item.get("snippet", "No details")
#                 source_name = get_source_name(link)
                
#                 # Check priority
#                 is_trusted = False
#                 clean_sector = sector.lower().replace(" ", "_")
#                 if clean_sector in PRIORITY_DOMAINS:
#                     for trusted in PRIORITY_DOMAINS[clean_sector]:
#                         if trusted in link:
#                             is_trusted = True
#                             break
                
#                 # Store tuple for sorting
#                 organic_results.append({
#                     "score": 0 if is_trusted else 1,
#                     "source": source_name,
#                     "title": title,
#                     "snippet": snippet,
#                     "link": link
#                 })

#             # Sort: Trusted first
#             organic_results.sort(key=lambda x: x["score"])

#             # --- SECTION 1: QUICK LINKS (Top 6) ---
#             # Format: "QUICK: <Title> || <URL>"
#             for res in organic_results[:6]:
#                 # Clean title for quick list (remove " | Website Name" etc if possible, but keep simple for now)
#                 short_title = res['title'].split('|')[0].split('-')[0].strip()
#                 final_output.append(f"QUICK: {short_title} || {res['link']}")

#             # --- SECTION 2: DETAILED CARDS (Top 8) ---
#             # Format: "SOURCE: ... || TITLE: ... || DETAILS: ... || URL: ..."
#             for res in organic_results[:8]:
#                 result_str = f"SOURCE: {res['source']} || TITLE: {res['title']} || DETAILS: {res['snippet']} || URL: {res['link']}"
#                 final_output.append(result_str)

#         if not final_output:
#             return "No data found."

#         return "\n".join(final_output)

#     except Exception as e:
#         print(f"SEARCH ERROR: {e}")
#         return "Technical error."

import requests
import json
import os
from urllib.parse import urlparse, quote
from dotenv import load_dotenv

load_dotenv()
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

PRIORITY_DOMAINS = {
    "real_estate": ["99acres", "magicbricks", "housing.com", "nobroker", "commonfloor"],
    "healthcare": ["practo", "apollo", "1mg", "tatahealth", "lybrate", "maxhealthcare"],
    "tourism": ["tripadvisor", "makemytrip", "booking.com", "goibibo", "yatra"]
}

def get_source_name(url):
    try:
        domain = urlparse(url).netloc
        name = domain.replace("www.", "").split('.')[0]
        return name.upper()
    except:
        return "WEB"

def perform_search(query: str, sector: str):
    print(f"DEBUG: Searching '{query}' in '{sector}'")

    url = "https://google.serper.dev/search"
    payload = json.dumps({ "q": query, "gl": "in", "num": 10 })
    headers = { 'X-API-KEY': SERPER_API_KEY, 'Content-Type': 'application/json' }

    try:
        response = requests.post(url, headers=headers, data=payload)
        data = response.json()
        
        final_output = []

        # --- SECTION 1: THE NAMED LIST (1. A, 2. B, 3. C) ---
        # We prioritize "Places" (Google Maps entities) to get specific names.
        if "places" in data and len(data["places"]) > 0:
            for place in data["places"][:6]: # Top 6 specific places
                name = place.get("title", "Unknown")
                # Create a Google Search link for this specific place since Serper doesn't always give the site
                link = f"https://www.google.com/search?q={quote(name + ' ' + query)}"
                rating = place.get("rating", "")
                rating_str = f"({rating}⭐)" if rating else ""
                
                final_output.append(f"LIST_ITEM: {name} {rating_str} || {link}")
        
        # Fallback: If no places found, use the Top 5 Organic Titles as the list
        elif "organic" in data:
            for item in data["organic"][:5]:
                title = item.get("title", "").split('|')[0] # Clean title
                link = item.get("link", "")
                final_output.append(f"LIST_ITEM: {title} || {link}")

        # --- SECTION 2: DETAILED CARDS (The 8 Tabs) ---
        if "organic" in data:
            organic_results = []
            for item in data["organic"]:
                title = item.get("title", "No Title")
                link = item.get("link", "")
                snippet = item.get("snippet", "No details")
                source_name = get_source_name(link)
                
                # Check priority
                is_trusted = False
                clean_sector = sector.lower().replace(" ", "_")
                if clean_sector in PRIORITY_DOMAINS:
                    for trusted in PRIORITY_DOMAINS[clean_sector]:
                        if trusted in link:
                            is_trusted = True
                            break
                
                organic_results.append({
                    "score": 0 if is_trusted else 1,
                    "source": source_name,
                    "title": title,
                    "snippet": snippet,
                    "link": link
                })

            # Sort and take Top 8
            organic_results.sort(key=lambda x: x["score"])
            for res in organic_results[:8]:
                final_output.append(f"SOURCE: {res['source']} || TITLE: {res['title']} || DETAILS: {res['snippet']} || URL: {res['link']}")

        if not final_output:
            return "No data found."

        return "\n".join(final_output)

    except Exception as e:
        print(f"SEARCH ERROR: {e}")
        return "Technical error."