from PIL import Image, ImageDraw, ImageFont
import os

# Configuration
width, height = 1080, 1080
bg_color = (240, 248, 255)  # Alice Blue
text_color = (44, 62, 80)    # Dark Slate Grey
accent_color = (52, 152, 219) # Bright Blue

# Create image
img = Image.new('RGB', (width, height), color=bg_color)
draw = ImageDraw.Draw(img)

# Try to find a font
font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
if not os.path.exists(font_path):
    font_path = None # Fallback to default

try:
    font_large = ImageFont.truetype(font_path, 80) if font_path else ImageFont.load_default()
    font_medium = ImageFont.truetype(font_path, 60) if font_path else ImageFont.load_default()
    font_small = ImageFont.truetype(font_path, 50) if font_path else ImageFont.load_default()
except:
    font_large = font_medium = font_small = ImageFont.load_default()

# Helper for centering text
def draw_centered_text(text, y, font, fill):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    draw.text(((width - w) / 2, y), text, font=font, fill=fill)

# Drawing
draw_centered_text("Auto-hypnose", 300, font_large, text_color)
draw_centered_text("Thérapeutique", 400, font_large, text_color)
draw.line([(300, 520), (780, 520)], fill=accent_color, width=5)
draw_centered_text("5 Septembre - Ans", 600, font_medium, text_color)
draw_centered_text("(Max 10 places)", 720, font_small, accent_color)

# Save
img.save('ad_hypnose.png')
print("Image saved as ad_hypnose.png")
