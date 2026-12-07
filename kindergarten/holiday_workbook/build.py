#!/usr/bin/env python3
"""Kindergarten · Rudhra's Holiday Reading, Words & Math Workbook (100% B&W Coloring Edition).

Covers every topic requested for Rudhra (age 5):
  1. Fun Easy-Reading & Rhyming Words (Rhyme matching, Change-1-Sound rhyme ladders, Silly rhyming captions,
     plus a Giant 7×7 Family Name & Rhyming Word-Find Puzzle!)
  2. Opposites (Day & Night, Hot & Cold, Happy & Sad, In & Out, Up & Down, Fast & Slow, Big & Small, Full & Empty)
  3. Comparison Words (Big / Bigger / Biggest, Small / Smaller / Smallest, Long / Longer / Longest, Tall / Taller / Tallest)
  4. Additions (Coupling train cars, Make-10 solar panels, number-line hops & missing-number circuits)
  5. Subtractions (Cross-out parking lot, hop-back number lines, cookie take-away & +/- picture stories)

Run:  python3 build.py   ->  Rudhras_Kindergarten_Holiday_Workbook.pdf
"""
import math
import os
import sys

os.environ.setdefault("KID_BW", "1")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from common.printkit import *  # noqa: E402,F401,F403
from common.icons import ICONS  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Rudhras_Kindergarten_Holiday_Workbook.pdf")
NAME = "Rudhra"
SISTER = "Ksheera"
LGRAY = colors.HexColor("#B8BEC6")
SHADE = colors.HexColor("#F2F2F2")
T = TH[1]


# ---------------------------------------------------------------- helpers
def pic(c, name, x, y, s, frame=False):
    if frame:
        card(c, x - s / 2, y - s / 2, s, s, T, radius=9)
    ICONS[name](c, x, y, s * (0.82 if frame else 1.0))


def star_outline(c, cx, cy, r):
    p = c.beginPath()
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        (p.moveTo if i == 0 else p.lineTo)(cx + rr * math.cos(ang), cy + rr * math.sin(ang))
    p.close()
    c.setStrokeColor(INK)
    c.setLineWidth(1.3)
    c.setFillColor(WHITE)
    c.drawPath(p, stroke=1, fill=1)


def k_header(c, W, H, tag, title, grownup, icon_name="engine"):
    c.setLineWidth(1.8)
    c.setStrokeColor(INK)
    c.setFillColor(WHITE)
    c.roundRect(0, H - 66, W, 66, 12, stroke=1, fill=1)
    text(c, 16, H - 20, f"{NAME.upper()}'S HOLIDAY WORKBOOK · {tag.upper()}", 9.2, B, GRAY)
    tsz = 22.5
    while stringWidth(title, B, tsz) > W - 96 and tsz > 15:
        tsz -= 0.5
    text(c, 16, H - 51, title, tsz, B, INK)
    if icon_name:
        ICONS[icon_name](c, W - 42, H - 33, 52)
    y = H - 85
    if grownup:
        text(c, 0, y, "Grown-up:", 10.5, B, INK)
        y = para(c, 66, y, grownup, W - 66, 10.3, leading=13.8)
    return y - 4


def k_footer(c, W):
    c.setStrokeColor(GRAY)
    c.setLineWidth(0.6)
    c.line(0, 28, W, 28)
    text(c, 0, 9, f"{NAME}, color a star when you finish!", 11, B)
    for i in range(3):
        star_outline(c, 250 + i * 26, 14, 10)
    text(c, W, 9, "Grown-up check  ☐", 11, B, align="r")


def tile_box(c, x, y, w, h, ch="", size=None, trace=False, shaded=False, dot=False):
    c.setStrokeColor(INK)
    c.setLineWidth(1.5)
    c.setFillColor(SHADE if shaded else WHITE)
    c.roundRect(x, y, w, h, 7, stroke=1, fill=1)
    if dot:
        c.setFillColor(GRAY)
        c.circle(x + 7, y + h - 7, 2.2, stroke=0, fill=1)
    if ch:
        sz = size or h * 0.64
        text(c, x + w / 2, y + h / 2 - sz * 0.34, ch, sz, R if trace else B, LGRAY if trace else INK, "c")


def trace_word_line(c, cx, y, word, size=21):
    """Draw a traceable gray word with a crisp baseline underneath."""
    w = stringWidth(word, B, size)
    text(c, cx, y, word, size, B, LGRAY, "c")
    c.setStrokeColor(GRAY)
    c.setLineWidth(0.8)
    c.line(cx - w / 2 - 4, y - 4, cx + w / 2 + 4, y - 4)


def plug(c, x, y):
    c.setFillColor(WHITE)
    c.setStrokeColor(INK)
    c.setLineWidth(1.5)
    c.circle(x, y, 5.5, stroke=1, fill=1)


# ---------------------------------------------------------------- COVER & GUIDE
def cover(c, W, H):
    c.setStrokeColor(INK)
    c.setLineWidth(2.2)
    c.setFillColor(WHITE)
    c.roundRect(2, H - 188, W - 4, 184, 18, stroke=1, fill=1)
    c.setLineWidth(0.8)
    c.roundRect(8, H - 182, W - 16, 172, 14, stroke=1, fill=0)

    text(c, W / 2, H - 56, f"{NAME}'s Holiday", 32, B, INK, "c")
    text(c, W / 2, H - 104, "Words, Puzzles & Math", 39, B, INK, "c")
    text(c, W / 2, H - 138, "Rhyming Words · Opposites · Big/Bigger/Biggest · Additions & Subtractions",
         11.5, B, GRAY, "c")
    text(c, W / 2, H - 164, "Black & White Coloring Edition · Age 5 / Kindergarten", 11.5, R, INK, "c")

    # R-U-D-H-R-A Name Train!
    ty = H - 305
    ICONS["engine"](c, 52, ty + 32, 76)
    car_w = 66
    for k, ch in enumerate(NAME.upper()):
        cx = 98 + k * (car_w + 7)
        c.setStrokeColor(INK)
        c.setLineWidth(2.5)
        c.line(cx - 7, ty + 14, cx, ty + 14)
        tile_box(c, cx, ty + 8, car_w, 58, ch, 38)
        for wx in (cx + 14, cx + car_w - 14):
            c.setFillColor(INK)
            c.circle(wx, ty + 5, 7, stroke=1, fill=1)
            c.setFillColor(WHITE)
            c.circle(wx, ty + 5, 3, stroke=0, fill=1)
    c.setStrokeColor(INK)
    c.setLineWidth(2)
    c.line(10, ty - 3, W - 10, ty - 3)

    # Opposites & vehicles preview icons to color!
    y_icons = H - 418
    for k, nm in enumerate(("sun", "moon", "cat", "hat", "bus")):
        pic(c, nm, 56 + k * 107, y_icons, 84, frame=True)
    text(c, W / 2, y_icons - 62, "Color every picture in this book on your holiday trip!", 13, B, INK, "c")

    badges = [
        ("Rhymes & Puzzles", "cat/hat + Name Hunt"),
        ("Opposites", "day/night · hot/cold"),
        ("Comparisons", "big · bigger · biggest"),
        ("Add & Subtract", "Trains, suns & cars"),
    ]
    bw = W / 4
    for k, (h1, h2) in enumerate(badges):
        x = k * bw
        card(c, x + 3, 52, bw - 6, 64, T, fill=True, radius=10)
        text(c, x + bw / 2, 92, h1, 11, B, INK, "c")
        text(c, x + bw / 2, 70, h2, 9.2, R, INK, "c")


def trip_guide():
    s = [P(f"Holiday Trip Guide (for {NAME}'s Grown-Ups)", "h1")]
    s.append(P(f"This 100% black-and-white book is designed for <b>{NAME} (age 5)</b> so every page works with "
               "just a pencil (plus 2–3 crayons if he wants to color the line-art pictures on the trip!)."))
    s.append(P("Why these 5 building blocks work together", "h2"))
    s += bullets([
        "<b>Rhyming Words (Pages 3–6):</b> Rhymes unlock fast reading! Once he can read <b>cat</b>, swapping just "
        "the first sound unlocks <b>hat, bat, rat, fat, sat</b> without sounding out from scratch. Page 6 turns "
        "his favorite rhyming pairs + <b>RUDHRA</b> and <b>KSHEERA</b> into a 5-year-old-friendly word search!",
        "<b>Opposites & Comparisons (Pages 7–10):</b> Words like <i>day/night, hot/cold, big/bigger/biggest, "
        "long/longer/longest</i> build early reading comprehension AND math measurement vocabulary.",
        "<b>Visual Additions & Subtractions (Pages 11–16):</b> Coupling train cars, charging 10-cell solar panels, "
        "crossing out parked cars, and hopping along 0–10 number lines turn abstract numbers into real objects."])
    s.append(P("4 Fun Car, Plane & Waiting-Room Games (No Paper Needed!)", "h2"))
    games = [
        ["Game", "How to play"],
        ["Rhyme Toss", "Say a small word (\"bug!\"). Bounce back and forth naming real or silly rhymes "
         "(rug, hug, mug, zug!) until someone runs out."],
        ["Opposite Snap", "You say a word (\"Day!\", \"Up!\", \"Hot!\", \"Big!\", \"Fast!\") and he snaps back "
         "the opposite as fast as he can. Then let HIM quiz you!"],
        ["Big, Bigger, Biggest Window Hunt", "Spot a small car (\"big!\"), then an SUV (\"bigger!\"), then a "
         "giant truck or bus (\"BIGGEST!\")."],
        ["Finger Ten-Frame", "Hold up 7 fingers: \"How many are up? How many are folded down to make 10?\""],
    ]
    s.append(table(games, [155, FW - 155], T))
    s.append(PageBreak())
    return s


# ================================================================= 1. RHYMING & WORD SEARCH (4 PAGES)
def rw1_rhyme_wire_up():
    left = [("cat", "-at"), ("bug", "-ug"), ("mop", "-op"), ("fan", "-an"), ("dog", "-og")]
    right = ["top", "hat", "log", "rug", "van"]  # deterministic shuffle!
    KEY.append(("Page 3 · Rhyme Time Wire-Up", [
        "cat ↔ hat", "bug ↔ rug", "mop ↔ top", "fan ↔ van", "dog ↔ log",
        "Odd one out: cross out bus (pig & wig rhyme!)",
    ]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Rhyming Words 1 · Match", "Rhyme Time Wire-Up!",
                     "Rhyming words sound the SAME at the end! Trace each word, say both words out loud, "
                     "and draw a wire connecting each rhyming pair.", "toolbox")
        rh = (y - 98) / len(left)
        for i, (w1, fam) in enumerate(left):
            w2 = right[i]
            cy = y - i * rh - rh / 2
            # Left card
            card(c, 6, cy - 34, 184, 68, T)
            ICONS[w1](c, 44, cy, 52)
            trace_word_line(c, 128, cy - 6, w1, 28)
            plug(c, 202, cy)

            # Middle hint badge showing the rhyming ending chunk
            c.setFillColor(SHADE)
            c.setStrokeColor(GRAY)
            c.setLineWidth(0.8)
            c.roundRect(W / 2 - 24, cy - 12, 48, 24, 8, stroke=1, fill=1)
            text(c, W / 2, cy - 5, fam, 13, B, INK, "c")

            # Right card
            plug(c, W - 202, cy)
            card(c, W - 190, cy - 34, 184, 68, T)
            trace_word_line(c, W - 128, cy - 6, w2, 28)
            ICONS[w2](c, W - 44, cy, 52)

        # Bottom Odd-One-Out mini game!
        card(c, 0, 36, W, 60, T, fill=True)
        text(c, 12, 80, "Bonus! Two words rhyme. Cross out (X) the one that DOES NOT rhyme:", 11, B, INK)
        for k, w in enumerate(("pig", "wig", "bus")):
            bx = 140 + k * 135
            ICONS[w](c, bx, 54, 30)
            text(c, bx + 26, 48, w, 16, B, INK)
        k_footer(c, W)
    return draw


def rw2_rhyme_ladders():
    ladders = [
        ("-at family", "at", [("c", "cat"), ("h", "hat"), ("b", "bat"), ("r", "rat")]),
        ("-ot family", "ot", [("p", "pot"), ("h", "hot"), ("d", "dot")]),
        ("-ig family", "ig", [("p", "pig"), ("w", "wig"), ("d", "dig")]),
        ("-un family", "un", [("s", "sun"), ("b", "bun"), ("r", "run")]),
    ]
    KEY.append(("Page 4 · Change-One-Sound Rhyme Ladders", [
        "-at: cat, hat, bat, rat", "-ot: pot, hot, dot", "-ig: pig, wig, dig", "-un: sun, bun, run",
    ]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Rhyming Words 2 · Word Families", "Change One Sound, Read Them All!",
                     "Look how easy reading is: the ending stays the SAME! Trace or write the first letter in "
                     "each shaded box, then slide across and read the whole ladder fast!", "engine")
        cw, ch = W / 2, (y - 36) / 2
        for idx, (title, ending, items) in enumerate(ladders):
            r, k = divmod(idx, 2)
            x, top = k * cw, y - r * ch
            card(c, x + 4, top - ch + 6, cw - 8, ch - 10, T)
            c.setFillColor(SHADE)
            c.roundRect(x + 10, top - 32, cw - 20, 24, 6, stroke=0, fill=1)
            text(c, x + cw / 2, top - 25, f"The  {title}  (ends in '{ending}')", 13, B, INK, "c")

            step = (ch - 46) / len(items)
            for j, (first, full) in enumerate(items):
                cy = top - 50 - j * step - step / 2 + 12
                ICONS[full](c, x + 46, cy + 2, min(46, step - 4))
                # First letter box (row 0 & 1 traced, last row blank for him to write with picture clue? Better: trace with first letter hint or blank on last? Let's trace first 2 and give dotted starter or trace all so a 5yo succeeds happily!)
                tile_box(c, x + 94, cy - 18, 38, 38, first, 24, trace=(j > 0), shaded=True)
                text(c, x + 138, cy - 9, ending, 26, B, INK)
                text(c, x + 194, cy - 7, f"→  {full}", 14, R, GRAY)
        k_footer(c, W)
    return draw


def rw3_silly_rhymes():
    rows = [
        ("a cat in a hat", ("cat", "hat"),
         [[("cat", 0, -0.14, 0.72), ("hat", 0, 0.34, 0.48)], [("dog", 0, -0.1, 0.72), ("cap", 0.04, 0.34, 0.48)]], 0),
        ("a bug on a rug", ("bug", "rug"),
         [[("bed", 0, -0.1, 0.85), ("bug", 0, 0.22, 0.38)], [("rug", 0, -0.05, 0.92), ("bug", 0.04, 0.04, 0.40)]], 1),
        ("a pig in a wig", ("pig", "wig"),
         [[("pig", -0.22, -0.04, 0.56), ("wig", 0.23, -0.02, 0.58)], [("pig", 0, -0.12, 0.70), ("hat", 0, 0.38, 0.46)]], 0),
        ("a dog on a log", ("dog", "log"),
         [[("box", 0, -0.2, 0.72), ("dog", 0, 0.3, 0.52)], [("log", 0, -0.24, 0.92), ("dog", 0, 0.28, 0.55)]], 1),
        ("a hen with a pen", ("hen", "pen"),
         [[("hen", -0.18, -0.04, 0.72), ("pen", 0.30, -0.04, 0.55)], [("hen", -0.18, -0.04, 0.72), ("net", 0.28, -0.04, 0.58)]], 0),
    ]
    KEY.append(("Page 5 · Silly Rhyming Phrases", [
        "1. a cat in a hat → Left picture",
        "2. a bug on a rug → Right picture",
        "3. a pig in a wig → Left picture",
        "4. a dog on a log → Right picture",
        "5. a hen with a pen → Left picture",
    ]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Rhyming Words 3 · Easy Reading", "Read & Laugh: Silly Rhymes!",
                     "Help with little words ('a', 'in', 'on', 'with'). Rudhra reads the silly rhyming phrase, "
                     "traces the two rhyming words, and circles the matching picture!", "sun")
        rh = (y - 36) / len(rows)
        for i, (phrase, (w1, w2), scenes, _) in enumerate(rows):
            top = y - i * rh
            cy = top - rh / 2
            card(c, 0, top - rh + 4, W, rh - 7, T)
            text(c, 14, cy + 10, f"{i + 1}.  {phrase}", 20, B, INK)
            text(c, 28, cy - 22, "Rhyme pair:", 10.5, B, GRAY)
            trace_word_line(c, 128, cy - 23, w1, 18)
            text(c, 165, cy - 22, "&", 12, B, GRAY, "c")
            trace_word_line(c, 202, cy - 23, w2, 18)

            # Two scene cards on the right
            for k, parts in enumerate(scenes):
                sx = 315 + k * 112
                s_box = min(rh - 16, 94)
                card(c, sx - s_box / 2, cy - s_box / 2, s_box, s_box, T, radius=10)
                for ic_nm, dx, dy, scale in parts:
                    ICONS[ic_nm](c, sx + dx * s_box, cy + dy * s_box, s_box * scale)
        k_footer(c, W)
    return draw


def rw4_name_and_rhyme_search():
    # 7x7 grid containing RUDHRA, KSHEERA, plus 3 rhyming pairs: CAT & HAT, BUG & RUG, SUN & RUN!
    placements = [
        ("RUDHRA",  0, 0, 0, 1),  # Row 1 across (cols 1..6)
        ("CAT",     1, 0, 0, 1),  # Row 2 across (cols 1..3)
        ("HAT",     1, 4, 0, 1),  # Row 2 across (cols 5..7)
        ("KSHEERA", 2, 0, 0, 1),  # Row 3 across (cols 1..7)
        ("BUG",     3, 1, 1, 0),  # Col 2 down (rows 4..6)
        ("RUG",     3, 3, 1, 0),  # Col 4 down (rows 4..6)
        ("SUN",     4, 5, 1, 0),  # Col 6 down (rows 5..7)
        ("RUN",     4, 6, 1, 0),  # Col 7 down (rows 5..7)
    ]
    grid = [[None] * 7 for _ in range(7)]
    starts = set()
    ans = []
    for word, r0, c0, dr, dc in placements:
        starts.add((r0, c0))
        ans.append(f"{word} (row {r0+1}, col {c0+1} {'→' if dr == 0 else '↓'})")
        for k, ch in enumerate(word):
            rr, cc = r0 + k * dr, c0 + k * dc
            assert grid[rr][cc] in (None, ch), f"Clash at {(rr, cc)}"
            grid[rr][cc] = ch
    fillers = "LMPVXZKWQFTJ"
    fi = 0
    for r in range(7):
        for cc in range(7):
            if grid[r][cc] is None:
                grid[r][cc] = fillers[fi % len(fillers)]
                fi += 1
    KEY.append(("Page 6 · Name & Rhyming Word Search", ans))

    checklist = [
        ("RUDHRA", "→", "engine"),
        ("KSHEERA", "→", None),
        ("CAT", "→", "cat"),
        ("HAT", "→", "hat"),
        ("BUG", "↓", "bug"),
        ("RUG", "↓", "rug"),
        ("SUN", "↓", "sun"),
        ("RUN", "↓", "run"),
    ]

    def draw(c, W, H):
        y = k_header(c, W, H, "Word Puzzle · Names & Rhymes", "Name & Rhyme Word Hunt!",
                     f"Find {NAME.upper()}, {SISTER.upper()}, and 3 rhyming pairs! Every word goes straight across "
                     "(→) or down (↓) and starts on a shaded dotted box.", "bulb")
        cell = 50
        gx, gy = 22, y - 10
        for r in range(7):
            text(c, gx - 12, gy - (r + 0.5) * cell - 4, str(r + 1), 9, B, GRAY, "c")
            for cc in range(7):
                st = (r, cc) in starts
                tile_box(c, gx + cc * cell + 2, gy - (r + 1) * cell + 2, cell - 4, cell - 4,
                         grid[r][cc], (cell - 4) * 0.58, shaded=st, dot=st)

        rx = gx + 7 * cell + 12
        rw = W - rx
        rh = 7 * cell
        card(c, rx, gy - rh, rw, rh, T)
        text(c, rx + rw / 2, gy - 20, "Find & Check ☐", 14, B, INK, "c")
        step = (rh - 34) / len(checklist)
        for i, (w, arr, ic) in enumerate(checklist):
            cy = gy - 44 - i * step
            c.setStrokeColor(INK)
            c.setLineWidth(1.1)
            c.rect(rx + 8, cy - 5, 12, 12, stroke=1, fill=0)
            text(c, rx + 25, cy - 3, w, 13 if len(w) > 5 else 15, B, INK)
            text(c, rx + rw - 38, cy - 3, arr, 12, B, GRAY, "c")
            if ic:
                ICONS[ic](c, rx + rw - 17, cy + 1, 22)

        bh = gy - rh - 50
        card(c, 0, 36, W, bh, T)
        text(c, 14, 36 + bh - 22, f"Bonus 1: Write your name in the boxes!", 12, B, INK)
        for k, ch in enumerate(NAME.upper()):
            tile_box(c, 14 + k * 46, 36 + bh - 70, 40, 42, ch if k == 0 else "", 26, trace=(k == 0))
        ICONS["solar"](c, W - 54, 36 + bh - 46, 56)
        text(c, 14, 76, "Bonus 2: Write your favorite rhyming pair from the puzzle:", 11.5, B, INK)
        primary_line(c, 14, 44, 218, 22)
        text(c, 270, 49, "rhymes with", 10.5, B, GRAY, "c")
        primary_line(c, 322, 44, W - 16, 22)
        k_footer(c, W)
    return draw


# ================================================================= 2. OPPOSITES (2 PAGES)
def draw_opp_icon(c, kind, x, y, s):
    if kind == "in_box":
        ICONS["box"](c, x, y - s * 0.14, s * 0.78)
        ICONS["cat"](c, x - s * 0.05, y + s * 0.24, s * 0.46)
    elif kind == "out_box":
        ICONS["box"](c, x - s * 0.24, y - s * 0.08, s * 0.58)
        ICONS["cat"](c, x + s * 0.26, y - s * 0.10, s * 0.48)
    elif kind == "up_jet":
        ICONS["jet"](c, x - 6, y, s * 0.72)
        arrow(c, x + s * 0.34, y - s * 0.28, x + s * 0.34, y + s * 0.28, INK, 2.2)
    elif kind == "down_umb":
        ICONS["umbrella"](c, x - 6, y, s * 0.72)
        arrow(c, x + s * 0.34, y + s * 0.28, x + s * 0.34, y - s * 0.28, INK, 2.2)
    else:
        ICONS[kind](c, x, y, s * 0.85)


def op1_opposites_match():
    left = [
        ("day", "sun"),
        ("hot", "hot"),
        ("happy", "happy"),
        ("in", "in_box"),
        ("up", "up_jet"),
    ]
    right = [
        ("cold", "snowflake"),
        ("night", "moon"),
        ("out", "out_box"),
        ("down", "down_umb"),
        ("sad", "sad"),
    ]
    KEY.append(("Page 7 · Opposites 1: Day & Night Match", [
        "day ↔ night", "hot ↔ cold", "happy ↔ sad", "in ↔ out", "up ↔ down",
    ]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Opposites 1 · Day & Night", "Opposites Match! (Day ↔ Night)",
                     "Opposites mean completely different things—like DAY and NIGHT! Trace every word, "
                     "talk about the pictures, and draw a wire connecting each opposite pair.", "moon")
        rh = (y - 38) / len(left)
        for i, (w1, ic1) in enumerate(left):
            w2, ic2 = right[i]
            cy = y - i * rh - rh / 2
            card(c, 6, cy - 38, 198, 76, T)
            draw_opp_icon(c, ic1, 48, cy, 58)
            trace_word_line(c, 138, cy - 7, w1, 25)
            plug(c, 218, cy)

            plug(c, W - 218, cy)
            card(c, W - 204, cy - 38, 198, 76, T)
            trace_word_line(c, W - 138, cy - 7, w2, 25)
            draw_opp_icon(c, ic2, W - 48, cy, 58)
        k_footer(c, W)
    return draw


def op2_opposite_detective():
    KEY.append(("Page 8 · Opposites 2: Opposite Detective", [
        "Part A: Draw a moon and stars in the NIGHT box!",
        "1. FAST = jet (circle), SLOW = bug (X)",
        "2. BIG = bus (circle), SMALL = mouse (X)",
        "3. FULL = left plate with cookies (circle), EMPTY = right blank plate (X)",
        "4. WET = umbrella with rain (circle), DRY = sun (X)",
    ]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Opposites 2 · Draw & Circle", "Opposite Detective!",
                     "In Part A, draw the NIGHT sky opposite DAY. In Part B, trace both opposite words, "
                     "CIRCLE the first word's picture, and put an X on its opposite!", "sun")
        # Part A: DAY vs NIGHT side-by-side drawing boxes!
        ah = 152
        cw = W / 2
        # Left = DAY
        card(c, 3, y - ah, cw - 6, ah, T)
        text(c, 14, y - 22, "DAY  (bright sun!)", 14, B, INK)
        ICONS["sun"](c, cw / 2 + 10, y - 46, 52)
        ICONS["hut"](c, 64, y - ah + 56, 62)
        ICONS["tree"](c, cw - 58, y - ah + 58, 56)
        trace_word_line(c, cw / 2, y - ah + 12, "day", 20)

        # Right = NIGHT (Rudhra draws moon & stars!)
        card(c, cw + 3, y - ah, cw - 6, ah, T)
        text(c, cw + 14, y - 22, "NIGHT  (draw moon & stars!)", 13.5, B, INK)
        ICONS["hut"](c, cw + 64, y - ah + 56, 62)
        ICONS["tree"](c, cw + cw - 58, y - ah + 58, 56)
        trace_word_line(c, cw + cw / 2, y - ah + 12, "night", 20)
        y -= ah + 10

        # Part B: 4 cards
        cards = [
            ("1. Circle FAST.  Put X on SLOW.", "fast", "slow", "jet", "bug"),
            ("2. Circle BIG.   Put X on SMALL.", "big", "small", "bus", "mouse"),
            ("3. Circle FULL.  Put X on EMPTY.", "full", "empty", "full_plate", "empty_plate"),
            ("4. Circle WET.   Put X on DRY.", "wet", "dry", "wet_umb", "sun"),
        ]
        ch = (y - 34) / 2
        for idx, (prompt, w1, w2, ic1, ic2) in enumerate(cards):
            r, k = divmod(idx, 2)
            bx, top = k * cw, y - r * ch
            card(c, bx + 3, top - ch + 5, cw - 6, ch - 8, T)
            text(c, bx + 10, top - 19, prompt, 10.8, B, INK)
            for j, (ic, w) in enumerate(((ic1, w1), (ic2, w2))):
                px = bx + 68 + j * 130
                py = top - ch / 2 + 4
                if ic == "full_plate":
                    plate(c, px, py, 28)
                    for dx, dy in ((-10, 7), (10, 7), (0, -8), (-11, -7), (11, -7)):
                        cookie(c, px + dx, py + dy, 6)
                elif ic == "empty_plate":
                    plate(c, px, py, 28)
                elif ic == "wet_umb":
                    ICONS["umbrella"](c, px, py - 4, 52)
                    for rdx in (-16, -4, 8, 18):
                        c.line(px + rdx, py + 28, px + rdx - 3, py + 21)
                elif ic == "mouse":
                    ICONS["mouse"](c, px, py, 32)
                elif ic == "bus":
                    ICONS["bus"](c, px, py, 68)
                else:
                    ICONS[ic](c, px, py, 56)
                trace_word_line(c, px, top - ch + 16, w, 17)
        k_footer(c, W)
    return draw


# ================================================================= 3. COMPARISON WORDS (2 PAGES)
def cmp1_big_bigger_biggest():
    KEY.append(("Page 9 · Comparisons 1: Big, Bigger, Biggest!", [
        "Row 1: Trace big, bigger, biggest under the 3 buses.",
        "Row 2 (dogs): Circle the middle dog (BIGGEST), put a star by the left dog (BIGGER).",
        "Row 3 (cars): Circle the middle tiny car (SMALLEST), color the right medium car (SMALLER/BIGGER).",
        "Row 4 (boxes): Draw an even bigger box in spot #3!",
    ]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Comparison Words 1 · Size", "Big, Bigger, Biggest!",
                     "When we compare three things, we add -ER and -EST: big → bigger → biggest! "
                     "Read each row together, trace the words, and follow the detective direction.", "bus")
        rh = (y - 36) / 4

        # Row 1: Worked & Trace Row (buses in order: 36, 58, 84)
        top = y
        card(c, 0, top - rh + 5, W, rh - 8, T)
        text(c, 12, top - 19, "1. Point and read! Trace the three size words from small to biggest:", 11, B, INK)
        for k, (sz, lbl) in enumerate(((38, "big"), (60, "bigger"), (88, "biggest"))):
            cx = 92 + k * 175
            by = top - rh + 42
            ICONS["bus"](c, cx, by + sz * 0.36, sz)
            trace_word_line(c, cx, top - rh + 15, lbl, 19)

        # Row 2: Dogs out of order (medium=56, BIGGEST=84, small=34)
        top = y - rh
        card(c, 0, top - rh + 5, W, rh - 8, T)
        text(c, 12, top - 19, "2. Look at the 3 dogs! CIRCLE the BIGGEST dog. Put a ★ by the BIGGER dog:",
             10.8, B, INK)
        for k, (sz, lbl) in enumerate(((56, "bigger"), (84, "biggest"), (34, "big"))):
            cx = 92 + k * 175
            by = top - rh + 40
            ICONS["dog"](c, cx, by + sz * 0.38, sz)
            trace_word_line(c, cx, top - rh + 14, lbl, 18)

        # Row 3: Small, Smaller, Smallest with cars (78, 32, 54)
        top = y - 2 * rh
        card(c, 0, top - rh + 5, W, rh - 8, T)
        text(c, 12, top - 19, "3. Small, smaller, smallest! CIRCLE the SMALLEST car. Color the SMALLER car:",
             11, B, INK)
        for k, (sz, lbl) in enumerate(((80, "small"), (34, "smallest"), (54, "smaller"))):
            cx = 92 + k * 175
            by = top - rh + 40
            ICONS["car"](c, cx, by + sz * 0.36, sz)
            trace_word_line(c, cx, top - rh + 14, lbl, 18)

        # Row 4: Draw your own BIGGEST box!
        top = y - 3 * rh
        card(c, 0, top - rh + 5, W, rh - 8, T)
        text(c, 12, top - 19, "4. Your turn! Here is a BIG box and a BIGGER box. Draw the BIGGEST box in #3!",
             11, B, INK)
        for k, (sz, lbl) in enumerate(((36, "big"), (58, "bigger"), (0, "biggest"))):
            cx = 92 + k * 175
            by = top - rh + 40
            if sz > 0:
                ICONS["box"](c, cx, by + sz * 0.4, sz)
            else:
                c.setDash(3, 3)
                c.setStrokeColor(GRAY)
                c.roundRect(cx - 56, by - 2, 112, 76, 8, stroke=1, fill=0)
                c.setDash()
            trace_word_line(c, cx, top - rh + 14, lbl, 18)

        k_footer(c, W)
    return draw


def cmp2_long_and_tall():
    KEY.append(("Page 10 · Comparisons 2: Long/Longer/Longest & Tall/Taller/Tallest", [
        "Part A (Trains): Middle train = long (1 car), Top train = longer (3 cars), Bottom train = longest (5 cars, circle it!).",
        "Part B (Trees): Left = tall, Middle = taller, Right = tallest (color it!).",
        "Part B (Towers): Left = 4 blocks (taller), Middle = 6 blocks (tallest, circle!), Right = 2 blocks (tall).",
    ]))

    def draw_len_train(c, x, y, n_cars):
        ICONS["engine"](c, x + 22, y + 18, 40)
        cw = 32
        for i in range(n_cars):
            cx = x + 48 + i * (cw + 5)
            c.setStrokeColor(INK)
            c.setLineWidth(1.4)
            c.setFillColor(SHADE if i % 2 else WHITE)
            c.roundRect(cx, y + 5, cw, 22, 4, stroke=1, fill=1)
            c.setFillColor(INK)
            c.circle(cx + 7, y + 3, 3.5, stroke=0, fill=1)
            c.circle(cx + cw - 7, y + 3, 3.5, stroke=0, fill=1)
        c.setStrokeColor(GRAY)
        c.setLineWidth(1.2)
        c.line(x, y - 1, x + 48 + n_cars * (cw + 5) + 8, y - 1)

    def draw(c, W, H):
        y = k_header(c, W, H, "Comparison Words 2 · Length & Height", "Long, Longer, Longest & Tall, Taller, Tallest!",
                     "Things going sideways are LONG → LONGER → LONGEST. Things standing up are TALL → TALLER → TALLEST!",
                     "tree")
        # Part A: 3 Trains (3 cars = longer, 1 car = long, 5 cars = longest)
        ah = 248
        card(c, 0, y - ah, W, ah, T)
        text(c, 12, y - 20, "A.  Trace the word for each train, then CIRCLE the LONGEST train!", 11.5, B, INK)
        trains = [(3, "longer"), (1, "long"), (5, "longest")]
        for idx, (nc, lbl) in enumerate(trains):
            ty = y - 78 - idx * 66
            draw_len_train(c, 18, ty, nc)
            trace_word_line(c, W - 78, ty + 8, lbl, 20)
        y -= ah + 12

        # Part B: Tall, Taller, Tallest (Trees on left card, Block Towers on right card!)
        bh = y - 36
        cw = W / 2
        card(c, 0, 36, cw - 4, bh, T)
        text(c, 10, y - 20, "B.  Trace, then COLOR the TALLEST tree!", 11, B, INK)
        ground = 74
        c.setStrokeColor(GRAY)
        c.line(14, ground, cw - 18, ground)
        for k, (sz, lbl) in enumerate(((46, "tall"), (72, "taller"), (104, "tallest"))):
            tx = 46 + k * 84
            # tree icon bottom is at -44*u -> center at ground + 44*(sz/100)
            ICONS["tree"](c, tx, ground + 0.44 * sz, sz)
            trace_word_line(c, tx, 48, lbl, 16)

        card(c, cw + 4, 36, cw - 4, bh, T)
        text(c, cw + 14, y - 20, "C.  Trace, then CIRCLE the TALLEST tower!", 10.8, B, INK)
        c.setStrokeColor(GRAY)
        c.line(cw + 18, ground, W - 14, ground)
        for k, (nb, lbl) in enumerate(((4, "taller"), (6, "tallest"), (2, "tall"))):
            tx = cw + 50 + k * 84
            for b_i in range(nb):
                c.setStrokeColor(INK)
                c.setLineWidth(1.3)
                c.setFillColor(SHADE if b_i % 2 else WHITE)
                c.rect(tx - 15, ground + b_i * 18, 30, 18, stroke=1, fill=1)
            trace_word_line(c, tx, 48, lbl, 16)
        k_footer(c, W)
    return draw


# ================================================================= 4. ADDITIONS (3 PAGES)
def add1_train_cars():
    probs = [(2, 1), (2, 2), (3, 2), (4, 1), (3, 3), (4, 3), (5, 3)]
    KEY.append(("Page 11 · Additions 1: Couple the Train Cars", [f"{a} + {b} = {a + b}" for a, b in probs]))

    def draw_coupled(c, x, y, n1, n2):
        ICONS["engine"](c, x + 20, y + 17, 38)
        cw = 23
        cx = x + 44
        for _ in range(n1):
            c.setStrokeColor(INK)
            c.setLineWidth(1.4)
            c.setFillColor(WHITE)
            c.roundRect(cx, y + 5, cw, 21, 4, stroke=1, fill=1)
            c.setFillColor(INK)
            c.circle(cx + 6, y + 3, 3.2, stroke=0, fill=1)
            c.circle(cx + cw - 6, y + 3, 3.2, stroke=0, fill=1)
            cx += cw + 4
        text(c, cx + 5, y + 10, "+", 15, B, INK, "c")
        cx += 14
        for _ in range(n2):
            c.setStrokeColor(INK)
            c.setLineWidth(1.4)
            c.setFillColor(SHADE)
            c.roundRect(cx, y + 5, cw, 21, 4, stroke=1, fill=1)
            c.setFillColor(INK)
            c.circle(cx + 6, y + 3, 3.2, stroke=0, fill=1)
            c.circle(cx + cw - 6, y + 3, 3.2, stroke=0, fill=1)
            cx += cw + 4
        c.setStrokeColor(GRAY)
        c.line(x, y - 1, cx, y - 1)

    def draw(c, W, H):
        y = k_header(c, W, H, "Additions 1 · Picture Adding", "Couple the Train Cars! (+)",
                     "Adding (+) means putting groups TOGETHER! Count the white cars, count the shaded cars "
                     "joining them, and write how many cars in all.", "engine")
        rh = (y - 36) / len(probs)
        for i, (a, b) in enumerate(probs):
            top = y - i * rh
            card(c, 0, top - rh + 4, W, rh - 7, T)
            text(c, 10, top - rh / 2 - 5, f"{i + 1}.", 14, B, GRAY)
            draw_coupled(c, 30, top - rh / 2 - 12, a, b)
            ex, ey = W - 186, top - rh / 2 - 8
            if i < 5:
                expr(c, ex, ey, [a, "+", b, "=", BOX], 19, 40)
            else:
                expr(c, ex - 24, ey, [BOX, "+", BOX, "=", BOX], 17, 34)
        k_footer(c, W)
    return draw


def add2_solar_make10():
    given = [5, 6, 8, 7, 4, 9]
    KEY.append(("Page 12 · Additions 2: Solar Panel Make-10", [f"{n} + {10 - n} = 10" for n in given]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Additions 2 · Make 10", "Charge the Solar Panels to 10!",
                     "Every solar panel has 10 boxes (a ten-frame). Count the suns, draw circles in the empty "
                     "boxes until all 10 are full, and write how many MORE you added!", "solar")
        cw, ch = W / 2, (y - 36) / 3
        for i, n in enumerate(given):
            r, k = divmod(i, 2)
            x, top = k * cw, y - r * ch
            card(c, x + 4, top - ch + 6, cw - 8, ch - 10, T)
            text(c, x + 14, top - 21, f"Panel {i + 1}", 12, B, INK)
            cell = 38
            fx = x + (cw - 5 * cell) / 2
            fy = top - 32
            c.setStrokeColor(INK)
            c.setLineWidth(2)
            c.rect(fx, fy - 2 * cell, 5 * cell, 2 * cell, stroke=1, fill=0)
            for idx in range(10):
                rr, cc = divmod(idx, 5)
                bx, by = fx + cc * cell, fy - (rr + 1) * cell
                c.setLineWidth(1)
                c.rect(bx, by, cell, cell, stroke=1, fill=0)
                if idx < n:
                    ICONS["sun"](c, bx + cell / 2, by + cell / 2, cell * 0.76)
            expr(c, x + 44, top - ch + 20, [n, "+", BOX, "= 10"], 18, 42)
        k_footer(c, W)
    return draw


def draw_hop_line(c, x, y, w, start_v, hops, forward=True):
    unit = w / 10.0
    c.setStrokeColor(INK)
    c.setLineWidth(1.4)
    c.line(x - 4, y, x + w + 4, y)
    for v in range(11):
        xx = x + v * unit
        c.line(xx, y - 5, xx, y + 5)
        text(c, xx, y - 18, str(v), 11, B if v == start_v else R, INK, "c")
    # Circle starting number
    c.circle(x + start_v * unit, y - 14, 9, stroke=1, fill=0)
    step = 1 if forward else -1
    cur = start_v
    for _ in range(hops):
        nxt = cur + step
        x0, x1 = x + cur * unit, x + nxt * unit
        p = c.beginPath()
        p.moveTo(x0, y + 4)
        p.curveTo(x0, y + 24, x1, y + 24, x1, y + 5)
        c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(INK)
        a = c.beginPath()
        a.moveTo(x1, y + 4)
        a.lineTo(x1 - 3.5, y + 10)
        a.lineTo(x1 + 3.5, y + 10)
        a.close()
        c.drawPath(a, stroke=0, fill=1)
        cur = nxt


def add3_hops_and_circuits():
    hops = [(3, 2), (4, 3), (5, 4)]
    circuits = [(2, 3, 5), (4, 2, 6), (5, 3, 8), (6, 3, 9)]
    KEY.append(("Page 13 · Additions 3: Number-Line Hops & Missing Batteries",
                [f"{a} + {b} = {a + b}" for a, b in hops]
                + [f"Missing battery: {b} ({a} + {b} = {tot})" for a, b, tot in circuits]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Additions 3 · Hops & Puzzles", "Number-Line Hops & Bulb Circuits (+)",
                     "In Part A, start on the circled number and hop FORWARD to add! In Part B, figure out "
                     "what number is hiding in the empty battery to light the bulb.", "bulb")
        text(c, 0, y - 12, "A.  Follow the forward hops and write where you land!", 12, B, INK)
        y -= 20
        for a, b in hops:
            card(c, 0, y - 68, W, 64, T)
            draw_hop_line(c, 22, y - 38, 330, a, b, forward=True)
            expr(c, 382, y - 42, [a, "+", b, "=", BOX], 18, 40)
            y -= 74

        y -= 4
        text(c, 0, y - 10, "B.  Power the Bulb! Write the missing number in the empty battery.", 12, B, INK)
        y -= 18
        cw, ch = W / 2, (y - 34) / 2
        for i, (a, b, tot) in enumerate(circuits):
            r, k = divmod(i, 2)
            bx, top = k * cw, y - r * ch
            card(c, bx + 3, top - ch + 5, cw - 6, ch - 8, T)
            b1x, b1y = bx + 24, top - 50
            b2x, b2y = bx + 24, top - ch + 16
            bulbx, bulby = bx + 146, top - ch / 2 + 2
            c.setStrokeColor(INK)
            c.setLineWidth(1.8)
            c.line(b1x + 42, b1y + 18, bulbx - 24, bulby + 4)
            c.line(b2x + 42, b2y + 18, bulbx - 24, bulby - 4)
            tile_box(c, b1x, b1y, 42, 36, str(a), 20)
            tile_box(c, b2x, b2y, 42, 36, "", 20)
            c.setFillColor(SHADE)
            c.circle(bulbx, bulby, 24, stroke=1, fill=1)
            text(c, bulbx, bulby - 8, str(tot), 22, B, INK, "c")
            text(c, bx + 184, bulby - 5, f"{a} + ? = {tot}", 13.5, B, GRAY)
        k_footer(c, W)
    return draw


# ================================================================= 5. SUBTRACTIONS (3 PAGES)
def sub1_parking_lot():
    probs = [(5, 2, "car"), (6, 1, "bus"), (6, 3, "van"), (7, 3, "car"), (8, 4, "jet"), (9, 5, "bus")]
    KEY.append(("Page 14 · Subtractions 1: Drive-Away Parking Lot",
                [f"{a} − {b} = {a - b}" for a, b, _ in probs]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Subtractions 1 · Taking Away", "Drive Away! Subtraction (−)",
                     "Subtracting (−) means TAKING AWAY! Cross out (X) the vehicles that drive away, then "
                     "count how many are still left in the parking lot. (#1 is started for you!)", "car")
        cw, ch = W / 2, (y - 36) / 3
        for i, (tot, sub, ic) in enumerate(probs):
            r, k = divmod(i, 2)
            x, top = k * cw, y - r * ch
            card(c, x + 4, top - ch + 6, cw - 8, ch - 10, T)
            text(c, x + 14, top - 21, f"{i + 1}.  {tot} parked. Cross out {sub}.", 11.5, B, INK)
            sx, sy = x + 22, top - 52
            for m in range(tot):
                mr, mc = divmod(m, 5)
                px, py = sx + mc * 46 + 14, sy - mr * 44
                ICONS[ic](c, px, py, 36)
                if i == 0 and m >= tot - sub:
                    c.setStrokeColor(GRAY)
                    c.setLineWidth(2)
                    c.line(px - 14, py - 12, px + 14, py + 12)
                    c.line(px - 14, py + 12, px + 14, py - 12)
            expr(c, x + 46, top - ch + 20, [tot, "−", sub, "=", BOX], 19, 44)
        k_footer(c, W)
    return draw


def sub2_hops_and_cookies():
    hops = [(7, 3), (9, 4), (10, 6)]
    snacks = [(6, 2), (8, 3), (7, 5), (10, 4)]
    KEY.append(("Page 15 · Subtractions 2: Hop-Back Lines & Cookie Plates",
                [f"{a} − {b} = {a - b}" for a, b in hops]
                + [f"{a} − {b} = {a - b}" for a, b in snacks]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Subtractions 2 · Hop Back", "Hop Backwards & Cookie Take-Away (−)",
                     "To subtract on a number line, start on the big number and hop BACKWARDS toward 0!", "jet")
        text(c, 0, y - 12, "A.  Start on the circled number, hop BACKWARDS, and write where you land!", 11.5, B, INK)
        y -= 20
        for a, b in hops:
            card(c, 0, y - 68, W, 64, T)
            draw_hop_line(c, 22, y - 38, 330, a, b, forward=False)
            expr(c, 382, y - 42, [a, "−", b, "=", BOX], 18, 40)
            y -= 74

        y -= 4
        text(c, 0, y - 10, "B.  Yum! Cross out the cookies that get eaten, and write how many are left!", 11.5, B, INK)
        y -= 18
        cw, ch = W / 2, (y - 34) / 2
        for i, (tot, sub) in enumerate(snacks):
            r, k = divmod(i, 2)
            bx, top = k * cw, y - r * ch
            card(c, bx + 3, top - ch + 5, cw - 6, ch - 8, T)
            text(c, bx + 12, top - 18, f"{i + 1}.  {tot} cookies, eat {sub}:", 11, B, INK)
            cookie_rows(c, bx + 18, top - 28, tot, r=7.5, gap=21, per_row=5)
            expr(c, bx + 135, top - ch / 2 - 8, [tot, "−", sub, "=", BOX], 17, 38)
        k_footer(c, W)
    return draw


def sub3_mixed_stories_and_code():
    stories = [
        ("3 buses at the stop. 2 MORE buses drive up!", "bus", 3, "+", 2, 5),
        ("6 apples on the tree. 2 apples FALL DOWN!", "apple", 6, "−", 2, 4),
        ("4 cats in a room. 3 MORE cats run in!", "cat", 4, "+", 3, 7),
        ("8 bugs on a log. 3 bugs CRAWL AWAY!", "bug", 8, "−", 3, 5),
    ]
    code = [
        ("S", "2 + 2 =", 4),
        ("U", "6 − 1 =", 5),
        ("P", "3 + 3 =", 6),
        ("E", "9 − 2 =", 7),
        ("R", "5 + 3 =", 8),
    ]
    KEY.append(("Page 16 · Mixed + and − Picture Stories & Code",
                [f"{a} {op} {b} = {ans}" for _, _, a, op, b, ans in stories]
                + ["Secret code: 4=S, 5=U, 6=P, 7=E, 8=R → SUPER!"]))

    def draw(c, W, H):
        y = k_header(c, W, H, "Add & Subtract Together", "Holiday Math Stories & Secret Code!",
                     "Read each short picture story together: MORE coming means + (add); leaving or falling "
                     "means − (subtract)!", "star" if "star" in ICONS else "sun")
        cw, ch = W / 2, 108
        for i, (txt_s, ic, a, op, b, _) in enumerate(stories):
            r, k = divmod(i, 2)
            bx, top = k * cw, y - r * ch
            card(c, bx + 3, top - ch + 5, cw - 6, ch - 8, T)
            para(c, bx + 10, top - 17, f"{i + 1}. {txt_s}", cw - 20, 10, leading=13)
            for m in range(a if op == "−" else a + b):
                ICONS[ic](c, bx + 20 + m * 28, top - 52, 24)
            expr(c, bx + 38, top - ch + 16, [a, op, b, "=", BOX], 17, 38)
        y -= 2 * ch + 8

        # Secret Math Code at bottom: spells SUPER!
        bh = y - 36
        card(c, 0, 36, W, bh, T, fill=True)
        text(c, W / 2, y - 20, "★ Final Boss Puzzle! Solve each math clue, then write its letter to crack the word!",
             11.5, B, INK, "c")
        step = (W - 16) / len(code)
        for k, (ltr, eq, _) in enumerate(code):
            cx = 8 + k * step + step / 2
            card(c, cx - 49, y - 92, 98, 56, T)
            text(c, cx, y - 58, f"{ltr}:  {eq} __", 10.8, B, INK, "c")
            text(c, cx, y - 78, "(solve)", 8.5, R, GRAY, "c")

        text(c, W / 2, 134, "Match each number below to its letter above and read your prize word!", 11, B, GRAY, "c")
        # 5 answer boxes for 4, 5, 6, 7, 8 -> S U P E R !
        bx0 = W / 2 - (5 * 62) / 2
        for k, (_, _, val) in enumerate(code):
            tile_box(c, bx0 + k * 62, 66, 52, 50, "", 30)
            text(c, bx0 + k * 62 + 26, 48, str(val), 13.5, B, INK, "c")
        ICONS["bulb"](c, 58, 92, 60)
        ICONS["engine"](c, W - 58, 92, 60)
        k_footer(c, W)
    return draw


def certificate(c, W, H):
    c.setStrokeColor(INK)
    c.setLineWidth(4)
    c.roundRect(10, 60, W - 20, H - 120, 20, stroke=1, fill=0)
    c.setLineWidth(1.2)
    c.roundRect(22, 72, W - 44, H - 144, 14, stroke=1, fill=0)
    for k, nm in enumerate(("engine", "sun", "moon", "bus")):
        ICONS[nm](c, 108 + k * 108, H - 150, 76)
    text(c, W / 2, H - 235, "Holiday Certificate of", 22, R, INK, "c")
    text(c, W / 2, H - 285, "Super Reader & Math Builder", 33, B, INK, "c")
    text(c, W / 2, H - 340, "proudly awarded to", 15, R, GRAY, "c")
    text(c, W / 2, H - 400, NAME, 48, B, INK, "c")
    for i, ln in enumerate(["for reading rhyming words, spotting opposites & big-bigger-biggest,",
                            "finding hidden names, and solving addition & subtraction puzzles!"]):
        text(c, W / 2, H - 446 - i * 19, ln, 12, R, INK, "c")
    write_line(c, 70, H - 545, 250)
    write_line(c, W - 250, H - 545, W - 70)
    text(c, 160, H - 563, "Holiday Date", 10.5, R, GRAY, "c")
    text(c, W - 160, H - 563, "Signed", 10.5, R, GRAY, "c")
    for k in range(5):
        star_outline(c, W / 2 - 100 + k * 50, 120, 15)


def build():
    pages = [
        rw1_rhyme_wire_up(),
        rw2_rhyme_ladders(),
        rw3_silly_rhymes(),
        rw4_name_and_rhyme_search(),
        op1_opposites_match(),
        op2_opposite_detective(),
        cmp1_big_bigger_biggest(),
        cmp2_long_and_tall(),
        add1_train_cars(),
        add2_solar_make10(),
        add3_hops_and_circuits(),
        sub1_parking_lot(),
        sub2_hops_and_cookies(),
        sub3_mixed_stories_and_code(),
    ]
    story = [Page(cover)] + trip_guide() + [Page(p) for p in pages] + [Page(certificate)] + key_story()
    build_pdf(OUT, f"{NAME}'s Kindergarten Holiday Workbook", story)


if __name__ == "__main__":
    build()
