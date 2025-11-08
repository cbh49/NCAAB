import requests
import json
import re
from bs4 import BeautifulSoup

url = "https://www.sportsbookreview.com/betting-odds/ncaa-basketball/pointspread/1st-half/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36"
}

response = requests.get(url, headers)


if response.status_code == 200:
    matchup = []
    soup = BeautifulSoup(response.text, 'html.parser')

    table = soup.find("div", id="tbody-ncaab")
    game_rows = table.find_all("div", class_="d-flex flex-row flex-nowrap border position-relative mt-0 GameRows_eventMarketGridContainer__GuplK GameRows_neverWrap__gnQNO")
    for t in game_rows:
        try:
            teams = t.find_all("span", class_="d-flex align-items-center flex-nowrap h-100 fs-9 fw-bolder GameRows_participantBox__0WCRz")
            if len(teams) >= 2:
                team1 = teams[0].get_text(strip=True)
                team2 = teams[1].get_text(strip=True)
            else:
                continue

            spreads = t.find_all("span", class_="me-1 me-2 fs-9 undefined")
            if len(spreads) >= 2:
                team1spread = spreads[0].get_text(strip=True)
                team2spread = spreads[1].get_text(strip=True)
            
            odds = t.find_all("span", class_="fs-9 undefined")
            if len(odds) >= 2:
                team1odds = odds[0].get_text(strip=True)
                team2odds = odds[1].get_text(strip=True)

            matchup.append({
                "Team1": team1,
                "Team2": team2,
                "Team1Spread": team1spread,
                "Team2Spread": team2spread,
                "Team1Odds": team1odds,
                "Team2Odds": team2odds
            })
        
        except Exception as e:
            print(f"Error processing row: {e}")


    if matchup:
        with open("1hdata.json", "w") as f:
            json.dump(matchup, f, indent=4)
        print("Data saved to 1hdata.json brah")
    else:
        print("ahhr naahhrr, data not found or saved or sumn")