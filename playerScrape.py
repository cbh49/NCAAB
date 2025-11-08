import json
import requests
from bs4 import BeautifulSoup

# Load player data
with open("ncaabplayers.json", "r") as f:
    player_data = json.load(f)

# Stats variable
player_stats = []

# Function to scrape stats
def scrape_player_stats(player_name, team, position, url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36"
        }

        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            print(f"Failed to fetch data for {player_name}")
            return None
        
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all tables
        tables = soup.find_all("div", class_="TableBaseWrapper")

        stats = {"pts": [], "rebs": [], "asts": []}
        total_games_collected = 0  # Track total collected games

        for table in tables:
            if total_games_collected >= 5:
                break  # Stop once we reach 5 games

            title_tag = table.find("h4", class_="TableBase-title")
            if not title_tag:
                continue
            
            title = title_tag.get_text(strip=True)

            # Find table rows
            rows = table.find_all("tr", class_="TableBase-bodyTr")

            # Determine column indices
            if "Post-Season Game Log" in title:
                pts_idx, rebs_idx, asts_idx = 4, 5, 6  # Post-Season positions
            elif "Regular Season Game Log" in title:
                pts_idx, rebs_idx, asts_idx = 5, 6, 7  # Regular Season positions
            else:
                continue

            # Extract stats, but only until we reach 5 total games
            for row in rows:
                if total_games_collected >= 5:
                    break  # Stop if we have enough games

                cells = row.find_all("td", class_="TableBase-bodyTd")
                if len(cells) > max(pts_idx, rebs_idx, asts_idx):
                    try:
                        stats["pts"].append(int(cells[pts_idx].get_text(strip=True)))
                        stats["rebs"].append(int(cells[rebs_idx].get_text(strip=True)))
                        stats["asts"].append(int(cells[asts_idx].get_text(strip=True)))
                        total_games_collected += 1  # Increase count
                    except ValueError:
                        continue  # Skip row if conversion fails

        return stats
    except Exception as e:
        print(f"Error scraping {player_name}: {e}")
        return None
    
# Process each player
for player_name, details in player_data.items():
    team = details[0]
    position = details[1]
    url = details[2]

    # Scrape stats from url
    stats = scrape_player_stats(player_name, team, position, url)
    if stats:
        player_stats.append({
            "name": player_name,
            "team": team,
            "position": position,
            "pts": stats["pts"],
            "rebs": stats["rebs"],
            "asts": stats["asts"]
        })

# Save results
with open("playerStats.json", "w") as f:
    json.dump(player_stats, f, indent=4)

print("Player stats saved.")
