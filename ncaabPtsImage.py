from PIL import Image, ImageDraw, ImageFont
import json
import requests
from io import BytesIO

# Load JSON files
with open("playerProps.json", "r") as f:
    player_props = json.load(f)

with open("ncaalogo.json", "r") as f:
    nbalogos = json.load(f)

base_image_path = "C:/Users/charl/Documents/Python_Code/NCAAB/baseImage.png"  # Replace with the path to your base image
base_image = Image.open(base_image_path)

# Prepare the drawing context
draw = ImageDraw.Draw(base_image)
font = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 20)  # Adjust font size as needed

# Starting coordinates for text and logos
x_offset = 20
y_offset = 20
line_spacing = 200  # Space between entries

def draw_text_with_border(draw, position, text, font, fill, border_fill="black", border_width=2):
    x, y = position
    # Draw border by drawing the text multiple times in offset positions
    for dx in range(-border_width, border_width + 1):
        for dy in range(-border_width, border_width + 1):
            if dx != 0 or dy != 0:  # Skip the center position
                draw.text((x + dx, y + dy), text, font=font, fill=border_fill)
    # Draw the main text on top
    draw.text((x, y), text, font=font, fill=fill)

# Function to load team logos
def load_logo(team_name):
    logo_path = nbalogos.get(team_name)
    if not logo_path:
        return None  # If no logo is found, return None
    try:
        if logo_path.startswith("http"):  # If the logo is a URL, fetch it
            response = requests.get(logo_path)
            logo = Image.open(BytesIO(response.content))
        else:  # Otherwise, load it from a local file
            logo = Image.open(logo_path)
        return logo.resize((100, 100))  # Resize logo for consistent display
    except Exception as e:
        print(f"Error loading logo for {team_name}: {e}")
        return None

# Function to make background transparent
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

# Function to paste with transparency
def paste_with_transparency(base, logo, position):
    if logo.mode != "RGBA":
        logo = logo.convert("RGBA")
    alpha = logo.split()[-1]
    base.paste(logo, position, mask=alpha)

# Color for over under
def ou_color(ouColor):
    if ouColor == "over":
        return "green"
    else:
        return "red"
    
def point_color(points, line):
    result = []
    for point in points:
        if point > line:
            result.append((point, "green"))
        else: 
            result.append((point, "red"))
    return result

def positive_odds(odds):
    if odds is None or odds == "None" or odds == "":
        return ""
    if int(odds) > 0:
            prefix = "+"
            new_value = f"{prefix}{odds}"
            odds = new_value
    else:
        odds = odds
    
    return f"({odds})"

    
y_offset = 0  # Initial offset
entry_spacing = 250  # Space between entries
text_x = 150
text_y = y_offset + 20



# Iterate through playerProps and add data to the image
for player in player_props:
    team_logo = load_logo(player["team"])
    # Make transparent if needed and resize logos
    if team_logo:
        team_logo = team_logo.resize((60, 50))
        paste_with_transparency(base_image, team_logo, (x_offset, y_offset + 180))

    text_x = 150
    text_y = y_offset + 20
    font_xxl = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 40)
    font_xl = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 30)
    font_large = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 24)  # Large font for headers
    font_med = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 18)  # Medium font for subheaders
    font_small = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 14)  # Small font for details
    font_xs = ImageFont.truetype("C:/Users/charl/Documents/VTFRedzone-Classic.ttf", 12)  # Small font for details
    
    ouColor = ou_color(player['overUnder'])
    pointColor = point_color(player['points'], player['line'])
    odds = player['odds']



    # Set a fixed y-coordinate for horizontal alignment
    fixed_y = text_y + 210
    # Initial x-coordinate for the first point
    start_x = text_x

    spacing = 27.5
    for idx, (point, color) in enumerate(pointColor):
    # Calculate x-coordinate dynamically
        point_x = start_x + (idx * spacing)
        # Draw each point horizontally
        draw_text_with_border(draw, (point_x + 175, fixed_y - 20), f"{str(point)}",  font=font_med, fill=color)


    # Draw individual lines of text
    draw_text_with_border(draw, (text_x - 50, text_y + 170), f"{player['name']} ({player['position']})", font=font_med, fill="white")
    draw_text_with_border(draw, (text_x - 50, text_y + 190), f"Opponent: {player['opponent']}", font=font_xs, fill="gray")
    draw_text_with_border(draw, (text_x + 175, text_y + 170), f"Last 5 | Rate: ({player['hitRate']})", font=font_med, fill="white")
    draw_text_with_border(draw, (text_x + 355, text_y + 175), f"{player['overUnder']}", font=font_large, fill=ouColor)
    draw_text_with_border(draw, (text_x + 450, text_y + 165), "Line:", font=font_med, fill="gray")
    draw_text_with_border(draw, (text_x + 445, text_y + 180), f"{player['line']}", font=font_xl, fill="white")
    draw_text_with_border(draw, (text_x + 500, text_y + 180), positive_odds(f"{odds}"), font=font_med, fill="white")


    y_offset += 70  # Update for the next entry

# Save the final image
base_image.save("playerProps_image.png")
base_image.show()
