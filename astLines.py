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

    # Locate the `div` with `data-prop="AST"`
    ast_table_div = soup.find("div", id="props-ast")
    
    if ast_table_div:
        # Find the next <script> tag within the AST table div
        script_tag = ast_table_div.find_next("script")

        if script_tag and 'data' in script_tag.text:
            # Extract the JavaScript `data` array
            data_match = re.search(r'data:\s*(\[\{.*?\}\]),', script_tag.text, re.DOTALL)
            
            if data_match:
                # Parse the data array into JSON
                try:
                    data_json = json.loads(data_match.group(1))

                    points_lines = []
                    for item in data_json:
                        team_name = (item.get("team"))
                        opp_cleaned = item.get("opp", "").replace("@", "").strip()  # Clean the `@` symbol
                        opp_name = (opp_cleaned)
                        fanduel_line = convert_float(item.get("mgm_ast"))
                        fanduel_under = convert_int(item.get("mgm_astUnder"))
                        fanduel_over = convert_int(item.get("mgm_astOver"))

                        points_lines.append({
                            "name": item.get("name"),
                            "team": team_name,
                            "opponent": opp_name,
                            "line": fanduel_line,
                            "overOdds": fanduel_over,
                            "underOdds": fanduel_under
                        })

                    # Save data to a JSON file
                    with open("ast_lines.json", "w") as f:
                        json.dump(points_lines, f, indent=4)

                    print("AST lines successfully saved.")
                except json.JSONDecodeError as e:
                    print(f"Error decoding JSON: {e}")
            else:
                print("No `data` array found in the AST table script.")
        else:
            print("No relevant script tag found for AST table.")
    else:
        print("AST table not found.")
else:
    print(f"Failed to fetch the webpage. Status code: {response.status_code}")
