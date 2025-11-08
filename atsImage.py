from PIL import Image, ImageDraw, ImageFont
import json
import requests
from io import BytesIO

# Paths
image_path = "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\baseAtsimage.png"
output_path = "C:\\Users\\charl\\Documents\\Python_Code\\NCAAB\\outputAtsimg.png"

# Load JSON files
with open("atsHome.json", "r") as f:
    homeAts = json.load(f)

with open("atsAway.json", "r") as f:
    awayAts = json.load(f)

with open("publicBets.json", "r") as f:
    matchups = json.load(f)

with open("ncaalogo.json", "r") as f:
    ncaalogos = json.load(f)

# Create dictionaries for quick ATS lookups
home_ats_match = {entry["Team"]: entry for entry in homeAts}
away_ats_match = {entry["Team"]: entry for entry in awayAts}

# Functions
def load_logo(team):
    logo_path = ncaalogos.get(team)
    if not logo_path:
        return None  # If no logo is found, return None
    try:
        if logo_path.startswith("http"):  # If the logo is a URL, fetch it
            response = requests.get(logo_path)
            logo = Image.open(BytesIO(response.content))
        else:  # Otherwise, load it from a local file
            logo = Image.open(logo_path)
        return logo.resize((170, 170))  # Resize logo for consistent display
    except Exception as e:
        print(f"Error loading logo for {team}: {e}")
        return None

def make_transparent(logo):
    logo = logo.convert("RGBA")
    datas = logo.getdata()
    new_data = []
    for item in datas:
        if item[:3] == (128, 128, 128):  # Replace gray with transparency
            new_data.append((255, 255, 255, 0))
        else:
            new_data.append(item)
    logo.putdata(new_data)
    return logo

def draw_text_with_border(draw, position, text, font, fill, border_fill="black", border_width=2):
    x, y = position
    # Draw border by drawing the text multiple times in offset positions
    for dx in range(-border_width, border_width + 1):
        for dy in range(-border_width, border_width + 1):
            if dx != 0 or dy != 0:  # Skip the center position
                draw.text((x + dx, y + dy), text, font=font, fill=border_fill)
    # Draw the main text on top
    draw.text((x, y), text, font=font, fill=fill)
    

    

# Process matchups
atsFinds = []
for matchup in matchups:
    awayTeam = matchup["Team1"]
    homeTeam = matchup["Team2"]

    # Get the full records for each team
    away_ats = away_ats_match.get(awayTeam)
    home_ats = home_ats_match.get(homeTeam)

    # Ensure both teams have data before proceeding
    if home_ats and away_ats:
        # Extract specific values
        home_ats_value = home_ats.get("atsHome", 0)
        away_ats_value = away_ats.get("atsAway", 0)

        # Compare the ATS values and build the list of matchups
        if home_ats_value > 50 and away_ats_value < 50:
            atsFinds.append({
                "awayTeam": awayTeam,
                "awayRecord": away_ats["Record"],
                "homeTeam": homeTeam,
                "homeRecord": home_ats["Record"],
                "homeAtsValue": home_ats_value,  # Store the ATS values
                "awayAtsValue": away_ats_value,
                "awaySpread": matchup["Team1Spread"],
                "homeSpread": matchup["Team2Spread"]
            })
        elif away_ats_value > 50 and home_ats_value < 50:
            atsFinds.append({
                "awayTeam": awayTeam,
                "awayRecord": away_ats["Record"],
                "homeTeam": homeTeam,
                "homeRecord": home_ats["Record"],
                "homeAtsValue": home_ats_value,  # Store the ATS values
                "awayAtsValue": away_ats_value,
                "awaySpread": matchup["Team1Spread"],
                "homeSpread": matchup["Team2Spread"]
            })

def homeats_color(home_ats_value, homeRecord):
    if home_ats_value > 50:
        return homeRecord, "red"
    else:
        return homeRecord, "green"
    
def awayats_color(away_ats_value,  awayRecord):
    if away_ats_value > 50:
        return awayRecord, "red"
    else:
        return awayRecord, "green"

# Load the base image
image = Image.open(image_path)
draw = ImageDraw.Draw(image)

# Set up font
try:
    font = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 20)  # Adjust font size as needed
except IOError:
    font = ImageFont.load_default()  # Fallback to default font

# Coordinates for placing text and logos
x_start, y_start = 260, 300
line_height = 180  # Spacing between matchups
logo_spacing = 200  # Spacing between logos and text


font_xxl = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 40)
font_xl = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 30)
font_large = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 24)  # Large font for headers
font_med = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 16)  # Medium font for subheaders
font_small = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 14)  # Small font for details
font_xs = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 10)  # Small font for details

text_x = 150
text_y = 20

# Render results onto the image
for matchup in atsFinds:
    away_team = matchup["awayTeam"]
    home_team = matchup["homeTeam"]
    awayRecord = matchup["awayRecord"]
    homeRecord = matchup["homeRecord"]
    home_ats_value = matchup["homeAtsValue"]
    away_ats_value = matchup["awayAtsValue"]
    awaySpread = matchup["awaySpread"]
    homeSpread = matchup["homeSpread"]


    home_record_text, home_color = homeats_color(home_ats_value, homeRecord)
    away_record_text, away_color = awayats_color(away_ats_value, awayRecord)

    # Load and process logos
    away_logo = load_logo(away_team)
    home_logo = load_logo(home_team)

    if away_logo:
        away_logo = make_transparent(away_logo)
        image.paste(away_logo, (x_start, y_start), away_logo)

        # Draw away team's record under the logo
    draw_text_with_border(
        draw, 
        (x_start - 200, y_start + 50),  # Adjust y position below the logo
        f"Away ATS: {awayRecord}", 
        font=font_large, 
        fill=home_color
    )
    draw_text_with_border(draw, (x_start - 200, y_start + 75), f"Spread: {awaySpread}", font=font_large, fill="white")
    draw_text_with_border(draw, (x_start - 200, y_start + 100), f"{away_team}", font=font_large, fill="white")


    if home_logo:
        home_logo = make_transparent(home_logo)
        image.paste(home_logo, (x_start + logo_spacing, y_start), home_logo)

        # Draw home team's record under the logo
    draw_text_with_border(
        draw, 
        (x_start + logo_spacing + 200, y_start + 50),  # Adjust y position below the logo
        f"Home ATS: {homeRecord}", 
        font=font_large, 
        fill=away_color
    )
    draw_text_with_border(draw, (x_start + logo_spacing + 200, y_start + 75), f"Spread: {homeSpread}", font=font_large, fill="white")
    draw_text_with_border(draw, (x_start + logo_spacing + 200, y_start + 100), f"{home_team}", font=font_large, fill="white")




    # Increment y-coordinate for the next matchup
    y_start += line_height

# Save the output image
image.save(output_path)
image.show()
print(f"Output image saved to {output_path}")
