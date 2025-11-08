import pandas as pd
import requests
from bs4 import BeautifulSoup
import json

# URL of the webpage to scrape
url = 'https://www.teamrankings.com/ncaa-basketball/stat/average-1st-half-margin'

# Add headers to the request
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
}

# Fetch the page content with headers
response = requests.get(url, headers=headers)

# Ensure the request was successful
if response.status_code == 200:
    # Parse the page content with BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find all rows in the table
    rows = soup.find_all('tr')
    
    # Initialize dictionary to store team data
    team_data = []
    
    # Loop through each row and extract the team name and second value
    for row in rows:
        # Find the team name in the second <td> element with class 'text-left nowrap'
        team = row.find('td', class_='text-left nowrap')
        if team:
            team_name = team.get_text(strip=True)
            
            # Find all the <td> elements with class 'text-right'
            right_values = row.find_all('td', class_='text-right')
            
            # Ensure there are at least two right values and grab the second one (Points Allowed)
            if len(right_values) > 1:
                margin = float(right_values[0].get_text(strip=True))
                marginthree = float(right_values[1].get_text(strip=True))
                
                team_data.append({
                    "team": team_name,
                    "margin": margin,
                    "last3": marginthree
                    })
else:
    print(f'Failed to retrieve the webpage. Status code: {response.status_code}')


with open("firsthalfstats.json", "w") as f:
    json.dump(team_data, f, indent=4)
    print("Data successfully saved to firsthalfstats.json")