from PIL import Image, ImageDraw, ImageFont
import json
import requests
from io import BytesIO

# Load the JSON data
with open("publicBets.json", "r") as f:
    data = json.load(f)

with open("ncaalogo.json", "r") as f:
    nbalogos = json.load(f)

# Initialize variables to store the highest values and their corresponding teams
highest_spread_handle = {"team": None, "value": 0, "opponent": None}
highest_spread_bets = {"team": None, "value": 0, "opponent": None}
highest_total_handle = {"team": None, "value": 0, "opponent": None}
highest_total_bets = {"team": None, "value": 0, "opponent": None}

# Iterate through each matchup to find the highest values
for game in data:
    # Compare Spread Handle
    team1_spread_handle = int(game["Team1SpreadHandle"].strip('%'))
    team2_spread_handle = int(game["Team2SpreadHandle"].strip('%'))
    if team1_spread_handle > highest_spread_handle["value"]:
        highest_spread_handle = {"team": game["Team1"], "value": team1_spread_handle, "opponent": game["Team2"]}
        handle_spread = game["Team1Spread"]
    if team2_spread_handle > highest_spread_handle["value"]:
        highest_spread_handle = {"team": game["Team2"], "value": team2_spread_handle, "opponent": game["Team1"]}
        handle_spread = game["Team2Spread"]

    # Compare Spread Bets
    team1_spread_bets = int(game["Team1SpreadBets"].strip('%'))
    team2_spread_bets = int(game["Team2SpreadBets"].strip('%'))
    if team1_spread_bets > highest_spread_bets["value"]:
        highest_spread_bets = {"team": game["Team1"], "value": team1_spread_bets, "opponent": game["Team2"]}
        bets_spread = game["Team1Spread"]
    if team2_spread_bets > highest_spread_bets["value"]:
        highest_spread_bets = {"team": game["Team2"], "value": team2_spread_bets, "opponent": game["Team1"]}
        bets_spread = game["Team2Spread"]

    # Compare Total Handle
    team1_total_handle = int(game["Team1TotalHandle"].strip('%'))
    team2_total_handle = int(game["Team2TotalHandle"].strip('%'))
    if team1_total_handle > highest_total_handle["value"]:
        highest_total_handle = {"team": game["Team1"], "value": team1_total_handle, "opponent": game["Team2"]}
        totalH = game["Total"]
        totalHS = "Over " + totalH 
    if team2_total_handle > highest_total_handle["value"]:
        highest_total_handle = {"team": game["Team2"], "value": team2_total_handle, "opponent": game["Team1"]}
        totalH = game["Total"]
        totalHS = "Under " + totalH 


    # Compare Total Bets
    team1_total_bets = int(game["Team1TotalBets"].strip('%'))
    team2_total_bets = int(game["Team2TotalBets"].strip('%'))
    if team1_total_bets > highest_total_bets["value"]:
        highest_total_bets = {"team": game["Team1"], "value": team1_total_bets, "opponent": game["Team2"]}
        totalB = game["Total"]
        totalHB = "Over " + totalB
    if team2_total_bets > highest_total_bets["value"]:
        highest_total_bets = {"team": game["Team2"], "value": team2_total_bets, "opponent": game["Team1"]}
        totalB = game["Total"]
        totalHB = "Under " + totalB

# Load a base image
base_image_path = "C:/Users/charl/Documents/Python_Code/NCAAB/basePublicImg.png"
base_img = Image.open(base_image_path)
draw = ImageDraw.Draw(base_img)

# Function to draw text with a border
def draw_text_with_border(draw, position, text, font, fill, border_fill="black", border_width=2):
    x, y = position
    # Draw border by drawing the text multiple times in offset positions
    for dx in range(-border_width, border_width + 1):
        for dy in range(-border_width, border_width + 1):
            if dx != 0 or dy != 0:
                draw.text((x + dx, y + dy), text, font=font, fill=border_fill)
    draw.text((x, y), text, font=font, fill=fill)

def load_logo(team_name):
    logo_path = nbalogos.get(team_name)
    if not logo_path:
        return None
    try:
        if logo_path.startswith("http"):
            response = requests.get(logo_path)
            logo = Image.open(BytesIO(response.content))
        else:
            logo = Image.open(logo_path)
        return logo.resize((165, 165))
    except Exception as e:
        print(f"Error loading logo for {team_name}: {e}")
        return None

# Function to paste with transparency
def paste_with_transparency(base, logo, position):
    if logo.mode != "RGBA":
        logo = logo.convert("RGBA")
    alpha = logo.split()[-1]
    base.paste(logo, position, mask=alpha)

# Load and paste logos for highest spread handle
highest_team_logo_spreadH = load_logo(highest_spread_handle["team"])
opponent_team_logo_spreadH = load_logo(highest_spread_handle["opponent"])

highest_team_logo_spreadB = load_logo(highest_spread_bets["team"])
opponent_team_logo_spreadB = load_logo(highest_spread_bets["opponent"])

highest_team_logo_totalH = load_logo(highest_total_handle["team"])
opponent_team_logo_totalH = load_logo(highest_total_handle["opponent"])

highest_team_logo_totalB = load_logo(highest_total_bets["team"])
opponent_team_logo_totalB = load_logo(highest_total_bets["opponent"])

if highest_team_logo_spreadH:
    paste_with_transparency(base_img, highest_team_logo_spreadH, (240, 360))

if highest_team_logo_spreadB:
    paste_with_transparency(base_img, highest_team_logo_spreadB, (240, 610))

if highest_team_logo_totalH:
    paste_with_transparency(base_img, highest_team_logo_totalH, (275, 875))
if opponent_team_logo_totalH:
    paste_with_transparency(base_img, opponent_team_logo_totalH, (65, 875))

if highest_team_logo_totalB:
    paste_with_transparency(base_img, highest_team_logo_totalB, (275, 1135))
if opponent_team_logo_totalB:
    paste_with_transparency(base_img, opponent_team_logo_totalB, (65, 1135))

# Define font
try:
    font = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 24)
except IOError:
    font = ImageFont.load_default()

font_xxl = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 60)
font_xli = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 55)
font_xl = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 40)
font_large = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 24)  # Large font for headers
font_med = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 18)  # Medium font for subheaders
font_small = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 14)  # Small font for details
font_xs = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 12)  # Small font for details

# Add text
draw_text_with_border(draw, (135, 300), "Highest Spread Handle:", font=font_xxl, fill="white")
draw_text_with_border(draw, (440, 380), f"Line: {handle_spread}", font=font_xxl, fill="white")
draw_text_with_border(draw, (440, 440), f"{highest_spread_handle['value']}% of handle", font=font_xl, fill="white")
draw_text_with_border(draw, (440, 485), f"Opponent: {highest_spread_handle['opponent']}", font=font, fill="gray")
draw_text_with_border(draw, (170, 550), "Highest Spread Bets:", font=font_xxl, fill="white")
draw_text_with_border(draw, (440, 630), f"Line: {bets_spread}", font=font_xxl, fill="white")
draw_text_with_border(draw, (440, 690), f"{highest_spread_bets['value']}% of bets", font=font_xl, fill="white")
draw_text_with_border(draw, (440, 735), f"Opponent: {highest_spread_bets['opponent']}", font=font, fill="gray")
draw_text_with_border(draw, (150, 800), "Highest Total Handle:", font=font_xxl, fill="white")
draw_text_with_border(draw, (475, 900), f"Line: {totalHS}", font=font_xli, fill="white")
draw_text_with_border(draw, (475, 960), f"{highest_total_handle['value']}% of handle", font=font_xl, fill="white")
draw_text_with_border(draw, (170, 1060), "Highest Total Bets:", font=font_xxl, fill="white")
draw_text_with_border(draw, (475, 1160), f"Line: {totalHB}", font=font_xli, fill="white")
draw_text_with_border(draw, (475, 1220), f"{highest_total_bets['value']}% of bets", font=font_xl, fill="white")



# Save the image with the text overlay
output_path = "publicImageOutput.png"
base_img.save(output_path)
base_img.show()
print(f"Image saved as {output_path}")


