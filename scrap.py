#scrap.py file
import praw
import csv
import re
from datetime import datetime
import pandas as pd

SEARCH_TERMS = [
    "blood required", "urgent blood", "platelets required",
    "blood donor required", "blood needed", "need blood",
    "urgent blood donor", "urgent blood requirement", "blood for surgery"
]

# ---------------- BLOOD GROUP EXTRACTION ---------------- #
def extract_blood_type(text):
    text_low = text.lower()
    # Generic case
    if "any blood group" in text_low or "any group" in text_low:
        return ["ANY"]

    # Normalize spaced +/-
    text_low = re.sub(r"\b(ab|a|b|o)\s*\+\s*", r"\1+", text_low)
    text_low = re.sub(r"\b(ab|a|b|o)\s*-\s*", r"\1-", text_low)

    # Detect global context (positive/negative)
    context_sign = None
    if "positive" in text_low or "pos" in text_low:
        context_sign = "+"
    if "negative" in text_low or "neg" in text_low:
        context_sign = "-"

    # Extract individual groups + signs
    matches = re.findall(r"\b(ab|a|b|o)(\+|\-)?\b", text_low)
    if not matches:
        return None

    results = []
    found_signs = set()

    for g, s in matches:
        g = g.upper()
        s = s if s else ""

        # Track sign appearance
        if s:
            found_signs.add(s)

        # Ignore grammatical 'a', 'b' or 'o' by medical context check
        if len(g) == 1:
            if not re.search(rf"\b{g.lower()}\s*(blood|donor|group|\+|\-|pos|neg|positive|negative|units?)",
                             text_low):
                continue

        results.append([g, s])

    # Propagate local/global sign to all detected groups
    if found_signs:
        s = list(found_signs)[0]
        results = [[g, s] for g, _ in results]
    elif context_sign:
        results = [[g, context_sign] for g, _ in results]

    # Final clean list
    final = [g + s for g, s in results]
    final = list(dict.fromkeys(final))  # unique
    return final if final else None


# ---------------- UNIT & SEVERITY EXTRACTORS ---------------- #
def extract_units(text):
    match = re.search(r"(\d+)\s*(units?|bags?)", text, re.IGNORECASE)
    return int(match.group(1)) if match else None


def extract_severity(text):
    t = text.lower()
    if any(w in t for w in ["urgent", "immediately", "asap", "critical"]):
        return "urgent"
    if any(w in t for w in ["required", "needed", "looking for"]):
        return "moderate"
    return "low"


# ---------------- SUBREDDIT LIST LOADER ---------------- #
def load_city_subs(filename="valid_subreddits.txt"):
    with open(filename, "r") as f:
        return [line.strip() for line in f.readlines() if line.strip()]


# ---------------- REDDIT SCRAPER ---------------- #
def scrape_blood_alerts():
    reddit = praw.Reddit(
        client_id="fp1W2PjSwq1nJvzEALBk4Q",
        client_secret="Sjp00rV87jeCfQznYRAJwQPMvIso5A",
        user_agent="extractingcities by u/Emotional_Leg882"
    )

    results = []
    seen_ids = set()
    city_list = load_city_subs()

    for city in city_list:
        subreddit_name = city.lower()
        region = city.capitalize()
        subreddit = reddit.subreddit(subreddit_name)

        for query in SEARCH_TERMS:
            for post in subreddit.search(query, limit=10):

                text = (post.title + " " + post.selftext).lower()
                if "blood" not in text and "platelet" not in text:
                    continue
                if post.id in seen_ids:
                    continue

                seen_ids.add(post.id)
                blood_groups = extract_blood_type(text)

                if blood_groups:
                    for bg in blood_groups:
                        results.append({
                            "title": post.title,
                            "self_text": post.selftext,
                            "blood_type": bg,
                            "units": extract_units(text),
                            "region": region,
                            "severity": extract_severity(text),
                            "date": datetime.utcfromtimestamp(post.created_utc).strftime("%Y-%m-%d %H:%M:%S"),
                            "url": f"https://reddit.com{post.permalink}"
                        })
    df=pd.DataFrame(results)
    return df
