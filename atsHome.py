import requests
from bs4 import BeautifulSoup
import json


url = "https://www.teamrankings.com/ncb/trends/ats_trends/?sc=is_home"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36"
}

response = requests.get(url, headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    team_data = []

    rows = soup.find_all('tr')

    for row in rows:
        teams = row.find_all('td', class_='nowrap')
        for teamName in teams:
            team = teamName.get_text(strip=True)

            data = row.find('td', class_='text-right')
            if data:
                record = data.get_text(strip=True)
                ats = record.split('-') 
                atsHome = (int(ats[0]) / (int(ats[1]) + int(ats[0]))) * 100
                team_data.append({"Team": team, "Record": record, "atsHome": atsHome})

with open("atsHome.json", "w") as f:
    json.dump(team_data, f, indent=4)

print("Player props saved to atsHome.json")
    
                
                