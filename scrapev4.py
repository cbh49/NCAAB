import requests
from selenium import webdriver
import time
import os
from bs4 import BeautifulSoup
import json


# Headers for the request
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:105.0) Gecko/20100101 Firefox/105.0',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1'
}

def scrape_recent_games(url, headers):
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        table = soup.find('table')
        if not table:
            return None, None
        rows = table.find_all('tr')[1:]  # Exclude header row
        if not rows:
            return None, None

        recent_games = rows[-7:]  # Get the 7 most recent games
        offense_values = []
        defense_values = []

        for game in recent_games:
            columns = game.find_all('td')
            if columns and len(columns) > 2:
                scores_text = columns[2].get_text().strip()
                # Check if scores_text contains both result and score parts
                parts = scores_text.split(' ')
                if len(parts) > 1:  # Ensure there's at least a result and a score
                    result_indicator, scores_text = parts[0], parts[1]
                    scores_text = scores_text.split('/')[0]  # Remove OT indicators if present

                    try:
                        home_score, away_score = map(int, scores_text.split('-'))
                        if result_indicator == 'W':
                            offense_values.append(max(home_score, away_score))
                            defense_values.append(min(home_score, away_score))
                        elif result_indicator == 'L':
                            offense_values.append(min(home_score, away_score))
                            defense_values.append(max(home_score, away_score))
                    except ValueError as e:
                        print(f"Error parsing scores for game: {scores_text} - {e}")
                else:
                    print(f"Skipping game with invalid score format: {scores_text}")

        if offense_values and defense_values:
            average_offense = sum(offense_values) / len(offense_values)
            average_defense = sum(defense_values) / len(defense_values)
            
            # Validate if these are valid numeric values and convert to float
            average_offense = float(average_offense)
            average_defense = float(average_defense)
            
            return average_offense, average_defense
        else:
            return None, None
    else:
        return None, None


# Define the function to adjust offense based on defense value
def adjust_offense(average_defense, average_offense):
    ppg_compare = []
    if average_defense <= 68:
        ppg_compare.append("Tier 9 PPG")
        return average_offense * 0.92, ppg_compare
    elif average_defense <= 70:
        ppg_compare.append("Tier 8 PPG")
        return average_offense * 0.94, ppg_compare
    elif average_defense <= 71.5:
        ppg_compare.append("Tier 7 PPG")
        return average_offense * 0.96, ppg_compare
    elif average_defense <= 72.5:
        ppg_compare.append("Tier 6 PPG")
        return average_offense * 0.98, ppg_compare
    elif average_defense <= 74:
        ppg_compare.append("Tier 5 PPG")
        return average_offense * 1.0, ppg_compare
    elif average_defense <= 75.5:
        ppg_compare.append("Tier 4 PPG")
        return average_offense * 1.01, ppg_compare
    elif average_defense <= 77:
        ppg_compare.append("Tier 3 PPG")
        return average_offense * 1.02, ppg_compare
    elif average_defense <= 78.5:
        ppg_compare.append("Tier 2 PPG")
        return average_offense * 1.03, ppg_compare
    elif average_defense > 78.5:
        ppg_compare.append("Tier 1 PPG")
        return average_offense * 1.04, ppg_compare

# Define the function to further adjust offense based on team's tempo
def adjust_offense_tempo(tempo, average_offense):
    tempo_compare = []
    if tempo <= 66:
        tempo_compare.append("Tier 9 Tempo")
        return average_offense * 0.92, tempo_compare
    elif tempo <= 67:
        tempo_compare.append("Tier 8 Tempo")
        return average_offense * 0.94, tempo_compare
    elif tempo <= 68:
        tempo_compare.append("Tier 7 Tempo")
        return average_offense * 0.96, tempo_compare
    elif tempo <= 69:
        tempo_compare.append("Tier 6 Tempo")
        return average_offense * 0.98, tempo_compare
    elif tempo <= 70:
        tempo_compare.append("Tier 5 Tempo")
        return average_offense * 1.0, tempo_compare
    elif tempo <= 70.5:
        tempo_compare.append("Tier 4 Tempo")
        return average_offense * 1.01, tempo_compare
    elif tempo <= 71:
        tempo_compare.append("Tier 3 Tempo")
        return average_offense * 1.02, tempo_compare
    elif tempo <= 72:
        tempo_compare.append("Tier 2 Tempo")
        return average_offense * 1.03, tempo_compare
    elif tempo > 72:
        tempo_compare.append("Tier 1 Tempo")
        return average_offense * 1.04, tempo_compare

def advanced_stats(average_offense, advanced_offense, advanced_defense):
    total_advanced = advanced_offense + advanced_defense
    advanced_compare = []
    if total_advanced > 218:
        advanced_compare.append("Tier 1 Kenpom analytics")
        return average_offense * 1.05, advanced_compare
    elif total_advanced > 216:
        advanced_compare.append("Tier 2 Kenpom analytics")
        return average_offense * 1.04, advanced_compare
    elif total_advanced > 214:
        advanced_compare.append("Tier 3 Kenpom analytics")
        return average_offense * 1.03, advanced_compare
    elif total_advanced > 212:
        advanced_compare.append("Tier 4 Kenpom analytics")
        return average_offense * 1.02, advanced_compare
    elif total_advanced > 210:
        advanced_compare.append("Tier 5 Kenpom analytics")
        return average_offense * 1.01, advanced_compare
    elif total_advanced > 208:
        advanced_compare.append("Tier 6 Kenpom analytics")
        return average_offense * 1.0, advanced_compare
    elif total_advanced > 206:
        advanced_compare.append("Tier 7 Kenpom analytics")
        return average_offense * 0.98, advanced_compare
    elif total_advanced > 204:
        advanced_compare.append("Tier 8 Kenpom analytics")
        return average_offense * 0.96, advanced_compare
    elif total_advanced > 202:
        advanced_compare.append("Tier 9 Kenpom analytics")
        return average_offense * 0.94, advanced_compare
    elif total_advanced > 200:
        advanced_compare.append("Tier 10 Kenpom analytics")
        return average_offense * 0.92, advanced_compare
    else:
        advanced_compare.append("Tier 11 Kenpom analytics")
        return average_offense * 0.90, advanced_compare
    

# Function to analyze luck 
def luck_modify(average_offense, luck):
    luck_compare = []
    if luck > .145:
        luck_compare.append("Tier 11 Luck")
        return average_offense * 0.975, luck_compare
    elif luck > 0.085:
        luck_compare.append("Tier 10 Luck")
        return average_offense * 0.980, luck_compare
    elif luck > 0.05:
        luck_compare.append("Tier 9 Luck")
        return average_offense * 0.985, luck_compare
    elif luck > 0.02:
        luck_compare.append("Tier 8 Luck")
        return average_offense * 0.99, luck_compare
    elif luck > 0.0:
        luck_compare.append("Tier 7 Luck")
        return average_offense * 0.995, luck_compare
    elif luck > -0.015:
        luck_compare.append("Tier 6 Luck")
        return average_offense * 1.0, luck_compare
    elif luck > -0.045:
        luck_compare.append("Tier 5 Luck")
        return average_offense * 1.005, luck_compare
    elif luck > -0.09:
        luck_compare.append("Tier 4 Luck")
        return average_offense * 1.01, luck_compare
    elif luck > -0.125:
        luck_compare.append("Tier 3 Luck")
        return average_offense * 1.015, luck_compare
    elif luck > -.25:
        luck_compare.append("Tier 2 Luck")
        return average_offense * 1.02, luck_compare
    else:
        luck_compare.append("Tier 1 Luck")
        return average_offense * 1.025, luck_compare
    

    # Function to analyze Strength of schedule
def sos_modify(average_offense, sos):
    sos_compare = []
    if sos > 12.5:
        sos_compare.append("Tier 1 SOS")
        return average_offense * 1.05, sos_compare
    elif sos > 8.5:
        sos_compare.append("Tier 2 SOS")
        return average_offense * 1.04, sos_compare
    elif sos > 5.5:
        sos_compare.append("Tier 3 SOS")
        return average_offense * 1.03, sos_compare
    elif sos > 3.35:
        sos_compare.append("Tier 4 SOS")
        return average_offense * 1.02, sos_compare
    elif sos > 1.1:
        sos_compare.append("Tier 5 SOS")
        return average_offense * 1.01, sos_compare
    elif sos > -1.0:
        sos_compare.append("Tier 6 SOS")
        return average_offense * 1.0, sos_compare
    elif sos > -3.5:
        sos_compare.append("Tier 7 SOS")
        return average_offense * 0.99, sos_compare
    elif sos > -5.85:
        sos_compare.append("Tier 8 SOS")
        return average_offense * 0.98, sos_compare
    elif sos > -8.15:
        sos_compare.append("Tier 9 SOS")
        return average_offense * 0.97, sos_compare
    elif sos > -12.00:
        sos_compare.append("Tier 10 SOS")
        return average_offense * 0.96, sos_compare
    else:
        sos_compare.append("Tier 11 SOS")
        return average_offense * 0.95, sos_compare
    

# Function to get tempo from KenPom
def get_tempo(team_name):
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')  # Headless mode
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36')
    
    driver = webdriver.Chrome(options=options)
    driver.get('https://kenpom.com/')
    time.sleep(0.2)  # Allow time for JavaScript to load

    soup = BeautifulSoup(driver.page_source, 'html.parser')
    driver.quit()

    # Find the team row based on the name
    team_row = soup.find('a', string=team_name)
    if team_row:
        stats_row = team_row.find_parent('tr')
        if stats_row:
            tds = stats_row.find_all('td')
            try:
                # Extract and convert the required stats
                advanced_offense = float(tds[5].text.strip())  
                advanced_defense = float(tds[7].text.strip()) 
                tempo = float(tds[9].text.strip()) 
                luck = float(tds[11].text.strip()) 
                sos = float(tds[13].text.strip()) 
                
                return tempo, advanced_defense, advanced_offense, luck, sos
            except (ValueError, IndexError) as e:
                print(f"Error extracting stats for team: {team_name}, error: {e}")
                return None  
    return None 

# Load the team URLs and matchups from JSON files
with open('teams_urls.json', 'r') as file:
    teams_urls = json.load(file)

def normalize_team_name(team_name):
    if team_name.endswith(" ST"):
        team_name = team_name.replace(" ST", " State")
    elif team_name.startswith("E "):
        team_name = team_name.replace("E ", "Eastern ")
    elif team_name.startswith("N "):
        team_name = team_name.replace("N ", "Northern ")
    elif team_name.startswith("W "):
        team_name = team_name.replace("W ", "Western ")
    elif team_name.startswith("S "):
        team_name = team_name.replace("S ", "Southern ")
    elif team_name.startswith("FL "):
        team_name = team_name.replace("FL ", "Florida ")
    return team_name.lower()


teams_urls = {normalize_team_name(k): v for k, v in teams_urls.items()}

with open("publicBets.json", 'r') as file:
    all_matchups = json.load(file)

kenpom_name_map = {
    'brigham young': 'BYU',
    'mississippi': 'Mississippi',
    'southern california': 'USC',
    'texas christian': 'TCU',
    'central florida': 'UCF',
    'nevada las vegas': 'UNLV',
    'louisiana state': 'LSU',
    'saint marys': "Saint Mary's",
    'miami fl': 'Miami FL',
    'pennsylvania': 'Penn',
    'southern methodist': 'SMU',
    'texas a&m': 'Texas A&M',
}

adjusted_matchups = []

for matchup in all_matchups:
    # Normalize team names before processing
    normalized_team1 = normalize_team_name(matchup['Team1'])
    normalized_team2 = normalize_team_name(matchup['Team2'])

    # Prepare KenPom-compatible names
    team1_for_kenpom = normalized_team1.replace('state', 'st.')
    team2_for_kenpom = normalized_team2.replace('state', 'st.')

    kenpom_team1_name = kenpom_name_map.get(team1_for_kenpom, team1_for_kenpom.title())
    kenpom_team2_name = kenpom_name_map.get(team2_for_kenpom, team2_for_kenpom.title())

    # Retrieve URLs based on the normalized team names
    team1_url = teams_urls.get(normalized_team1)
    team2_url = teams_urls.get(normalized_team2)

    if not team1_url or not team2_url:
        print(f"URL data not found for matchup: {matchup['Team1']} vs {matchup['Team2']}")
        continue
    
    # Scrape recent game stats
    team1_average_offense, team1_average_defense = scrape_recent_games(team1_url, headers)
    team2_average_offense, team2_average_defense = scrape_recent_games(team2_url, headers)
    
    # Skip the matchup if scraping failed to return valid offense and defense averages
    if team1_average_offense is None or team1_average_defense is None or team2_average_offense is None or team2_average_defense is None:
        print(f"Data not found for teams: {matchup['Team1']} vs {matchup['Team2']}")
        continue

    team1_tempo_data = get_tempo(kenpom_team1_name)
    team2_tempo_data = get_tempo(kenpom_team2_name)

    # Check if any of the data is None and skip the matchup if so
    if team1_tempo_data is None or team2_tempo_data is None:
        print(f"Error: Kenpom data not found for this matchup: {matchup['Team1']} vs {matchup['Team2']}")
        continue  # Skip this matchup and move to the next

    # Unpack only if the data is not None
    team1_tempo, team1_advanced_defense, team1_advanced_offense, team1_luck, team1_sos = team1_tempo_data
    team2_tempo, team2_advanced_defense, team2_advanced_offense, team2_luck, team2_sos = team2_tempo_data

    # Skip the matchup if tempo data is missing
    if team1_tempo is None or team2_tempo is None:
        print(f"Tempo data not found for matchup: {matchup['Team1']} vs {matchup['Team2']}")
        continue
    
    # Calculate the adjusted offenses using the fetched tempo and average defense values
    team1_adjusted_offense, ppg_compare1 = adjust_offense(team2_average_defense, team1_average_offense)
    team1_adjusted_offense, tempo_compare1 = adjust_offense_tempo(team2_tempo, team1_adjusted_offense)

    team2_adjusted_offense, ppg_compare2 = adjust_offense(team1_average_defense, team2_average_offense)
    team2_adjusted_offense, tempo_compare2 = adjust_offense_tempo(team1_tempo, team2_adjusted_offense)

    # Now apply advanced_stats to modify the adjusted offense
    team1_adjusted_offense1, advanced_compare1 = advanced_stats(team1_adjusted_offense, team1_advanced_offense, team2_advanced_defense)
    team2_adjusted_offense1, advanced_compare2 = advanced_stats(team2_adjusted_offense, team2_advanced_offense, team1_advanced_defense)

    # Calling function to adjust for luck
    team1_adjusted_offense2, luck_compare1 = luck_modify(team1_adjusted_offense1, team1_luck)
    team2_adjusted_offense2, luck_compare2 = luck_modify(team2_adjusted_offense1, team2_luck)

    team1_adjusted_offense3, sos_compare1 = sos_modify(team1_adjusted_offense2, team1_sos)
    team2_adjusted_offense3, sos_compare2 = sos_modify(team2_adjusted_offense2, team2_sos)

    original_total_str = matchup.get('Total', '0')  # Default to '0' if not found
    try:
        original_total = float(original_total_str)  # Convert to float if it's a number
    except ValueError:
        continue #  Skip if it's "Not Found"
    
    adj_total = team1_adjusted_offense3 + team2_adjusted_offense3 if team1_adjusted_offense3 and team2_adjusted_offense3 else None
    difference = adj_total - original_total if original_total is not None and adj_total is not None else None\
    
    team1Spread = matchup['Team1Spread'].replace('+', '')
    if float(team1Spread ) < 0:
        favorite = matchup['Team1']
        spread = matchup['Team1Spread']
    else:
        favorite = matchup['Team2']
        spread = matchup['Team2Spread']

    adjusted_matchup = {
        'Team1': matchup['Team1'],
        'Team2': matchup['Team2'],
        'OriginalTotal': original_total,
        'spread': spread,
        'AdjTotal': adj_total,
        'Difference': difference,
        'Favorite': favorite,
        'team1_adjusted_offense': team1_adjusted_offense3,
        'team2_adjusted_offense': team2_adjusted_offense3,
        f"Comparisons {'Team1'}": [ppg_compare1, tempo_compare1, advanced_compare1, luck_compare1, sos_compare1],
        f"Comparisons {'Team2'}": [ppg_compare2, tempo_compare2, advanced_compare2, luck_compare2, sos_compare2]
    }
    
    # Append the adjusted matchup to the list
    adjusted_matchups.append(adjusted_matchup)

    # Sort the list by 'Difference' in descending order (highest difference first)
    adjusted_matchups.sort(key=lambda x: x['Difference'] if x['Difference'] is not None else float('-inf'), reverse=True)

count_path = 'number.txt'
if os.path.exists(count_path):
    with open(count_path, 'r') as file:
            number_count = int(file.read())
else:
    print("number.txt not opening")

    
number_count +=1

with open(count_path, 'w') as file:
    file.write(str(number_count))

with open(f"all_matchups_adjusted{number_count}.json", 'w') as file:
    json.dump(adjusted_matchups, file, indent=4)
