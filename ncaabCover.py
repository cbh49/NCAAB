import json
import os

count_path = 'number.txt'
if os.path.exists(count_path):
    with open(count_path, 'r') as file:
            number_count = int(file.read())
else:
    print("number.txt not opening")

# Open the adjusted matchups json
with open(f'all_matchups_adjusted{number_count}.json', 'r') as file:
    data = json.load(file)

cover_results = [] # Have this to append results later

# Function to find the cover
for matchup in data:
    home_adjusted_offense = matchup["team2_adjusted_offense"]
    spread = matchup["spread"]
    if matchup["Favorite"] == matchup["Team1"]:
        favorite = matchup["team1_adjusted_offense"]
        underdog = home_adjusted_offense
    else:
        favorite = home_adjusted_offense
        underdog = matchup["team1_adjusted_offense"]
    
    
    point_differential = favorite - underdog
    spreadB = float(spread)
    positive_spread = abs(spreadB)
    # Check if the cover condition is met
    if point_differential > (positive_spread + 5):
        cover = "yes"
    elif point_differential < (positive_spread - 5):
        cover = "no"
    else:
        cover = "Close game brotha!" 

    # Getting the json data
    result = {
        "Team1": matchup["Team1"],
        "Team2": matchup["Team2"],
        "OriginalTotal": matchup["OriginalTotal"],
        "Spread": spread,
        "AdjTotal": matchup["AdjTotal"],
        "Difference": matchup["Difference"],
        "Favorite": matchup["Favorite"],
        "team1_adjusted_offense": matchup["team1_adjusted_offense"],
        "team2_adjusted_offense": home_adjusted_offense,
        "Cover": cover
    }

    cover_results.append(result)


output_path = f'C:/Users/charl/Documents/Python_Code/NCAAB/ncaabCover{number_count}.json'

with open(output_path, 'w') as outfile:
    json.dump(cover_results, outfile, indent=4)

print(f"Cover info saved!")