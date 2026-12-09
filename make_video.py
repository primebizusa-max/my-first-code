
import subprocess
import math
import os
from PIL import Image, ImageDraw, ImageFont

WIDTH = 720
HEIGHT = 1280
FPS = 24
DURATION = 15

os.makedirs("output", exist_ok=True)

font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font = ImageFont.truetype(font_path, 76)
small_font = ImageFont.truetype(font_path, 30)

command = [
    "ffmpeg", "-y",
    "-f", "rawvideo",
    "-vcodec", "rawvideo",
    "-pix_fmt", "rgb24",
    "-s", f"{WIDTH}x{HEIGHT}",
    "-r", str(FPS),
    "-i", "-",
    "-an",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-movflags", "+faststart",
    "output/shorts.mp4"
]

process = subprocess.Popen(command, stdin=subprocess.PIPE)

for frame in range(FPS * DURATION):
    t = frame / FPS

    img = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = img.load()

    for y in range(HEIGHT):
        for x in range(WIDTH):
            glow = int(20 * math.sin(t + x / WIDTH * 3))
            pixels[x, y] = (
                12 + glow,
                18 + int(y / HEIGHT * 15),
                55 + int(x / WIDTH * 45)
            )

    draw = ImageDraw.Draw(img)

    pulse = 1 + 0.08 * math.sin(t * 3)
    size = int(76 * pulse)
    animated_font = ImageFont.truetype(font_path, size)

    title = "NEVER GIVE UP"
    bbox = draw.textbbox((0, 0), title, font=animated_font)
    text_width = bbox[2] - bbox[0]

    x = (WIDTH - text_width) // 2
    y = 490 + int(12 * math.sin(t * 2))

    draw.text(
        (x, y),
        title,
        font=animated_font,
        fill=(255, 220, 90)
    )

    subtitle = "YOUR DREAMS ARE POSSIBLE"
    bbox = draw.textbbox((0, 0), subtitle, font=small_font)
    sx = (WIDTH - (bbox[2] - bbox[0])) // 2

    draw.text(
        (sx, 620),
        subtitle,
        font=small_font,
        fill="white"
    )

    draw.text(
        (250, 1100),
        "KEEP MOVING FORWARD",
        font=small_font,
        fill=(120, 200, 255)
    )

    process.stdin.write(img.tobytes())

process.stdin.close()
result = process.wait()

if result != 0:
    raise RuntimeError("Video creation failed!")

print("Your YouTube Shorts video is ready!")
print("File: output/shorts.mp4")
