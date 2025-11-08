import json
import os

# Read the all_matchups_adjusted.json file
with open("C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\all_matchups_adjusted.json", 'r') as file:
    all_matchups = json.load(file)

# Function to safely convert to float or return None if conversion fails
def safe_float_conversion(value):
    if value is None:
        return None
    try:
        return float(value)
    except ValueError:
        return None

# Calculate "Difference" and filter out matchups without "AdjTotal", non-numeric "Total", and include team1_offense_b and team2_offense_b values
filtered_matchups = []
for matchup in all_matchups:
    if 'AdjTotal' not in matchup:
        continue  # Skip if 'AdjTotal' is missing
    total = safe_float_conversion(matchup['OriginalTotal'])
    adj_total = safe_float_conversion(matchup['AdjTotal'])
    # Attempt to retrieve and convert team1_offense_b and team2_offense_b
    team1_offense_b = safe_float_conversion(matchup.get('team1_adjusted_offense'))
    team2_offense_b = safe_float_conversion(matchup.get('team2_adjusted_offense'))
    
    if total is None or adj_total is None or team1_offense_b is None or team2_offense_b is None:
        continue  # Skip if any value is non-numeric or missing
    
    filtered_matchups.append({
        "Team1": matchup['Team1'],
        "Team2": matchup['Team2'],
        "Total": total,
        "AdjTotal": adj_total,
        "team1_offense_b": team1_offense_b,
        "team2_offense_b": team2_offense_b,
        "Difference": matchup['Differnece']
    })

# Sort the matchups by "Difference" in descending order, the rest of the code remains unchanged for saving
sorted_matchups = sorted(filtered_matchups, key=lambda x: x['Difference'] if x['Difference'] is not None else -float('inf'), reverse=True)

# Save the sorted data to adjmatchorder.json
save_path = os.path.join("C:\\Users\\charl\\Documents\\Python_Code\\NCAAB", "adjmatchorder.json")
with open(save_path, 'w') as file:
    json.dump(sorted_matchups, file, indent=4)

print(f"Matchups with adjusted totals saved to {save_path}")
