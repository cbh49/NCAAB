import json

# Load the JSON data
with open("publicBets.json", "r") as f:
    matchups = json.load(f)

# Initialize list to store filtered matchups
yourBetsSquire = []

# Process each matchup
for matchup in matchups:
    # Convert percentages from string to integer (remove '%' and convert)
    team1SpreadHandle = int(matchup["Team1SpreadHandle"].strip('%'))
    team1SpreadPublic = int(matchup["Team1SpreadBets"].strip('%'))
    team2SpreadHandle = int(matchup["Team2SpreadHandle"].strip('%'))
    team2SpreadPublic = int(matchup["Team2SpreadBets"].strip('%'))
    OverHandle = int(matchup["Team1TotalHandle"].strip('%'))
    OverBets = int(matchup["Team1TotalBets"].strip('%'))
    UnderHandle = int(matchup["Team2TotalHandle"].strip('%'))
    UnderBets = int(matchup["Team2TotalBets"].strip('%'))

    # Check for large differences
    if (team1SpreadHandle - team1SpreadPublic) >= 30:
        yourBetsSquire.append({
            "Team": matchup["Team1"],
            "Spread": matchup["Team1Spread"],
            "Difference": team1SpreadHandle - team1SpreadPublic
        })
    elif (team2SpreadHandle - team2SpreadPublic) >= 30:
        yourBetsSquire.append({
            "Team": matchup["Team2"],
            "Spread": matchup["Team2Spread"],
            "Difference": team2SpreadHandle - team2SpreadPublic
        })
    elif (OverHandle - OverBets) >= 30:
        yourBetsSquire.append({
            "Teams": [matchup["Team1"], matchup["Team2"]],
            "Over": matchup["Total"],
            "Difference": OverHandle - OverBets
        })
    elif (UnderHandle - UnderBets) >= 30:
        yourBetsSquire.append({
            "Teams": [matchup["Team1"], matchup["Team2"]],
            "Under": matchup["Total"],
            "Difference": UnderHandle - UnderBets
        })
    elif team1SpreadHandle >= 50 and team1SpreadPublic <= 45:
        yourBetsSquire.append({
            "Team": matchup["Team1"],
            "Spread": matchup["Team1Spread"],
            "Difference": team1SpreadHandle - team1SpreadPublic,
            "Handle number": team1SpreadHandle,
            "Public Bets number": team1SpreadPublic
        })
    elif team2SpreadHandle >= 50 and team2SpreadPublic <= 45:
        yourBetsSquire.append({
            "Team": matchup["Team2"],
            "Spread": matchup["Team2Spread"],
            "Difference": team2SpreadHandle - team2SpreadPublic,
            "Handle number": team2SpreadHandle,
            "Public Bets number": team2SpreadPublic
        })
    elif OverHandle >= 50 and OverBets <= 45:
        yourBetsSquire.append({
            "Teams": [matchup["Team1"], matchup["Team2"]],
            "Over": matchup["Total"],
            "Difference": OverHandle - OverBets,
            "Handle number": OverHandle,
            "Public Bets number": OverBets
        })
    elif UnderHandle >= 50 and UnderBets <= 45:
        yourBetsSquire.append({
            "Teams": [matchup["Team1"], matchup["Team2"]],
            "Under": matchup["Total"],
            "Difference": UnderHandle - UnderBets,
            "Handle number": UnderHandle,
            "Public Bets number": UnderBets
        })

# Save results to a JSON file
yourBetsSquire.sort(key=lambda x: x["Difference"], reverse=True)

# Save results to a JSON file
with open("yourBetsSquire.json", "w") as f:
    json.dump(yourBetsSquire, f, indent=4)

print("Player props saved to yourBetsSquire.json")
