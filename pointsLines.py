import requests
from bs4 import BeautifulSoup
import json
import re

url = "https://www.rotowire.com/betting/college-basketball/player-props.php"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=headers)



# Convert string lines to int
def convert_float(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None

def convert_int(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None   

                

if response.status_code == 200:
    # Parse HTML Content
    soup = BeautifulSoup(response.text, 'html.parser')

    # Data
    script_tag = soup.find_all('script')
    for linesInfo in script_tag:
        if 'data' in linesInfo.text:
            data_match = re.search(r'data:\s*(\[\{.*?\}\]),', linesInfo.text, re.DOTALL) # Re for javascript scraping
            if data_match:
                data_json = json.loads(data_match.group(1))

                points_lines = []
                for item in data_json:
                    team_name = (item.get("team"))
                    opp_name = (item.get("team"))
                    opp_cleaned = item.get("opp", "").replace("@", "").strip() #Cleaning the @ symbol out of opp
                    opp_name = (opp_cleaned)
                    fanduel_line = (
                        convert_float(item.get("mgm_pts")) 
                        if item.get("fanduel_pts") is None 
                        else convert_float(item.get("fanduel_pts"))
                    )
                    fanduel_under = (
                        convert_int(item.get("mgm_ptsUnder")) 
                        if item.get("fanduel_ptsUnder") is None 
                        else convert_int(item.get("fanduel_ptsUnder"))
                    )
                    fanduel_over = (
                        convert_int(item.get("mgm_ptsOver")) 
                        if item.get("fanduel_ptsOver") is None 
                        else convert_int(item.get("fanduel_ptsOver"))
                    )
                    points_lines.append({
                        "name": item.get("name"),
                        "team": team_name,
                        "opponent": opp_name,
                        "line": fanduel_line,
                        "overOdds": fanduel_over,
                        "underOdds": fanduel_under
                    })

                with open("points_lines.json", "w") as f:
                    json.dump(points_lines, f, indent=4)
                
                print("Lines successfully saved.")
                break
else:
    print(f"Lines not found. Status Code: {response.status_code}")
