import os
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ASSETS_DIR = "/Users/lijopaul/phantom_profile/assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

# Color System
OBSIDIAN = (9, 10, 13)       # #090A0D
GRAPHITE = (23, 25, 31)     # #17191F
STEEL = (133, 138, 148)     # #858A94
SILVER = (217, 220, 226)    # #D9DCE2
WHITE = (255, 255, 255)     # #FFFFFF
DARK_PANEL = (14, 16, 20)   # #0E1014
ACCENT_LINE = (35, 38, 46)

# Fonts
FONT_SANS = "/System/Library/Fonts/Supplemental/Arial.ttf"
FONT_SANS_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_MONO = "/System/Library/Fonts/SFNSMono.ttf"
FONT_SERIF = "/System/Library/Fonts/Supplemental/Georgia.ttf"
FONT_SERIF_BOLD = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"

def load_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

# -------------------------------------------------------------
# 1. GENERATE PHANTOM BANNER (1800 x 600, 3:1)
# -------------------------------------------------------------
def generate_banner():
    width = 1800
    height = 600
    canvas = Image.new("RGB", (width, height), OBSIDIAN)
    
    # Load mountain landscape
    base_img_path = "/Users/lijopaul/.gemini/antigravity/brain/db769bb0-6915-459e-855e-5a8bce560ef3/monochrome_mountain_banner_1795972091588.jpg"
    if os.path.exists(base_img_path):
        bg = Image.open(base_img_path).convert("RGB")
        # Resize background to cover canvas width
        target_w = width
        target_h = int(bg.height * (width / bg.width))
        bg = bg.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
        # Position so dramatic peaks are visible
        y_offset = -int((target_h - height) * 0.45)
        canvas.paste(bg, (0, y_offset))
        
        # Dark vignette overlay to ensure text contrast and flawless edge blending
        vignette = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        v_draw = ImageDraw.Draw(vignette)
        
        # Top gradient (black to transparent)
        for y in range(180):
            alpha = int(255 * (1 - y / 180) * 0.95)
            v_draw.line([(0, y), (width, y)], fill=(9, 10, 13, alpha))
            
        # Bottom gradient (transparent to black)
        for y in range(height - 200, height):
            rel = (y - (height - 200)) / 200
            alpha = int(255 * rel * 0.95)
            v_draw.line([(0, y), (width, y)], fill=(9, 10, 13, alpha))
            
        # Left and Right vignette
        for x in range(250):
            rel = 1 - (x / 250)
            alpha = int(255 * rel * 0.85)
            v_draw.line([(x, 0), (x, height)], fill=(9, 10, 13, alpha))
            v_draw.line([(width - 1 - x, 0), (width - 1 - x, height)], fill=(9, 10, 13, alpha))
            
        # Center subtle dark plate for high-contrast typography
        center_w = 1100
        center_h = 320
        c_x = (width - center_w) // 2
        c_y = (height - center_h) // 2 - 10
        for ring in range(60):
            factor = 1.0 - (ring / 60)
            alpha = int(140 * factor)
            v_draw.rectangle(
                [c_x - ring, c_y - ring, c_x + center_w + ring, c_y + center_h + ring],
                outline=(9, 10, 13, alpha)
            )
        v_draw.rectangle([c_x, c_y, c_x + center_w, c_y + center_h], fill=(9, 10, 13, 140))

        canvas = Image.alpha_composite(canvas.convert("RGBA"), vignette).convert("RGB")

    draw = ImageDraw.Draw(canvas)
    
    # Outer hairline border
    draw.rectangle([20, 20, width - 21, height - 21], outline=GRAPHITE, width=1)
    draw.rectangle([24, 24, width - 25, height - 25], outline=(15, 17, 21), width=1)
    
    # Corner brackets (minimal HUD accents)
    bracket_len = 24
    # Top-Left
    draw.line([(18, 18), (18 + bracket_len, 18)], fill=STEEL, width=2)
    draw.line([(18, 18), (18, 18 + bracket_len)], fill=STEEL, width=2)
    # Top-Right
    draw.line([(width - 19, 18), (width - 19 - bracket_len, 18)], fill=STEEL, width=2)
    draw.line([(width - 19, 18), (width - 19, 18 + bracket_len)], fill=STEEL, width=2)
    # Bottom-Left
    draw.line([(18, height - 19), (18 + bracket_len, height - 19)], fill=STEEL, width=2)
    draw.line([(18, height - 19), (18, height - 19 - bracket_len)], fill=STEEL, width=2)
    # Bottom-Right
    draw.line([(width - 19, height - 19), (width - 19 - bracket_len, height - 19)], fill=STEEL, width=2)
    draw.line([(width - 19, height - 19), (width - 19, height - 19 - bracket_len)], fill=STEEL, width=2)

    # Technical metadata text
    font_mono_xs = load_font(FONT_MONO, 13)
    draw.text((45, 40), "SYS.ID // 006-LPM", fill=STEEL, font=font_mono_xs)
    draw.text((45, 58), "ARCH // SYSTEMS · AI · AUDIO", fill=(95, 100, 110), font=font_mono_xs)
    
    right_text1 = "LOC // 12.9716° N · KERALA / IN"
    right_bbox1 = draw.textbbox((0, 0), right_text1, font=font_mono_xs)
    draw.text((width - 45 - (right_bbox1[2] - right_bbox1[0]), 40), right_text1, fill=STEEL, font=font_mono_xs)
    
    right_text2 = "STATUS // PRODUCTION_ACTIVE"
    right_bbox2 = draw.textbbox((0, 0), right_text2, font=font_mono_xs)
    draw.text((width - 45 - (right_bbox2[2] - right_bbox2[0]), 58), right_text2, fill=(95, 100, 110), font=font_mono_xs)

    # Centered Header Section
    font_eyebrow = load_font(FONT_SANS_BOLD, 14)
    eyebrow = "P H A N T O M   / /   D E V E L O P E R   I D E N T I T Y"
    eb_box = draw.textbbox((0, 0), eyebrow, font=font_eyebrow)
    draw.text(((width - (eb_box[2] - eb_box[0])) // 2, 170), eyebrow, fill=STEEL, font=font_eyebrow)
    
    # Subtle rule above title
    rule_w = 80
    c_x = width // 2
    draw.line([(c_x - rule_w // 2, 202), (c_x + rule_w // 2, 202)], fill=STEEL, width=1)

    # Main Name
    font_title = load_font(FONT_SANS_BOLD, 68)
    title = "LIJO PAUL M E"
    t_box = draw.textbbox((0, 0), title, font=font_title)
    draw.text(((width - (t_box[2] - t_box[0])) // 2, 222), title, fill=WHITE, font=font_title)
    
    # Subtitle / Triad
    font_triad = load_font(FONT_SANS, 19)
    triad = "B U I L D E R   ·   C R E A T O R   ·   E X P L O R E R"
    tr_box = draw.textbbox((0, 0), triad, font=font_triad)
    draw.text(((width - (tr_box[2] - tr_box[0])) // 2, 316), triad, fill=SILVER, font=font_triad)
    
    # Hairline divider under triad
    draw.line([(c_x - 300, 360), (c_x + 300, 360)], fill=ACCENT_LINE, width=1)
    draw.rectangle([c_x - 4, 358, c_x + 4, 362], fill=STEEL)

    # Developer positioning statement
    font_quote = load_font(FONT_SERIF, 21)
    quote = "Engineering deterministic software systems, low-latency protocols & intelligent architectures."
    q_box = draw.textbbox((0, 0), quote, font=font_quote)
    draw.text(((width - (q_box[2] - q_box[0])) // 2, 385), quote, fill=SILVER, font=font_quote)

    # Technical Coordinates bottom bar
    font_bottom = load_font(FONT_MONO, 12)
    b_left = "DISCIPLINES: DISTRIBUTED WORKFLOWS • VOICE INTERFACES • SUSTAINABILITY TELEMETRY"
    draw.text((45, height - 52), b_left, fill=STEEL, font=font_bottom)
    
    b_right = "VERIFIED IDENTITY // GITHUB @LijoPaul-006"
    b_right_box = draw.textbbox((0, 0), b_right, font=font_bottom)
    draw.text((width - 45 - (b_right_box[2] - b_right_box[0]), height - 52), b_right, fill=STEEL, font=font_bottom)

    banner_path = os.path.join(ASSETS_DIR, "phantom-banner.png")
    canvas.save(banner_path, "PNG", optimize=True)
    print("Saved:", banner_path)

# -------------------------------------------------------------
# 2. GENERATE PROJECT CARDS (1200 x 480)
# -------------------------------------------------------------
def generate_project_card(filename, tag, title, subtitle, bullets, stack, status_text, accent_symbol):
    width = 1200
    height = 480
    img = Image.new("RGB", (width, height), OBSIDIAN)
    draw = ImageDraw.Draw(img)
    
    # Background subtle grid pattern
    for x in range(0, width, 40):
        draw.line([(x, 0), (x, height)], fill=(12, 13, 17), width=1)
    for y in range(0, height, 40):
        draw.line([(0, y), (width, y)], fill=(12, 13, 17), width=1)
        
    # Card surface panel
    pad = 24
    draw.rectangle([pad, pad, width - pad, height - pad], fill=DARK_PANEL, outline=GRAPHITE, width=1)
    
    # Hairline inner highlight
    draw.rectangle([pad + 1, pad + 1, width - pad - 1, height - pad - 1], outline=(20, 22, 28), width=1)
    
    # Corner technical brackets
    b_len = 16
    draw.line([(pad, pad), (pad + b_len, pad)], fill=STEEL, width=2)
    draw.line([(pad, pad), (pad, pad + b_len)], fill=STEEL, width=2)
    draw.line([(width - pad, pad), (width - pad - b_len, pad)], fill=STEEL, width=2)
    draw.line([(width - pad, pad), (width - pad, pad + b_len)], fill=STEEL, width=2)
    draw.line([(pad, height - pad), (pad + b_len, height - pad)], fill=STEEL, width=2)
    draw.line([(pad, height - pad), (pad, height - pad - b_len)], fill=STEEL, width=2)
    draw.line([(width - pad, height - pad), (width - pad - b_len, height - pad)], fill=STEEL, width=2)
    draw.line([(width - pad, height - pad), (width - pad, height - pad - b_len)], fill=STEEL, width=2)

    # Top Header: Tag & Status
    font_mono_s = load_font(FONT_MONO, 13)
    font_mono_xs = load_font(FONT_MONO, 11)
    draw.text((pad + 36, pad + 32), tag, fill=STEEL, font=font_mono_s)
    
    # Status Pill (top-right)
    status_w = 170
    status_h = 28
    s_x = width - pad - 36 - status_w
    s_y = pad + 26
    draw.rectangle([s_x, s_y, s_x + status_w, s_y + status_h], outline=GRAPHITE, fill=(18, 20, 26))
    draw.rectangle([s_x + 12, s_y + 10, s_x + 20, s_y + 18], fill=SILVER)
    draw.text((s_x + 28, s_y + 6), status_text, fill=SILVER, font=font_mono_xs)

    # Separator line
    draw.line([(pad + 36, pad + 70), (width - pad - 36, pad + 70)], fill=ACCENT_LINE, width=1)

    # Large Project Title
    font_title = load_font(FONT_SANS_BOLD, 36)
    draw.text((pad + 36, pad + 88), title, fill=WHITE, font=font_title)
    
    # Subtle accent glyph in background on right side
    font_symbol = load_font(FONT_MONO, 120)
    draw.text((width - 240, pad + 100), accent_symbol, fill=(22, 25, 33), font=font_symbol)

    # Subtitle / Core Thesis
    font_sub = load_font(FONT_SERIF, 17)
    draw.text((pad + 36, pad + 142), subtitle, fill=SILVER, font=font_sub)

    # Bullet Points (Architectural Highlights)
    font_bullet = load_font(FONT_SANS, 15)
    bullet_y = pad + 184
    for b in bullets:
        # Draw small square bullet
        draw.rectangle([pad + 38, bullet_y + 5, pad + 44, bullet_y + 11], fill=STEEL)
        draw.text((pad + 58, bullet_y), b, fill=SILVER, font=font_bullet)
        bullet_y += 30

    # Bottom Tech Stack Pills
    stack_y = height - pad - 58
    draw.line([(pad + 36, stack_y - 14), (width - pad - 36, stack_y - 14)], fill=ACCENT_LINE, width=1)
    
    font_stack_label = load_font(FONT_MONO, 12)
    draw.text((pad + 36, stack_y + 6), "STACK //", fill=STEEL, font=font_stack_label)
    
    pill_x = pad + 120
    for tech in stack:
        pill_bbox = draw.textbbox((0, 0), tech, font=font_mono_xs)
        text_w = pill_bbox[2] - pill_bbox[0]
        pill_w = text_w + 20
        draw.rectangle([pill_x, stack_y, pill_x + pill_w, stack_y + 24], outline=GRAPHITE, fill=(18, 20, 26))
        draw.text((pill_x + 10, stack_y + 5), tech, fill=WHITE, font=font_mono_xs)
        pill_x += pill_w + 10

    card_path = os.path.join(ASSETS_DIR, filename)
    img.save(card_path, "PNG", optimize=True)
    print("Saved:", card_path)

# Generate 5 Project Cards
projects = [
    (
        "project-01.png",
        "01 // VOICE AI & CONVERSATIONAL LEDGER",
        "BOLSETU (बोलसेतु)",
        "Voice-first kirana ledger & conversational financial engine for micro-merchants.",
        [
            "Web Speech API (en-IN, hi-IN, kn-IN) with signature Soundbox acoustic confirmation",
            "Supabase Edge Function AI intent extraction powered by Gemini 1.5 Flash",
            "PostgreSQL schema with Row Level Security (RLS) & deterministic demo parser",
            "Zero-hallucination ledger calculations derived strictly from backend records"
        ],
        ["TypeScript", "React", "Vite", "Tailwind CSS", "Supabase", "PostgreSQL", "Gemini AI"],
        "FLAGSHIP SYSTEM",
        "[B01]"
    ),
    (
        "project-02.png",
        "02 // SUSTAINABILITY & MATHEMATICAL MODELING",
        "VERDANT",
        "Software sustainability intelligence platform with deterministic 0–100 scoring.",
        [
            "Deterministic scoring across 6 dimensions: Energy, Compute, Memory, Network, Storage, Carbon",
            "Interactive What-If simulation engine with actionable engineering remediation blueprints",
            "Real-time grid carbon intensity modeling (15–650 gCO2e/kWh) and PUE calculations",
            "Comprehensive Vitest test suite and automated GitHub Actions verification pipeline"
        ],
        ["Next.js 14", "TypeScript 5.5", "Prisma ORM", "Tailwind CSS", "Vitest", "GitHub Pages"],
        "LIVE DEPLOYED",
        "[V02]"
    ),
    (
        "project-03.png",
        "03 // AI IDENTITY & VECTOR MEMORY RETRIEVAL",
        "MANIFESTO",
        "Private AI-powered personal growth OS & context-grounded Future Self persona engine.",
        [
            "Future Self AI persona grounded strictly in user manifesto, goals, and journal entries",
            "Vector cosine memory retriever for deep multi-week reflective context disclosure",
            "2-minute daily evening structured reflection and becoming timeline documentary",
            "Server-protected sealed time capsules with rigorous local data sovereignty principles"
        ],
        ["Next.js 14", "TypeScript", "Prisma ORM", "Vector Search", "SQLite / PostgreSQL"],
        "v1.0.0 RELEASE",
        "[M03]"
    ),
    (
        "project-04.png",
        "04 // SPATIAL AUDIO & BROWSER OS INTERFACE",
        "AURA MUSIC OS",
        "Spatial audio workstation & interactive desktop environment running in the browser.",
        [
            "Native Web Audio API signal graph nodes with dynamic gain, panning, and frequency oscillators",
            "Interactive glassmorphic desktop environment with draggable multi-window audio management",
            "Real-time HTML5 Canvas soundwave and Fast Fourier frequency spectrum analyzers",
            "Reactive state architecture built on modern Next.js 16, React 19, and Zustand store"
        ],
        ["Next.js 16", "React 19", "Web Audio API", "Zustand", "Tailwind CSS 4", "Canvas"],
        "LIVE PLATFORM",
        "[A04]"
    ),
    (
        "project-05.png",
        "05 // LOW-LEVEL NETWORKING & PROTOCOL DESIGN",
        "STOP-AND-WAIT ARQ",
        "Data link layer protocol simulation & POSIX socket networking in C with web visualizer.",
        [
            "Low-level C socket implementation (sender.c / receiver.c) with stochastic packet loss",
            "Interactive web pipeline animator tracking sequence bit alternation (0/1) & timeouts",
            "Configurable channel parameters: packet loss rate (0%–60%), latency, and timeout windows",
            "Real-time telemetry measuring throughput, retransmission ratios, and channel utilization"
        ],
        ["C (POSIX Sockets)", "JavaScript", "HTML5 Canvas", "Systems Networking"],
        "SYSTEMS PROTOCOL",
        "[N05]"
    )
]

# -------------------------------------------------------------
# 3. GENERATE DIVIDER & FOOTER SVGS
# -------------------------------------------------------------
def generate_svgs():
    # Divider SVG
    divider_svg = """<svg width="100%" height="24" viewBox="0 0 1200 24" fill="none" xmlns="http://www.w3.org/2000/svg">
  <line x1="0" y1="12" x2="520" y2="12" stroke="#17191F" stroke-width="1" />
  <line x1="520" y1="12" x2="560" y2="12" stroke="#858A94" stroke-width="1" stroke-dasharray="2 4" />
  <rect x="588" y="8" width="8" height="8" transform="rotate(45 592 12)" fill="#858A94" />
  <circle cx="600" cy="12" r="2" fill="#D9DCE2" />
  <rect x="604" y="8" width="8" height="8" transform="rotate(45 608 12)" fill="#858A94" />
  <line x1="640" y1="12" x2="680" y2="12" stroke="#858A94" stroke-width="1" stroke-dasharray="2 4" />
  <line x1="680" y1="12" x2="1200" y2="12" stroke="#17191F" stroke-width="1" />
</svg>"""

    divider_path = os.path.join(ASSETS_DIR, "phantom-divider.svg")
    with open(divider_path, "w", encoding="utf-8") as f:
        f.write(divider_svg)
    print("Saved:", divider_path)

    # Footer SVG
    footer_svg = """<svg width="100%" height="160" viewBox="0 0 1200 160" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="1200" height="160" rx="4" fill="#090A0D" stroke="#17191F" stroke-width="1" />
  <!-- Corner brackets -->
  <path d="M 12 24 L 12 12 L 24 12" stroke="#858A94" stroke-width="1.5" fill="none" />
  <path d="M 1188 24 L 1188 12 L 1176 12" stroke="#858A94" stroke-width="1.5" fill="none" />
  <path d="M 12 136 L 12 148 L 24 148" stroke="#858A94" stroke-width="1.5" fill="none" />
  <path d="M 1188 136 L 1188 148 L 1176 148" stroke="#858A94" stroke-width="1.5" fill="none" />
  
  <!-- Subtle center crosshair -->
  <line x1="600" y1="30" x2="600" y2="40" stroke="#858A94" stroke-width="1" />
  
  <!-- Philosophy Signature -->
  <text x="600" y="70" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="20" font-weight="700" letter-spacing="8" fill="#FFFFFF">
    BUILD. LEARN. ITERATE. REPEAT.
  </text>
  
  <text x="600" y="102" text-anchor="middle" font-family="'SF Mono', 'Courier New', monospace" font-size="12" letter-spacing="4" fill="#858A94">
    PHANTOM // AUTONOMOUS DEVELOPER IDENTITY • LIJO PAUL M E
  </text>

  <line x1="450" y1="120" x2="750" y2="120" stroke="#17191F" stroke-width="1" />
  
  <text x="600" y="136" text-anchor="middle" font-family="'SF Mono', 'Courier New', monospace" font-size="10" letter-spacing="2" fill="#5A5F6A">
    VERIFIED COMMITS • DETERMINISTIC SYSTEMS • ALL RIGHTS RESERVED
  </text>
</svg>"""

    footer_path = os.path.join(ASSETS_DIR, "phantom-footer.svg")
    with open(footer_path, "w", encoding="utf-8") as f:
        f.write(footer_svg)
    print("Saved:", footer_path)

if __name__ == "__main__":
    generate_banner()
    for p in projects:
        generate_project_card(*p)
    generate_svgs()
    print("All visual assets successfully generated.")
