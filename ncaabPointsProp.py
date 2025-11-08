import json

# Load JSON files
with open("points_lines.json", "r") as f:
    points_lines = json.load(f)

with open("playerStats.json", "r") as f:
    player_stats = json.load(f)


# Prepare the output data
player_props = []


# Process each player in points_lines
for line in points_lines:
    name = line["name"]
    line_value = line["line"]
    opponent = line["opponent"]

    # Skip if line_value is null
    if line_value is None:
        continue

    # Find matching player in playerStats
    matching_player = next((player for player in player_stats if player["name"] == name), None)
    if not matching_player:
        continue

    position = matching_player["position"].lower()
    points = matching_player["pts"]
    overOdds = line["overOdds"]
    underOdds = line["underOdds"]

    # Check if 4 or more points are greater/less than the line
    over_count = sum(1 for p in points if p > line_value)
    under_count = sum(1 for p in points if p < line_value)

    over_under = None
    hit_rate = None
    if over_count >= 4:
        over_under = "over"
        hitRate = f"{over_count}/5"
    elif under_count >= 4:
        over_under = "under"
        hitRate = f"{under_count}/5"
    else:
        continue  # Skip if neither condition is met


    if over_under == "over":
        # Player exceeds line against poor defense
        player_props.append({
            "name": name,
            "team": matching_player["team"],
            "position": position.upper(),
            "opponent": opponent,
            "points": points,
            "line": line_value,
            "overUnder": "over",
            "hitRate": hitRate,
            "odds": overOdds,
        })
    elif over_under == "under":
        # Player underperforms line against strong defense
        player_props.append({
            "name": name,
            "team": matching_player["team"],
            "position": position.upper(),
            "opponent": opponent,
            "points": points,
            "line": line_value,
            "overUnder": "under",
            "hitRate": hitRate,
            "odds": underOdds,
        })

# Save results to playerProps.json
with open("playerProps.json", "w") as f:
    json.dump(player_props, f, indent=4)

print("Player props saved to playerProps.json")
