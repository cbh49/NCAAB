import json

def calculate_differential(game):
    # Remove % signs and convert to float
    handle = float(game['Team1SpreadHandle'].rstrip('%'))
    bets = float(game['Team1SpreadBets'].rstrip('%'))
    
    # Calculate absolute difference
    differential = abs(handle - bets)
    
    # Add differential to game data
    game['Differential'] = int(differential)
    
    return game

# Read the JSON file
with open('publicBets.json', 'r') as file:
    data = json.load(file)

# Calculate differentials for each game
updated_data = [calculate_differential(game) for game in data]

# Sort by differential (optional)
updated_data.sort(key=lambda x: x['Differential'], reverse=True)

# Write back to JSON file
with open('publicDiff.json', 'w') as file:
    json.dump(updated_data, file, indent=4)