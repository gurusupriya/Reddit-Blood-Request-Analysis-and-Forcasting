# validate_cities.py
import praw

INPUT_FILE = "allCities.txt"
OUTPUT_FILE = "valid_subreddits.txt"

# Reddit API setup
reddit = praw.Reddit(
    client_id="fp1W2PjSwq1nJvzEALBk4Q",
        client_secret="Sjp00rV87jeCfQznYRAJwQPMvIso5A",
        user_agent="extractingcities by u/Emotional_Leg882"
)

# Function to check subreddit existence
def subreddit_exists(name):
    try:
        reddit.subreddit(name).id
        return True
    except:
        return False

# Load all cities from txt
with open(INPUT_FILE, "r") as f:
    cities = [line.strip().lower() for line in f.readlines() if line.strip()]

valid_cities = []

for city in cities:
    if subreddit_exists(city):
        valid_cities.append(city)
    else:
        print(f"INVALID: r/{city}")

# Write only valid cities into new file
with open(OUTPUT_FILE, "w") as f:
    for city in valid_cities:
        f.write(city + "\n")

print(f"\n Valid subreddits saved to: {OUTPUT_FILE}")
