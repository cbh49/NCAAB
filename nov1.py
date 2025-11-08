import requests
from datetime import datetime, timedelta, timezone
import os
import json

def fetch_events_and_details():
    base_url = "https://sportsbook-api2.p.rapidapi.com/"
    competition_key = "QIu9-xmut-WEPe"
    headers = {
        'x-rapidapi-host': "sportsbook-api2.p.rapidapi.com",
        'x-rapidapi-key': "a8ed549ce9mshb049aa91c2828b7p18cd9cjsn9c98863495f7"  # Replace with your actual API key
    }
    
    # Set 'startTimeFrom' to today at 12 PM UTC and 'startTimeTo' to tomorrow at 12 PM UTC
    today_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    start_time_from = f"{today_date}T05:00:00Z"
    tomorrow_date = (datetime.now(timezone.utc) + timedelta(days=1)).strftime("%Y-%m-%d")
    start_time_to = f"{tomorrow_date}T12:00:00Z"

    events_url = f"{base_url}v0/competitions/{competition_key}/events"
    querystring = {"startTimeFrom": start_time_from, "eventType": "MATCH", "startTimeTo": start_time_to}

    response = requests.get(events_url, headers=headers, params=querystring)
    matchups = []

    if response.status_code == 200:
        events_data = response.json()
        for event in events_data['events']:
            team_names = event['name'].split(' @ ')
            point_total_market = next(
                (market for market in event['markets'] if market['type'] == "POINT_TOTAL" and market['segment'] == "FULL_MATCH"),
                None
            )
            spread_market = next(
                (market for market in event['markets'] if market['type'] == "POINT_SPREAD" and market['segment'] == "FULL_MATCH"),
                None
            )
            if point_total_market:
                market_key = point_total_market['key']
                outcomes_url = f"{base_url}v0/markets/{market_key}/outcomes"
                outcomes_response = requests.get(outcomes_url, headers=headers, params={"source": "DRAFT_KINGS"})
            
            if spread_market:
                spread_key = spread_market['key']
                spread_url = f"{base_url}v0/markets/{spread_key}/outcomes"
                spread_response = requests.get(spread_url, headers=headers, params={"source": "DRAFT_KINGS"})

                if outcomes_response.status_code == 200:
                    outcomes_data = outcomes_response.json()
                    total = outcomes_data['outcomes'][0]['modifier'] if outcomes_data['outcomes'] else "Not Found"

                if spread_response.status_code == 200:
                    spread_data = spread_response.json()
                    favorite = None
                    spread = None
                    for outcome in spread_data['outcomes']:
                        modifier = outcome['modifier']
                        team_name = outcome['participant']['name']
                        if modifier < 0:
                            favorite = team_name
                            spread = modifier
                            break
                    if favorite and spread is None:
                        continue


                    matchup = {
                        "Team1": team_names[0].strip(),
                        "Team2": team_names[1].strip(),
                        "Total": total,
                        "Spread": spread,
                        "Favorite": favorite
                    }
                    matchups.append(matchup)

    count_path = 'number.txt'
    if os.path.exists(count_path):
        with open(count_path, 'r') as file:
            number_count = int(file.read())
    else:
        print("number.txt not opening")

    
    number_count +=1

    with open(count_path, 'w') as file:
        file.write(str(number_count))


    save_path = os.path.join(f"C:\\Users\\charl\\Documents\\Python_Code\\NCAAB", "all_matchups.json")
    with open(save_path, 'w') as file:
        json.dump(matchups, file, indent=4)

    print(f"Matchups data saved to {save_path}")

if __name__ == "__main__":
    fetch_events_and_details()
