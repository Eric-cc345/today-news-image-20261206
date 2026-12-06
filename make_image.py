#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page (1024x1024 PNG).
Local authoring tool only; the submitted main.py copies entry.png verbatim.
Requires Pillow and DejaVu fonts (authoring machine only, no network).
All stories are reporting dated Sunday 6 December 2026 (UTC)."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
PAPER = (247, 242, 231); INK = (20, 20, 20); MUTED = (85, 80, 72)
RED = (176, 42, 32); NAVY = (23, 54, 93); TEAL = (0, 105, 100)
OCHRE = (176, 116, 0); PLUM = (105, 45, 110); GREEN = (45, 110, 55)
F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)
SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def block(x, y, text, fnt, width, fill=INK, leading=1.12, max_lines=None):
    lines = wrap(text, fnt, width)
    if max_lines: lines = lines[:max_lines]
    lh = int(fnt.size * leading)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill); y += lh
    return y

# Masthead
d.rectangle([0, 0, W, 112], fill=INK)
d.text((28, 14), "THE WORLD IN ONE DAY", font=SERIF_B(52), fill=(255, 252, 244))
d.text((30, 76), "SUNDAY  6  DECEMBER  2026", font=SANS_B(21), fill=(255, 205, 90))
right = "18 stories  ·  6 regions"
d.text((W - 28 - d.textlength(right, font=SANS_B(17)), 80), right,
       font=SANS_B(17), fill=(230, 225, 215))
d.rectangle([0, 112, W, 118], fill=RED)

# Lead row
def lead(x, w, color, tag, big, head, body):
    y0, y1 = 130, 322
    d.rounded_rectangle([x, y0, x + w, y1], 10, fill=color)
    d.text((x + 16, y0 + 12), tag, font=SANS_B(13), fill=(255, 220, 160))
    bf = 44
    while d.textlength(big, font=SERIF_B(bf)) > w - 32 and bf > 20: bf -= 2
    d.text((x + 16, y0 + 30), big, font=SERIF_B(bf), fill=(255, 255, 255))
    yy = block(x + 16, y0 + 86, head, SANS_B(19), w - 32, (255, 255, 255), 1.1, 2)
    block(x + 16, yy + 4, body, SANS(14), w - 32, (238, 235, 228), 1.15, 3)


lead(20, 372, RED, "MIDDLE EAST · HORMUZ · LEAD STORY", "Five tankers ablaze",
     "Explosions and fires aboard five oil tankers, Iran says",
     "Tehran reported blasts and fires on five tankers in the Strait of Hormuz as Gulf tensions soared.")
lead(404, 316, NAVY, "UNITED STATES · TEXAS", "Fort Hood execution",
     "Nidal Hasan put to death by firing squad",
     "The former Army psychiatrist, convicted of killing 13 people in 2009, was executed at Fort Hood.")
lead(732, 272, (70, 55, 45), "MIDDLE EAST · RIYADH", "Missile shot down",
     "Saudi-led coalition intercepts Houthi missile",
     "The coalition said it downed a missile headed for Riyadh as the Houthis threatened the capital.")

cards = [
 ("ASIA · PAKISTAN", RED, "All gunmen killed after eight hostages die at mine",
  "Pakistan said troops killed every militant in the Reko Diq gold-mine attack; eight hostages were dead. Australian and South African nationals were among the dead."),
 ("UNITED STATES", NAVY, "Trump defends foreign policy at Reagan Library",
  "The president used a speech at the Reagan Library to defend his foreign policy amid electoral setbacks, AP reported."),
 ("EUROPE · UKRAINE", RED, "UK spy chief: 600,000 Russian troops killed",
  "Britain's MI6 chief said more than 600,000 Russian troops had been killed in Ukraine, in a speech at the Doha Forum."),
 ("AMERICAS · BRAZIL", OCHRE, "Lula has cancerous skin lesion removed",
  "Brazil's president had a cancerous skin lesion removed, his office said. He was recovering well."),
 ("MIDDLE EAST · GAZA", TEAL, "Gaza flooding raises health risks in tents",
  "Floodwater swamped displaced families' tents, raising fears of disease as winter storms hit the strip."),
 ("ASIA · KOREA", PLUM, "Kim to visit China at Xi's invitation",
  "North Korea's Kim Jong Un will visit China at President Xi Jinping's invitation, state media said."),
 ("ASIA · INDIA", GREEN, "India, Canada advance trade pact talks",
  "Ministers reviewed progress on a trade pact ahead of PM Modi's visit to Canada on 11-12 December."),
 ("UNITED STATES · TECH", PLUM, "FBI: AI helping hackers automate attacks",
  "The FBI warned hackers are increasingly using AI to automate cyberattacks on US targets."),
 ("UNITED STATES · NEW YORK", NAVY, "Mamdani reassures Asian Americans",
  "New York City's mayor moved to reassure Asian Americans after chef Jacky Liang, 42, was killed in the subway."),
 ("ASIA · JAPAN", OCHRE, "Japan eyes $18.8bn a year in household aid",
  "Tokyo weighed household support of up to $18.8 billion a year, Reuters reported."),
 ("GLOBAL · UN", TEAL, "Church attacks condemned; Ebola trial doses given",
  "The UN chief condemned attacks on West Bank churches; the first Ebola vaccine trial doses were administered."),
 ("AMERICAS · HAITI", RED, "Record 1.5 million displaced in Haiti",
  "The UN migration agency reported a record 1.5 million people displaced as gang violence spread."),
 ("ASIA · INDONESIA", OCHRE, "Riots over Papua self-rule kill 62",
  "Unrest over self-rule in Papua left 62 people dead, officials said."),
 ("EUROPE · RUSSIA", NAVY, "Five dead in blast at Russian nuclear centre",
  "Five people died after a munitions blast at a Russian nuclear centre, authorities said."),
 ("EUROPE · LONDON", GREEN, "Corgis in Christmas jumpers honour late Queen",
  "Corgis in festive knits strolled through London in tribute to Queen Elizabeth II."),
]

cols, gap, x0, y0 = 3, 12, 20, 334
cw = (W - 40 - gap * (cols - 1)) // cols
ch = 115
for i, (region, color, head, body) in enumerate(cards):
    x = x0 + (i % cols) * (cw + gap); y = y0 + (i // cols) * (ch + 5)
    d.rounded_rectangle([x, y, x + cw, y + ch], 8, fill=(255, 253, 248),
                        outline=(205, 196, 178), width=1)
    d.rectangle([x, y, x + 6, y + ch], fill=color)
    d.text((x + 14, y + 7), region, font=SANS_B(11), fill=color)
    yy = block(x + 14, y + 23, head, SANS_B(16), cw - 26, INK, 1.08, 2)
    block(x + 14, yy + 3, body, SANS(12.5), cw - 26, (55, 52, 48), 1.12, 4)

# Day in numbers
ny = y0 + 5 * (ch + 5) + 4
d.rounded_rectangle([20, ny, W - 20, ny + 52], 8, fill=INK)
nums = [("5", "tankers ablaze in Hormuz"), ("600,000", "Russian troops killed, MI6 says"),
        ("1.5m", "displaced in Haiti"), ("62", "killed in Papua riots"),
        ("8", "hostages dead at Reko Diq")]
nx = 36
for big, small in nums:
    d.text((nx, ny + 7), big, font=SERIF_B(24), fill=(255, 205, 90))
    d.text((nx, ny + 34), small, font=SANS(11), fill=(235, 230, 220))
    nx += 190
d.text((22, H - 22),
       "6 Dec 2026 reporting checked against AP · Reuters · AFP · UN News. Full source links in README.",
       font=SANS(11), fill=MUTED)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print(out, img.size, os.path.getsize(out))
