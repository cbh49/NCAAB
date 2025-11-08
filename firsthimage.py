from PIL import Image, ImageDraw, ImageFont
import json
import requests
from io import BytesIO


with open("1hdata.json", "r") as f:
    data = json.load(f)

with open("firsthalfstats.json", "r") as f:
    stats = json.load(f)

with open("ncaalogo.json", "r") as f:
    nbalogos = json.load(f)


team_match = {entry["team"]: entry for entry in stats}


firstHFinds = []
firstAFinds = []
for matchup in data:
    away = matchup.get("Team1")
    home = matchup.get("Team2")

    awayTeam = team_match.get(away)
    homeTeam = team_match.get(home)

    if awayTeam and homeTeam:
        awayMargin = awayTeam.get("margin", 0)
        homeMargin = homeTeam.get("margin", 0)
        awayMargin3 = awayTeam.get("last3", 0)
        homeMargin3 = homeTeam.get("last3", 0)
        awayspread = float(matchup["Team1Spread"])
        homespread = float(matchup["Team2Spread"])

        if awayMargin3 - homeMargin3 > abs(awayspread):
            #spread = awayspread
            firstHFinds.append({
                "Away greater than home?": True,
                "away": away, 
                "home": home, 
                "awayMargin": awayMargin3,
                "homeMargin": homeMargin3,
                "homespread": homespread,
                "awayspread": awayspread
            })
        elif homeMargin3 - awayMargin3 > abs(awayspread):
            #spread = homespread
            firstAFinds.append({
                "Home is greater than away?": True,
                "away": away, 
                "home": home, 
                "awayMarginA": awayMargin3,
                "homeMarginA": homeMargin3,
                "homespread": homespread,
                "awayspread": awayspread
            })
        else: 
            continue

image_path = "C:/Users/charl/Documents/Python_Code/NBA_Model/base1himg.png"  # Replace with the path to your base image
output_path = "C:\\Users\\charl\\Documents\\Python_Code\\NBA_Model\\1himg.png"
base_image = Image.open(image_path)

# Prepare the drawing context
image = Image.open(image_path)
draw = ImageDraw.Draw(image)
font = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 20)  # Adjust font size as needed

# Starting coordinates for text and logos
x_offset = 20
y_offset = 20
line_spacing = 200  # Space between entries

# Functions
def load_logo(team):
    logo_path = nbalogos.get(team)
    if not logo_path:
        return None  # If no logo is found, return None
    try:
        if logo_path.startswith("http"):  # If the logo is a URL, fetch it
            response = requests.get(logo_path)
            logo = Image.open(BytesIO(response.content))
        else:  # Otherwise, load it from a local file
            logo = Image.open(logo_path)
        return logo.resize((150, 150))  # Resize logo for consistent display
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

try:
    font = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 20)  # Adjust font size as needed
except IOError:
    font = ImageFont.load_default()  # Fallback to default font

# Coordinates for placing text and logos
x_start, y_start = 260, 310
line_height = 190  # Spacing between matchups
logo_spacing = 200  # Spacing between logos and text


font_xxl = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 40)
font_xl = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 30)
font_large = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 24)  # Large font for headers
font_med = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 16)  # Medium font for subheaders
font_small = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 14)  # Small font for details
font_xs = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 10)  # Small font for details

text_x = 150
text_y = 20


def positive_spread_away(awayspread):
    if int(awayspread) > 0:
            prefix = "+"
            new_value = f"{prefix}{awayspread}"
            awayspread = new_value
    else:
        awayspread = awayspread
    
    return f"{awayspread}"

def positive_spread_home(homespread):
    if int(homespread) > 0:
            prefix = "+"
            new_value = f"{prefix}{homespread}"
            homespread = new_value
    else:
        homespread = homespread
    
    return f"{homespread}"


# Render results onto the image
for matchup in firstHFinds:  # Process firstHFinds
    away_team = matchup["away"]
    home_team = matchup["home"]
    awayMargin = matchup["awayMargin"]
    homeMargin = matchup["homeMargin"]
    homespread = matchup["homespread"]
    awayspread = matchup["awayspread"]

    # Load and process logos
    away_logo = load_logo(away_team)
    home_logo = load_logo(home_team)

    # Since this is from firstHFinds, we know away is greater
    away_margin_color = "green"
    home_margin_color = "red"

for matchup in firstAFinds:  # Process firstAFinds
    away_team = matchup["away"]
    home_team = matchup["home"]
    awayMargin = matchup["awayMarginA"]  # Note the different key name
    homeMargin = matchup["homeMarginA"]  # Note the different key name
    homespread = matchup["homespread"]
    awayspread = matchup["awayspread"]

    spreadH = positive_spread_home(homespread)
    spreadA = positive_spread_away(awayspread)

    # Load and process logos
    away_logo = load_logo(away_team)
    home_logo = load_logo(home_team)

    # Since this is from firstAFinds, we know home is greater
    away_margin_color = "red"
    home_margin_color = "green"
    if away_logo:
        away_logo = make_transparent(away_logo)
        image.paste(away_logo, (x_start, y_start), away_logo)

        # Draw away team's record under the logo
        draw_text_with_border(
            draw, 
            (x_start - 225, y_start + 50),
            f"Away 1H Margin: {awayMargin}", 
            font=font_large, 
            fill=away_margin_color
        )
        draw_text_with_border(draw, (x_start - 225, y_start + 75), (f"Spread: {spreadA}"), font=font_large, fill="white")

    if home_logo:
        home_logo = make_transparent(home_logo)
        image.paste(home_logo, (x_start + logo_spacing, y_start), home_logo)

        # Draw home team's record under the logo
        draw_text_with_border(
            draw, 
            (x_start + logo_spacing + 200, y_start + 50),
            f"Home 1H Margin: {homeMargin}", 
            font=font_large, 
            fill=home_margin_color
        )
        draw_text_with_border(draw, (x_start + logo_spacing + 200, y_start + 75), f"Spread: {spreadH}", font=font_large, fill="white")


    # Increment y-coordinate for the next matchup
    y_start += line_height

# Save the output image
image.save(output_path)
image.show()
print(f"Output image saved to {output_path}")