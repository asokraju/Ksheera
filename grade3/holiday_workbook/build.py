#!/usr/bin/env python3
"""Grade 3 · Ksheera's Holiday Workbook (100% Black-and-White Travel Edition).

Covers five core Grade 3 pillars requested for the holiday trip:
  1. Reading Comprehension (4 varied passages: Mystery, Science, Folktale, Engineering)
  2. Multiplication (2-digit × 1-digit break-apart boxes, ×10s, Cross-Product logic grids, fluency)
  3. Division (Mystery missing numbers, fact families, fair-share leftovers, secret-code joke)
  4. Factors (Factor Rainbows, rectangle builders, Prime detective, Factor Bugs & logic riddles)
  5. Word Problems (1-step × vs ÷, 2-step holiday trip & market problems, real-world factor grouping)

Run:  python3 build.py   ->  Ksheeras_Grade3_Holiday_Workbook.pdf
"""
import math
import os
import random
import sys

os.environ.setdefault("KID_BW", "1")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from common.printkit import *  # noqa: E402,F401,F403
from common.icons import ICONS  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Ksheeras_Grade3_Holiday_Workbook.pdf")
NAME = "Ksheera"
BROTHER = "Rudhra"
SHADE = colors.HexColor("#F2F2F2")
T = TH[1]


# ---------------------------------------------------------------- helpers
def ruled_lines(c, x, top_y, w, n, gap=21):
    c.setStrokeColor(GRAY)
    c.setLineWidth(0.7)
    for i in range(n):
        yy = top_y - (i + 1) * gap
        c.line(x, yy, x + w, yy)
    return top_y - n * gap


def choice_row(c, x, y, opts, width, size=9.8):
    step = width / len(opts)
    for k, opt in enumerate(opts):
        ox = x + k * step
        c.setStrokeColor(INK)
        c.setLineWidth(1)
        c.circle(ox + 5.5, y + 3.5, 4.8, stroke=1, fill=0)
        text(c, ox + 14, y, opt, size, R, INK)


def g3_header(c, W, H, tag, title, instr=None, icon_name=None):
    c.setLineWidth(1.7)
    c.setStrokeColor(INK)
    c.setFillColor(WHITE)
    c.roundRect(0, H - 56, W, 56, 10, stroke=1, fill=1)
    text(c, 14, H - 18, f"{NAME.upper()}'S HOLIDAY WORKBOOK · {tag.upper()}", 9, B, GRAY)
    tsz = 20.0
    while stringWidth(title, B, tsz) > W - 82 and tsz > 14:
        tsz -= 0.5
    text(c, 14, H - 45, title, tsz, B, INK)
    if icon_name:
        ICONS[icon_name](c, W - 34, H - 28, 42)
    else:
        text(c, W - 14, H - 45, "☆", 22, B, INK, "r")
    y = H - 72
    if instr:
        y = para(c, 0, y, instr, W, 10.5, leading=14)
    return y - 4


def g3_footer(c, W, total=None):
    c.setStrokeColor(GRAY)
    c.setLineWidth(0.6)
    c.line(0, 24, W, 24)
    left = f"Score: ______ / {total}    ☆" if total else "Color the star when finished!   ☆"
    text(c, 0, 8, left, 10, B, INK)
    text(c, W, 8, "Parent check  ☐", 10, B, INK, "r")


def factor_pairs(n):
    out = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            out.append((d, n // d))
        d += 1
    return out


def all_factors(n):
    s = set()
    for a, b in factor_pairs(n):
        s.add(a)
        s.add(b)
    return sorted(s)


# ---------------------------------------------------------------- COVER & GUIDE
def cover(c, W, H):
    c.setStrokeColor(INK)
    c.setLineWidth(2.2)
    c.setFillColor(WHITE)
    c.roundRect(2, H - 186, W - 4, 182, 18, stroke=1, fill=1)
    c.setLineWidth(0.8)
    c.roundRect(8, H - 180, W - 16, 170, 14, stroke=1, fill=0)

    text(c, W / 2, H - 54, f"{NAME}'s Holiday", 30, B, INK, "c")
    text(c, W / 2, H - 102, "Reading & Math Explorer", 35, B, INK, "c")
    text(c, W / 2, H - 136, "Reading Comprehension · Multiplication · Division · Factors · Word Problems",
         11, B, GRAY, "c")
    text(c, W / 2, H - 160, "3rd Grade / Age 8 · Black & White Travel Edition", 11.5, R, INK, "c")

    # Passport Card
    py = H - 210
    ph = 148
    card(c, 36, py - ph, W - 72, ph, T)
    text(c, W / 2, py - 24, "HOLIDAY TRIP PASSPORT", 13, B, INK, "c")
    ICONS["map"](c, 96, py - 84, 76)
    write_line(c, 160, py - 54, W - 60, "Explorer:", 11.5)
    text(c, 232, py - 52, NAME, 14, B, GRAY)
    write_line(c, 160, py - 86, W - 60, "Trip Destination:", 11.5)
    write_line(c, 160, py - 118, 340, "Dates:", 11.5)
    write_line(c, 355, py - 118, W - 60, "Pages Done:", 11.5)

    # 5 Subject Badges
    iy = H - 432
    topics = [
        ("pen", "Reading", "4 Stories"),
        ("ten", "Multiply", "Boxes & Grids"),
        ("bulb", "Divide", "Clues & Codes"),
        ("solar", "Factors", "Rainbows & Bugs"),
        ("bag", "Stories", "1 & 2-Step Math"),
    ]
    for k, (ic, h1, h2) in enumerate(topics):
        cx = 56 + k * 107
        card(c, cx - 44, iy - 52, 88, 96, T, radius=10)
        ICONS[ic](c, cx, iy + 8, 48)
        text(c, cx, iy - 30, h1, 10.5, B, INK, "c")
        text(c, cx, iy - 44, h2, 8.5, R, GRAY, "c")

    # Mission Tracker Table at bottom
    card(c, 0, 26, W, 142, T, fill=True, radius=12)
    text(c, W / 2, 148, "Holiday Mission Checklist (Pick any page in any order!)", 12.5, B, INK, "c")
    missions = [
        "☐  p. 3  Mystery of Dining Car 4",
        "☐  p. 4  Octopus & Crow Engineers",
        "☐  p. 5  The Clever Weighing Stone",
        "☐  p. 6  How Lighthouses Talk at Sea",
        "☐  p. 7  Break-Apart & Tens Multiplication",
        "☐  p. 8  Cross-Product Puzzle Squares",
        "☐  p. 9  Division Detective & Leftovers",
        "☐  p. 10 Secret-Code × and ÷ Riddle",
        "☐  p. 11 Factor Rainbows & Primes",
        "☐  p. 12 Factor Bugs & Who-Am-I Riddles",
        "☐  p. 13 × or ÷? Holiday Word Problems",
        "☐  p. 14 Two-Step Night-Market Stories",
        "☐  p. 15 Factor & Grouping Word Problems",
        "☐  p. 16 Holiday Explorer Certificate!",
    ]
    for i, item in enumerate(missions):
        r, k = divmod(i, 2)
        text(c, 22 + k * (W / 2 - 6), 127 - r * 14.5, item, 9.2, R, INK)


def trip_guide():
    s = [P(f"Holiday Guide for {NAME}'s Grown-Ups", "h1")]
    s.append(P(f"This 100% black-and-white workbook brings together five core 3rd-grade skills for <b>{NAME} "
               "(age 8)</b>—<b>Reading Comprehension, Multiplication, Division, Factors, and Word Problems</b>—"
               "in creative, travel-sized pages with zero timer stress."))
    s.append(P("Quick coaching tips for each section", "h2"))
    s += bullets([
        "<b>Reading Comprehension (Pages 3–6):</b> Ask <i>\"Which sentence proves your answer?\"</i> Have her "
        "underline the clue in the passage before writing. Two complete sentences on the written question is a "
        "great 3rd-grade habit.",
        "<b>Multiplication & Division (Pages 7–10):</b> Break big problems into friendly chunks "
        "(14 × 6 = 10 × 6 + 4 × 6 = 60 + 24 = 84), and treat division as a missing-factor mystery "
        "(54 ÷ 6 → 6 × ? = 54).",
        "<b>Factors (Pages 11–12):</b> Factors come in <b>pairs</b> that multiply to make a number. Start at "
        "1 × n, test 2, test 3, test 4... and stop as soon as the pairs meet in the middle! (For 12: 1×12, 2×6, "
        "3×4 → stop! All factors of 12 are 1, 2, 3, 4, 6, 12.)",
        "<b>Word Problems (Pages 13–15):</b> Have her picture the story first: <i>Do we know the groups AND how "
        "many in each (×), or do we know the total and need to split it equally (÷)?</i>"])
    s.append(P("4 Zero-Paper Travel Games for the Car, Plane, or Restaurant", "h2"))
    games = [
        ["Game", "How to play"],
        ["Factor Tennis", "Pick a rich number like 24, 36, or 48. Take turns naming one factor back and forth "
         "without repeating! Whoever names the last valid factor wins the point."],
        ["Division License Plates", "Spot a 2-digit number on a sign (like 42 or 56). Challenge her to name all "
         "the 1-digit numbers (2–9) that divide into it evenly!"],
        ["20 Questions: Story Edition", f"Pick an animal, invention, or place. {NAME} and {BROTHER} ask Yes/No "
         "questions to narrow down clues—just like a reading-comprehension detective."],
        ["Make-a-Story Problem", "Take turns inventing a 2-step math story about what you see right now "
         "(\"6 rows of 3 airplane seats, minus 4 empty seats...\")."],
    ]
    s.append(table(games, [145, FW - 145], T))
    s.append(PageBreak())
    return s


# ================================================================= 1. READING COMPREHENSION (4 PAGES)
def r1_mystery():
    pars = [
        "Snowflakes swirled past the windows of the Mountain Express as Ksheera and her little brother Rudhra "
        "stepped into Dining Car 4. On the polished counter sat Conductor Rao's gleaming brass whistle—until the "
        "lights flickered! From 2:02 to 2:14 PM, the train roared straight through the pitch-black Granite Tunnel. "
        "When the train burst back into daylight at 2:15 PM, the whistle had vanished!",
        "Conductor Rao asked the three passengers sitting nearest the counter what they had been doing:",
        "• Dr. Lin held up a mug. \"I was stirring marshmallows into my hot cocoa. Feel the spoon—it's still warm!\"",
        "• Maya held up her pad. \"I was sketching your conductor's cap from memory with my charcoal pencil.\" "
        "Dark grey smudges covered her thumb.",
        "• Mr. Finch adjusted his scarf. \"I never left my seat! From 2:05 to 2:12, I was staring out the window "
        "counting tall green pine trees flashing by in the bright afternoon sun.\"",
        "Ksheera smiled and tapped her notebook. \"Conductor Rao, I know who took the whistle!\"",
    ]
    KEY.append(("Page 3 · Reading 1: Mystery of Dining Car 4", [
        "1. B (shining brightly)",
        "2. Inside the pitch-black Granite Tunnel (from 2:02 to 2:14 PM)",
        "3. Mr. Finch! He claimed he counted pine trees in the bright sun from 2:05 to 2:12, "
        "but the train was inside a pitch-black tunnel from 2:02 to 2:14.",
        "4. C (Maya's grey thumb smudges matched sketching with a charcoal pencil)",
    ]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Reading Comprehension 1 · Fiction", "The Mystery of Dining Car 4",
                      "Read carefully like a detective. Underline clues in the story, then answer the questions.",
                      "engine")
        bh = 284
        card(c, 0, y - bh, W, bh, T, fill=True)
        yy = y - 16
        for p_txt in pars:
            yy = para(c, 12, yy, p_txt, W - 24, 9.9, leading=13.5) - 4
        y -= bh + 12

        text(c, 0, y, "1. What does the word \"gleaming\" mean in paragraph 1?", 10.5, B)
        choice_row(c, 14, y - 17, ["A. rusty and old", "B. shining brightly", "C. super loud", "D. tiny"], W - 20)
        y -= 38

        text(c, 0, y, "2. Where was the train between 2:02 PM and 2:14 PM?", 10.5, B)
        write_line(c, 14, y - 19, W)
        y -= 40

        text(c, 0, y, "3. Crack the Case! Who isn't telling the truth, and what clue in the text proves it?", 10.5, B)
        y = ruled_lines(c, 14, y - 5, W - 14, 3, 21) - 15

        text(c, 0, y, "4. Which detail supports Maya's alibi (story)?", 10.5, B)
        y -= 17
        choice_row(c, 14, y, ["A. Her cocoa spoon was warm.", "B. She wore a thick wool scarf."], W - 20)
        y -= 17
        choice_row(c, 14, y, ["C. Grey charcoal smudges covered her thumb.", "D. She sat in Car 7."], W - 20)
        g3_footer(c, W, 4)
    return draw


def r2_science():
    pars = [
        "When you think of engineers, you probably picture people wearing hard hats—not eight-armed ocean animals "
        "or forest birds! Yet scientists have discovered that both octopuses and New Caledonian crows are "
        "ingenious problem-solvers that use tools in the wild.",
        "Although an octopus has no bones at all, it has a remarkably large brain plus extra clusters of nerve "
        "cells inside every arm. In lab tests, octopuses twist open screw-top jars to grab snacks. Even better, "
        "divers in Indonesia watched the veined octopus gather empty coconut halves on the seafloor, stack them "
        "like bowls, carry them underneath its body, and snap them shut like portable armor when predators swim near!",
        "Thousands of miles away on Pacific islands, New Caledonian crows craft their own hooks. They snip twigs "
        "with their beaks, bend the ends, and poke them into narrow log holes to pull out insects. In a famous "
        "experiment, food floated deep inside a tall pitcher of water out of beak's reach. The crow dropped heavy "
        "pebbles in one by one until the water rose high enough to reach its prize!",
    ]
    KEY.append(("Page 4 · Reading 2: Nature's Secret Engineers", [
        "1. C (Both octopuses and crows are clever animals that use tools to solve problems.)",
        "2. B (clever and inventive)",
        "3. Coconut armor: Octopus | Drops pebbles to raise water: Crow | Uses tools: Both",
        "4. Open response explaining why carrying coconut shells is smart (planning ahead / protection from predators).",
    ]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Reading Comprehension 2 · Science", "Nature's Secret Engineers",
                      "Read this nonfiction passage about animal toolmakers, then answer each question.", "octopus")
        bh = 278
        card(c, 0, y - bh, W, bh, T, fill=True)
        yy = y - 16
        for p_txt in pars:
            yy = para(c, 12, yy, p_txt, W - 24, 9.9, leading=13.4) - 5
        y -= bh + 12

        text(c, 0, y, "1. What is the MAIN IDEA of this article?", 10.5, B)
        y -= 17
        choice_row(c, 14, y, ["A. Octopuses have no bones.", "B. Crows live on Pacific islands."], W - 20)
        y -= 17
        choice_row(c, 14, y, ["C. Both octopuses and crows use tools.",
                              "D. Coconuts sink in the sea."], W - 20)
        y -= 23

        text(c, 0, y, "2. In paragraph 1, what does \"ingenious\" mean?", 10.5, B)
        choice_row(c, 14, y - 17, ["A. frightened", "B. clever and inventive", "C. very noisy", "D. slow"], W - 20)
        y -= 35

        text(c, 0, y, "3. Compare & Contrast: Fill in the bubble for Octopus, Crow, or Both!", 10.5, B)
        y -= 4
        for fact in [
            "Stacks and carries coconut shells as armor",
            "Drops pebbles into water to make a floating treat rise",
            "Uses objects as tools to solve problems",
        ]:
            y -= 18
            text(c, 12, y, "• " + fact, 9.7, R)
            choice_row(c, 332, y, ["Octopus", "Crow", "Both"], W - 332, 9.4)
        y -= 23

        text(c, 0, y, "4. Why do scientists think carrying coconut shells shows that an octopus plans ahead?", 10.5, B)
        ruled_lines(c, 14, y - 4, W - 14, 3, 21)
        g3_footer(c, W, 4)
    return draw


def r3_folktale():
    pars = [
        "Long ago in a bustling river town, a young baker named Meera became famous for her honeycakes. One "
        "morning, a greedy spice merchant marched into her shop. \"Your two-pound cake feels light!\" he shouted, "
        "hoping to get it for free. \"Let us weigh it on the town scale, though someone misplaced the iron "
        "two-pound weight yesterday—only the five-pound and three-pound stones are left!\"",
        "A crowd gathered around the wooden balance scale, which had two wide pans hanging at equal height. "
        "\"Without a two-pound stone, nobody can prove your cake weighs two pounds!\" the merchant smirked.",
        "Meera looked calmly at the two heavy stones. She placed the five-pound stone on the LEFT pan. Then she "
        "placed the three-pound stone on the RIGHT pan—and gently set her honeycake right beside the three-pound "
        "stone! Slowly, the two pans settled at the exact same level.",
        "The crowd cheered, and the merchant's ears turned bright pink as he paid two silver coins for the cake.",
    ]
    KEY.append(("Page 5 · Reading 3: The Clever Weighing Stone", [
        "1. C (He hoped to get the honeycake for free by claiming nobody could weigh it.)",
        "2. Order: 2, 4, 1, 3 (Merchant complains → Crowd gathers → Meera puts 5-lb on left & 3-lb + cake on right → Pans balance!)",
        "3. Because 3 pounds + 2 pounds = 5 pounds! Since the right pan (3 + cake) balanced the left pan (5), the cake had to weigh 2 pounds (5 − 3 = 2).",
        "4. A (Calm thinking can solve a problem when usual tools are missing.)",
    ]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Reading Comprehension 3 · Folktale", "The Clever Weighing Stone",
                      "Read this folktale where math and quick thinking save the day, then answer the questions.",
                      "bag")
        bh = 266
        card(c, 0, y - bh, W, bh, T, fill=True)
        yy = y - 16
        for p_txt in pars:
            yy = para(c, 12, yy, p_txt, W - 24, 9.9, leading=13.5) - 5
        y -= bh + 12

        text(c, 0, y, "1. Why did the merchant bring up the missing two-pound iron weight?", 10.5, B)
        y -= 17
        choice_row(c, 14, y, ["A. He wanted to sell Meera a new scale.", "B. He loved doing math puzzles."], W - 20)
        y -= 17
        choice_row(c, 14, y, ["C. He hoped to get the cake for free.", "D. He was looking for his lost coins."], W - 20)
        y -= 23

        text(c, 0, y, "2. Sequence of Events: Number these events 1, 2, 3, and 4 in the order they happened:", 10.5, B)
        events = [
            "____  Meera placed the 3-pound stone AND the cake together on the right pan.",
            "____  The spice merchant complained that Meera's honeycake felt too light.",
            "____  Both pans balanced evenly, and the merchant paid two silver coins.",
            "____  A crowd gathered around the town's wooden balance scale.",
        ]
        for ev in events:
            y -= 17
            text(c, 14, y, ev, 9.6, R)
        y -= 22

        text(c, 0, y, "3. Explain HOW the 5-pound and 3-pound stones proved the cake weighed 2 pounds:", 10.3, B)
        y = ruled_lines(c, 14, y - 4, W - 14, 2, 21) - 16

        text(c, 0, y, "4. What is the best lesson (theme) of this story?", 10.5, B)
        choice_row(c, 14, y - 17, ["A. Calm, creative thinking solves tricky problems.",
                                   "B. Always bake bigger cakes."], W - 20)
        g3_footer(c, W, 4)
    return draw


def r4_lighthouses():
    pars = [
        "Before GPS screens existed, ships sailing near rocky coasts at night faced a scary problem: even if a "
        "captain spotted a bright lighthouse beam through the fog, how could the captain tell WHICH lighthouse "
        "it was? Mistaking one rocky cape for another could wreck a ship!",
        "Lighthouse keepers solved this puzzle with two inventions. First, in 1822, French physicist Augustin-Jean "
        "Fresnel designed a beehive-shaped glass lens made of concentric rings. Instead of letting light scatter "
        "in every direction, a Fresnel lens focused nearly all the lamp's glow into one powerful horizontal beam "
        "visible more than twenty miles out to sea.",
        "Second, every lighthouse was given its own \"light signature\"—a repeating pattern of flashes and pauses, "
        "like a heartbeat. One lighthouse might flash twice every ten seconds, while the next harbor down the "
        "coast held a steady beam for four seconds and went dark for two. By timing the flashes with a pocket "
        "watch and checking a sea chart, sailors knew their exact spot on the map—even on the darkest night! "
        "During thick daytime fog, tall lighthouses painted with bold black-and-white stripes, spirals, or "
        "diamonds worked the same way.",
    ]
    KEY.append(("Page 6 · Reading 4: How Lighthouses Talk at Sea", [
        "1. B (So sailors could tell WHICH lighthouse they were looking at, not just see a light.)",
        "2. C (Focused scattered light into one strong beam visible 20+ miles away.)",
        "3. At night: unique flash/pause light signatures timed with a watch. In daytime: unique black-and-white painted stripe/spiral/diamond patterns.",
        "4. Open 2-sentence summary covering Fresnel lens beam + unique flash/paint patterns helping ships navigate safely.",
    ]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Reading Comprehension 4 · Engineering", "How Lighthouses Talk Across Stormy Seas",
                      "Read how engineers helped ships navigate safely long before computers, then answer below.",
                      "bulb")
        bh = 286
        card(c, 0, y - bh, W, bh, T, fill=True)
        yy = y - 16
        for p_txt in pars:
            yy = para(c, 12, yy, p_txt, W - 24, 9.8, leading=13.3) - 5
        y -= bh + 12

        text(c, 0, y, "1. Why wasn't one plain, steady light enough for every lighthouse along a coast?", 10.5, B)
        y -= 17
        choice_row(c, 14, y, ["A. Steady lamps used too much oil.",
                              "B. Captains needed to tell WHICH lighthouse they saw."], W - 20)
        y -= 23

        text(c, 0, y, "2. What did Augustin-Jean Fresnel's glass lens do?", 10.5, B)
        y -= 17
        choice_row(c, 14, y, ["A. Changed white light into red light.", "B. Sounded a loud foghorn."], W - 20)
        y -= 17
        choice_row(c, 14, y, ["C. Focused light into a beam seen 20+ miles.",
                              "D. Painted stripes on towers."], W - 20)
        y -= 23

        text(c, 0, y, "3. How did sailors identify a lighthouse at NIGHT versus during the DAY?", 10.5, B)
        write_line(c, 14, y - 20, W, "At night:", 9.8)
        write_line(c, 14, y - 42, W, "In daytime:", 9.8)
        y -= 60

        text(c, 0, y, "4. Summarize this article in 1–2 clear sentences for someone who hasn't read it:", 10.5, B)
        ruled_lines(c, 14, y - 4, W - 14, 2, 21)
        g3_footer(c, W, 4)
    return draw


# ================================================================= 2. MULTIPLICATION (2 PAGES)
def m1_break_apart_and_tens():
    boxes = [(13, 4), (15, 6), (17, 5), (14, 7), (16, 8), (18, 3)]
    rng = random.Random(701)
    tens = [
        ([6, "×", 40, "=", BOX], 240), ([8, "×", 30, "=", BOX], 240), ([50, "×", 7, "=", BOX], 350),
        ([9, "×", 60, "=", BOX], 540), ([70, "×", 4, "=", BOX], 280), ([80, "×", 8, "=", BOX], 640),
        ([6, "×", BOX, "=", 42], 7),   ([BOX, "×", 8, "=", 72], 9),   ([7, "×", BOX, "=", 49], 7),
        ([BOX, "×", 9, "=", 63], 7),   ([8, "×", BOX, "=", 48], 6),   ([9, "×", BOX, "=", 81], 9),
    ]
    KEY.append(("Page 7 · Multiplication 1: Break-Apart Boxes & Tens",
                [f"{n} × {m} = {10*m} + {(n-10)*m} = {n*m}" for n, m in boxes]
                + [str(a) for _, a in tens]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Multiplication 1 · Strategies", "Big Multiplication: Break-Apart Boxes & Tens",
                      "You can multiply Teens (like 14 × 6) easily by splitting 14 into 10 + 4!")
        # Example Banner
        eh = 74
        card(c, 0, y - eh, W, eh, T, fill=True)
        # Mini area box diagram on left
        c.setStrokeColor(INK)
        c.setLineWidth(1.4)
        c.setFillColor(WHITE)
        c.rect(20, y - 58, 86, 36, stroke=1, fill=1)
        c.rect(106, y - 58, 64, 36, stroke=1, fill=1)
        text(c, 63, y - 16, "10", 10, B, INK, "c")
        text(c, 138, y - 16, "+ 4", 10, B, INK, "c")
        text(c, 10, y - 44, "6", 11, B, INK, "c")
        text(c, 63, y - 45, "10 × 6 = 60", 9.8, B, INK, "c")
        text(c, 138, y - 45, "4 × 6 = 24", 9.5, B, INK, "c")
        text(c, 184, y - 28, "Example:  14 × 6", 12.5, B, INK)
        text(c, 184, y - 50, "Split 14 into 10 + 4:  (10 × 6) + (4 × 6) = 60 + 24 = 84!", 10.5, B, INK)
        y -= eh + 10

        y = section(c, y, "A", "Split the teen number into 10 + ones, multiply each part, then add!", T)
        cw, ch = W / 2, 74
        for i, (n, m) in enumerate(boxes):
            r, k = divmod(i, 2)
            bx, top = k * cw, y - r * ch
            card(c, bx + 3, top - ch + 5, cw - 6, ch - 8, T)
            ones = n - 10
            text(c, bx + 10, top - 20, f"{i + 1}.   {n} × {m}   =   (10 × {m})  +  ({ones} × {m})", 11.5, B, INK)
            expr(c, bx + 42, top - 52, ["=", BOX, "+", BOX, "=", BOX], 13, 36)
        y -= 3 * ch + 6

        y = section(c, y, "B", "Multiplying by Tens & Missing Factor Puzzles", T)
        hdrill(c, [t for t, _ in tens], y, W, 3, 37, 14.5, 36)
        g3_footer(c, W, len(boxes) + len(tens))
    return draw


def m2_cross_product_and_tricky():
    grids = [
        ([[3, 4], [2, 5]], {(0, 0), (1, 1)}),
        ([[4, 6], [3, 5]], {(0, 1), (1, 0)}),
        ([[5, 7], [4, 3]], {(0, 0)}),
        ([[6, 8], [3, 4]], {(1, 1)}),
        ([[3, 7], [4, 5]], set()),
        ([[6, 5], [7, 4]], set()),
    ]
    rng = random.Random(702)
    tricky = pick(rng, [(a, b) for a in (6, 7, 8, 9) for b in (4, 6, 7, 8, 9)], 24)
    KEY.append(("Page 8 · Multiplication 2: Cross-Product Grids & Tricky Facts",
                [f"Grid {i + 1}: [{g[0][0]}, {g[0][1]}] / [{g[1][0]}, {g[1][1]}]" for i, (g, _) in enumerate(grids)]
                + [str(a * b) for a, b in tricky]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Multiplication 2 · Logic & Fluency", "Cross-Product Puzzle Squares",
                      "Fill numbers 2–9 into the white squares so every row and column multiplies to the shaded edge!")
        y = section(c, y, "A", "Multiplication Logic Grids (#5 & #6 have NO starter numbers!)", T)
        cw = W / 3
        gh = 130
        for idx, (g, shown) in enumerate(grids):
            r, k = divmod(idx, 3)
            bx, top = k * cw, y - r * gh
            card(c, bx + 3, top - gh + 6, cw - 6, gh - 8, T)
            text(c, bx + 10, top - 18, f"#{idx + 1}" + (" ★" if not shown else ""), 10.5, B, INK)
            s = 34
            ox, oy = bx + 42, top - 22
            rp = [g[0][0] * g[0][1], g[1][0] * g[1][1]]
            cp = [g[0][0] * g[1][0], g[0][1] * g[1][1]]
            for rr in range(2):
                for cc in range(2):
                    c.setStrokeColor(INK)
                    c.setLineWidth(1.3)
                    c.setFillColor(WHITE)
                    c.rect(ox + cc * s, oy - (rr + 1) * s, s, s, stroke=1, fill=1)
                    if (rr, cc) in shown:
                        text(c, ox + cc * s + s / 2, oy - (rr + 1) * s + 10, str(g[rr][cc]), 15, B, GRAY, "c")
                c.setFillColor(SHADE)
                c.rect(ox + 2 * s + 4, oy - (rr + 1) * s + 3, s + 2, s - 6, stroke=1, fill=1)
                text(c, ox + 2.5 * s + 5, oy - (rr + 1) * s + 11, f"={rp[rr]}", 10.5, B, INK, "c")
            for cc in range(2):
                c.setFillColor(SHADE)
                c.rect(ox + cc * s + 2, oy - 3 * s - 2, s - 4, s - 6, stroke=1, fill=1)
                text(c, ox + (cc + 0.5) * s, oy - 3 * s + 7, f"={cp[cc]}", 10.5, B, INK, "c")
        y -= 2 * gh + 8

        y = section(c, y, "B", "Tricky Facts Power-Up (6s, 7s, 8s & 9s)", T)
        vdrill(c, tricky, y, W, 8, 72, 18)
        g3_footer(c, W, 6 + len(tricky))
    return draw


# ================================================================= 3. DIVISION (2 PAGES)
def d1_detective_and_leftovers():
    rng = random.Random(703)
    mysteries = [
        ([BOX, "÷", 6, "=", 7], 42),   ([54, "÷", BOX, "=", 9], 6),   ([BOX, "÷", 8, "=", 8], 64),
        ([63, "÷", BOX, "=", 7], 9),   ([72, "÷", 8, "=", BOX], 9),   ([BOX, "÷", 9, "=", 5], 45),
        ([48, "÷", BOX, "=", 6], 8),   ([BOX, "÷", 7, "=", 8], 56),   ([81, "÷", BOX, "=", 9], 9),
        ([36, "÷", BOX, "=", 4], 9),   ([BOX, "÷", 4, "=", 9], 36),   ([42, "÷", BOX, "=", 6], 7),
    ]
    fams = [(6, 8), (7, 9)]
    leftovers = [
        (14, 3, "Share 14 cookies onto 3 plates"),
        (17, 5, "Share 17 cookies onto 5 plates"),
        (15, 4, "Share 15 cookies onto 4 plates"),
        (19, 6, "Share 19 cookies onto 6 plates"),
    ]
    KEY.append(("Page 9 · Division 1: Mystery Numbers & Fair-Share Leftovers",
                [str(a) for _, a in mysteries]
                + [f"{a}×{b}={a*b}, {b}×{a}={a*b}, {a*b}÷{a}={b}, {a*b}÷{b}={a}" for a, b in fams]
                + [f"{n} ÷ {g}: {n // g} on each plate, {n % g} left over" for n, g, _ in leftovers]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Division 1 · Inverse & Remainders", "Division Detective & Leftover Cookies",
                      "Remember: the TOTAL always comes first in division! Think multiplication backwards.")
        y = section(c, y, "A", "Mystery Numbers: Find the missing total, divisor, or quotient.", T)
        y = hdrill(c, [t for t, _ in mysteries], y, W, 3, 33, 14.5, 30)

        y = section(c, y - 4, "B", "Fact Family Triangles: Write 2 × facts and 2 ÷ facts.", T)
        cw = W / 2
        fh = 104
        for k, (a, b) in enumerate(fams):
            bx = k * cw
            card(c, bx + 3, y - fh + 4, cw - 6, fh - 6, T)
            triangle(c, bx + 56, y - fh + 16, 86, 72, a * b, a, b, T)
            for j in range(4):
                write_line(c, bx + 114, y - 24 - j * 21, bx + cw - 12)
        y -= fh + 6

        y = section(c, y, "C", "Sneak Peek: What if cookies DON'T share evenly? (Leftovers!)", T)
        lh = (y - 30) / 2
        for i, (n, g, prompt) in enumerate(leftovers):
            r, k = divmod(i, 2)
            bx, top = k * cw, y - r * lh
            card(c, bx + 3, top - lh + 4, cw - 6, lh - 6, T)
            text(c, bx + 10, top - 17, f"{i + 1}. {prompt}:", 10.5, B, INK)
            cookie_rows(c, bx + 14, top - 24, n, r=4.8, gap=13, per_row=10)
            expr(c, bx + 10, top - lh + 16, ["Each plate:", BOX, "   Left over:", BOX], 11, 28)
        g3_footer(c, W, len(mysteries) + 2 + len(leftovers))
    return draw


def d2_code_breaker():
    # Holiday joke decoded via Division & Multiplication!
    # Riddle: What do elves learn in school? -> THE ELF-ABET! (T H E   E L F - A B E T -> letters A,B,E,F,H,L,T = 7 letters!)
    # Let's make a longer punchline with 12 clues so she gets rich practice!
    # Riddle: Why did the bicycle fall over on the holiday trip? -> BECAUSE IT WAS TWO TIRED!
    # Letters in BECAUSE IT WAS TWO TIRED: A, B, C, D, E, I, O, R, S, T, U, W (12 unique letters!!)
    clues = [
        ("A", "56 ÷ 7 =", 8),
        ("B", "72 ÷ 8 =", 9),
        ("C", "48 ÷ 8 =", 6),
        ("D", "81 ÷ 9 =", 99),  # wait 81/9=9 collides with B! Let's make every answer unique!
    ]
    clues = [
        ("A", "56 ÷ 7 =", 8),
        ("B", "81 ÷ 9 =", 9),
        ("C", "48 ÷ 8 =", 6),
        ("D", "35 ÷ 7 =", 5),
        ("E", "42 ÷ 6 =", 7),
        ("I", "40 ÷ 10 =", 4),
        ("O", "36 ÷ 3 =", 12),
        ("R", "55 ÷ 5 =", 11),
        ("S", "100 ÷ 10 =", 10),
        ("T", "6 × 7 =", 42),
        ("U", "8 × 7 =", 56),
        ("W", "9 × 7 =", 63),
    ]
    ans_map = {ltr: val for ltr, _, val in clues}
    assert len(set(ans_map.values())) == len(clues), "Collision in code values!"

    comps = [
        ((54, 6), (63, 7)),  # 9 = 9
        ((48, 6), (45, 5)),  # 8 < 9
        ((72, 8), (56, 7)),  # 9 > 8
        ((64, 8), (32, 4)),  # 8 = 8
        ((49, 7), (36, 6)),  # 7 > 6
        ((42, 7), (63, 9)),  # 6 < 7
    ]
    KEY.append(("Page 10 · Division 2: Code-Breaker & Comparisons",
                [f"{ltr} = {val}" for ltr, _, val in clues]
                + ["Joke answer: BECAUSE IT WAS TWO TIRED!"]
                + [f"{p[0]}÷{p[1]} {sym(p[0]//p[1], q[0]//q[1])} {q[0]}÷{q[1]}" for p, q in comps]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Division 2 · Fluency & Puzzle", "Division Code-Breaker & Comparisons",
                      "Solve the 12 division & multiplication clues to crack the holiday joke, then compare in Part B!")
        card(c, 0, y - 38, W, 36, T, fill=True)
        text(c, W / 2, y - 23, "Riddle:  Why did the bicycle fall over on the holiday trip?", 12.5, B, INK, "c")
        y -= 48

        y = section(c, y, "A", "Solve each clue, then match the answer numbers to letters below.", T)
        cw = W / 3
        rh = 30
        for idx, (ltr, prob, _) in enumerate(clues):
            r, k = divmod(idx, 3)
            bx, by = k * cw, y - r * rh
            c.setFillColor(SHADE)
            c.setStrokeColor(INK)
            c.setLineWidth(1.1)
            c.roundRect(bx + 3, by - 22, 22, 21, 4, stroke=1, fill=1)
            text(c, bx + 14, by - 16, ltr, 11.5, B, INK, "c")
            text(c, bx + 32, by - 16, prob, 12, R, INK)
            c.setFillColor(WHITE)
            c.roundRect(bx + 118, by - 22, 46, 22, 4, stroke=1, fill=1)
        y -= 4 * rh + 10

        # Code boxes
        ch_box = 148
        card(c, 0, y - ch_box, W, ch_box, T)

        def draw_line(word_list, cy):
            slots = sum(len(w) for w in word_list) + (len(word_list) - 1)
            bw, gap = 29, 4
            x = (W - (slots * (bw + gap) - gap)) / 2
            for wi, w in enumerate(word_list):
                for ch in w:
                    c.setStrokeColor(INK)
                    c.setLineWidth(1.2)
                    c.roundRect(x, cy, bw, 28, 4, stroke=1, fill=0)
                    text(c, x + bw / 2, cy - 13, str(ans_map[ch]), 9.5, B, INK, "c")
                    x += bw + gap
                if wi < len(word_list) - 1:
                    x += bw * 0.55

        draw_line(["BECAUSE", "IT", "WAS"], y - 50)
        draw_line(["TWO", "TIRED"], y - 114)
        text(c, W / 2 + 150, y - 108, "!", 22, B, INK)
        y -= ch_box + 12

        y = section(c, y, "B", "Divide both sides mentally, then write >, <, or = in the circle.", T)
        hdrill(c, [[p[0], "÷", p[1], CIRC, q[0], "÷", q[1]] for p, q in comps], y, W, 2, 34, 15)
        g3_footer(c, W, len(clues) + len(comps))
    return draw


# ================================================================= 4. FACTORS (2 PAGES)
def f1_factor_rainbows():
    nums = [12, 16, 18, 20, 24, 36]
    prime_hunt = [7, 9, 11, 15, 13, 21, 17, 25]
    primes = [n for n in prime_hunt if len(all_factors(n)) == 2]
    KEY.append(("Page 11 · Factors 1: Factor Rainbows & Primes",
                [f"Factors of {n} ({len(all_factors(n))} factors): {', '.join(map(str, all_factors(n)))}" for n in nums]
                + [f"Prime numbers circled (only 2 factors): {', '.join(map(str, primes))}"]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Factors 1 · Factor Pairs", "Factor Rainbows & Prime Detective",
                      "Factors are numbers you multiply together to get a target number. Every factor has a partner!")
        # Worked Factor Rainbow for 12!
        eh = 86
        card(c, 0, y - eh, W, eh, T, fill=True)
        text(c, 12, y - 18, "How to build a Factor Rainbow for 12:", 11.5, B, INK)
        text(c, 12, y - 35, "Test 1, 2, 3... in order:   1 × 12 = 12,   2 × 6 = 12,   3 × 4 = 12.  (Next is 4, which we already have—STOP!)",
             9.6, R, INK)
        # Draw rainbow arcs connecting (1,12), (2,6), (3,4) on right side
        f12 = [1, 2, 3, 4, 6, 12]
        rx0 = 150
        step = 42
        by = y - 74
        for idx, v in enumerate(f12):
            text(c, rx0 + idx * step, by, str(v), 12, B, INK, "c")
        c.setStrokeColor(INK)
        c.setLineWidth(1.2)
        for k in range(3):
            x_left = rx0 + k * step
            x_right = rx0 + (5 - k) * step
            h_arc = 28 - k * 8
            p = c.beginPath()
            p.moveTo(x_left, by + 13)
            p.curveTo(x_left, by + 13 + h_arc, x_right, by + 13 + h_arc, x_right, by + 13)
            c.drawPath(p, stroke=1, fill=0)
        y -= eh + 10

        y = section(c, y, "A", "List ALL factor pairs, then write all factors from smallest to biggest!", T)
        cw, ch = W / 2, 108
        for i, n in enumerate(nums):
            r, k = divmod(i, 2)
            bx, top = k * cw, y - r * ch
            card(c, bx + 3, top - ch + 5, cw - 6, ch - 8, T)
            fs = all_factors(n)
            pairs = factor_pairs(n)
            text(c, bx + 10, top - 19, f"{i + 1}.  Target Number:  {n}", 12, B, INK)
            text(c, bx + cw - 12, top - 19, f"({len(pairs)} pairs)", 9.5, B, GRAY, "r")
            # Pair blanks: 1 × ___, etc.
            for p_idx in range(len(pairs)):
                pr, pk = divmod(p_idx, 3)
                px = bx + 12 + pk * 84
                py = top - 40 - pr * 20
                starter = "1 ×" if p_idx == 0 else "___ ×"
                text(c, px, py, f"{starter} ___", 10, R, INK)
            write_line(c, bx + 10, top - ch + 16, bx + cw - 10, f"All {len(fs)} factors:", 9.5)
        y -= 3 * ch + 6

        y = section(c, y, "B", "Prime Detective! Circle the 4 PRIME numbers (only 2 factors: 1 and itself):", T)
        bw = W / len(prime_hunt)
        for k, n in enumerate(prime_hunt):
            cx = k * bw + bw / 2
            c.setStrokeColor(INK)
            c.setLineWidth(1.3)
            c.setFillColor(WHITE)
            c.circle(cx, y - 20, 18, stroke=1, fill=1)
            text(c, cx, y - 25, str(n), 14, B, INK, "c")
        g3_footer(c, W, 7)
    return draw


def f2_bugs_and_riddles():
    bugs = [14, 21, 28, 30]
    hunt = [
        (24, [1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 24]),
        (32, [1, 2, 3, 4, 6, 8, 12, 16, 32]),
        (45, [1, 3, 4, 5, 6, 9, 10, 15, 45]),
    ]
    riddles = [
        ("1. I am between 20 and 30. Both 4 and 6 are factors of me. Who am I?", "24"),
        ("2. I am an odd number less than 20. Both 3 and 5 are factors of me. Who am I?", "15"),
        ("3. I have 5 factors (an odd count!) because I am a square number between 10 and 20.", "16 (1, 2, 4, 8, 16)"),
        ("4. I am greater than 30 and less than 40. Both 5 and 7 are factors of me.", "35"),
        ("5. What is the GREATEST factor that 18 and 24 share in common?", "6 (common factors: 1, 2, 3, 6)"),
        ("6. I am the only EVEN prime number in the whole world! (My only factors are 1 and me.)", "2"),
    ]
    KEY.append(("Page 12 · Factors 2: Factor Bugs, Factor Hunt & Riddles",
                [f"Bug {n}: {', '.join(map(str, all_factors(n)))}" for n in bugs]
                + [f"Circle factors of {t}: {', '.join(str(x) for x in opts if t % x == 0)}" for t, opts in hunt]
                + [a for _, a in riddles]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Factors 2 · Puzzles & Riddles", "Factor Bugs & \"Who Am I?\" Number Riddles",
                      "Every Factor Bug gets antennae for 1 and itself, plus one pair of legs for each other factor pair!")
        y = section(c, y, "A", "Write the missing factor numbers on each Factor Bug's antennae & legs!", T)
        bw = W / 4
        bh = 112
        for k, n in enumerate(bugs):
            bx = k * bw
            card(c, bx + 3, y - bh + 4, bw - 6, bh - 6, T)
            cx, cy = bx + bw / 2, y - 58
            pairs = factor_pairs(n)
            # Antennae for (1, n)
            c.setStrokeColor(INK)
            c.setLineWidth(1.4)
            c.line(cx - 10, cy + 20, cx - 24, cy + 40)
            c.line(cx + 10, cy + 20, cx + 24, cy + 40)
            text(c, cx - 30, cy + 38, "1", 10.5, B, GRAY, "c")
            c.rect(cx + 22, cy + 34, 24, 16, stroke=1, fill=0)
            # Legs for remaining pairs
            extra = pairs[1:]
            for li, _ in enumerate(extra):
                ly = cy + 6 - li * 22
                c.line(cx - 22, ly, cx - 38, ly)
                c.line(cx + 22, ly, cx + 38, ly)
                c.rect(cx - 60, ly - 8, 22, 16, stroke=1, fill=0)
                c.rect(cx + 38, ly - 8, 22, 16, stroke=1, fill=0)
            # Bug body oval
            c.setFillColor(SHADE)
            c.ellipse(cx - 22, cy - 28, cx + 22, cy + 22, stroke=1, fill=1)
            text(c, cx, cy - 7, str(n), 15, B, INK, "c")
        y -= bh + 8

        y = section(c, y, "B", "Factor Trap! Circle ONLY the true factors of each bold target number.", T)
        for target, opts in hunt:
            text(c, 8, y - 16, f"Factors of {target}:", 11.5, B, INK)
            for j, v in enumerate(opts):
                ox = 110 + j * 38
                c.setStrokeColor(INK)
                c.setLineWidth(1)
                c.roundRect(ox, y - 22, 30, 20, 6, stroke=1, fill=0)
                text(c, ox + 15, y - 16, str(v), 11, R, INK, "c")
            y -= 29
        y -= 6

        y = section(c, y, "C", "\"Who Am I?\" Factor Detective Riddles", T)
        for q, _ in riddles:
            text(c, 4, y - 15, q, 9.7, R, INK)
            write_line(c, W - 76, y - 15, W)
            y -= 28
        g3_footer(c, W, 4 + 3 + len(riddles))
    return draw


# ================================================================= 5. WORD PROBLEMS (3 PAGES)
def wp1_choose_op():
    probs = [
        ("A holiday cabin has 6 windows. Each window has 4 glass panes. How many glass panes are there in all?",
         "× ;  6 × 4 = 24 panes"),
        ("42 strawberries are shared equally onto 7 breakfast bowls. How many strawberries go in each bowl?",
         "÷ ;  42 ÷ 7 = 6 strawberries"),
        ("Rudhra lines up 36 toy cars into rows of 9 cars each. How many rows does he make?",
         "÷ ;  36 ÷ 9 = 4 rows"),
        ("Each train ticket pouch holds 8 tickets. How many tickets are in 7 full pouches?",
         "× ;  7 × 8 = 56 tickets"),
        ("Ksheera reads 9 pages of her mystery novel every evening. How many pages does she read in 8 evenings?",
         "× ;  8 × 9 = 72 pages"),
        ("54 granola bars are packed equally into 6 hiking backpacks. How many bars are in each backpack?",
         "÷ ;  54 ÷ 6 = 9 bars"),
        ("A campfire song lasts 3 minutes. If the family sings 9 songs, how many minutes do they sing?",
         "× ;  9 × 3 = 27 minutes"),
        ("63 pine cones are arranged in 7 equal circles around a snowman. How many pine cones are in each circle?",
         "÷ ;  63 ÷ 7 = 9 pine cones"),
    ]
    KEY.append(("Page 13 · Word Problems 1: Multiply or Divide?", [a for _, a in probs]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Word Problems 1 · Choose × or ÷", "Holiday Stories: Multiply or Divide?",
                      "Read twice! Circle × (when finding the total) or ÷ (when splitting a total equally), "
                      "then write the number sentence and answer with units.", "map")
        cw, ch = W / 2, (y - 28) / 4
        for i, (s, _) in enumerate(probs):
            r, k = divmod(i, 2)
            bx, top = k * cw, y - r * ch
            card(c, bx + 3, top - ch + 5, cw - 6, ch - 8, T)
            text(c, bx + 10, top - 18, f"Problem {i + 1}", 10.5, B, INK)
            c.setFillColor(SHADE)
            c.roundRect(bx + cw - 88, top - 22, 76, 16, 5, stroke=1, fill=1)
            text(c, bx + cw - 50, top - 17.5, "Circle:  ×  or  ÷", 9, B, INK, "c")
            para(c, bx + 10, top - 35, s, cw - 20, 9.5, leading=12.8)
            write_line(c, bx + 10, top - ch + 38, bx + cw - 10, "Equation:", 9.5)
            write_line(c, bx + 10, top - ch + 16, bx + cw - 10, "Answer:", 9.5)
        g3_footer(c, W, len(probs))
    return draw


def wp2_two_step():
    probs = [
        ("Dad buys 4 packs of bottled water for the road trip. Each pack has 6 bottles. The family drinks 7 "
         "bottles on Day 1. How many bottles are left?",
         "4 × 6 = 24;  24 − 7 = 17 bottles"),
        ("Ksheera has $30 in holiday spending money. She buys 3 postcards for $2 each and a puzzle book for $9. "
         "How much money does she have left?",
         "3 × $2 = $6;  $6 + $9 = $15;  $30 − $15 = $15 left"),
        ("32 campers sign up for canoeing. Each canoe holds 4 campers, and each canoe needs 2 paddles. How many "
         "paddles does the boathouse need?",
         "32 ÷ 4 = 8 canoes;  8 × 2 = 16 paddles"),
        ("Grandma bakes 3 trays of 8 muffins and 1 smaller tray of 6 muffins. She packs all the muffins equally "
         "into 5 picnic boxes. How many muffins go into each box?",
         "3 × 8 = 24;  24 + 6 = 30;  30 ÷ 5 = 6 muffins"),
        ("A sightseeing shuttle has 7 rows of 4 seats on the lower deck and 15 seats on the upper deck. If 38 "
         "passengers board, how many empty seats remain?",
         "7 × 4 = 28;  28 + 15 = 43 seats;  43 − 38 = 5 empty seats"),
        ("Rudhra has 18 red LEGO bricks and 27 blue LEGO bricks. He uses 5 bricks to build each mini train car. "
         "How many mini train cars can he build?",
         "18 + 27 = 45 bricks;  45 ÷ 5 = 9 train cars"),
    ]
    KEY.append(("Page 14 · Word Problems 2: Two-Step Holiday Challenges", [a for _, a in probs]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Word Problems 2 · Two-Step", "Two-Step Holiday Trip Challenges",
                      "Secret to 2-step problems: ask \"What hidden number must I figure out FIRST?\" "
                      "Write Step 1, then use it in Step 2!", "bag")
        cw, ch = W / 2, (y - 28) / 3
        for i, (s, _) in enumerate(probs):
            r, k = divmod(i, 2)
            bx, top = k * cw, y - r * ch
            card(c, bx + 3, top - ch + 5, cw - 6, ch - 8, T)
            text(c, bx + 10, top - 18, f"{i + 1}.", 11.5, B, INK)
            para(c, bx + 26, top - 18, s, cw - 36, 9.5, leading=13)
            write_line(c, bx + 10, top - ch + 62, bx + cw - 10, "Step 1:", 9.5)
            write_line(c, bx + 10, top - ch + 39, bx + cw - 10, "Step 2:", 9.5)
            write_line(c, bx + 10, top - ch + 16, bx + cw - 10, "Answer:", 9.5)
        g3_footer(c, W, len(probs))
    return draw


def wp3_factor_word_problems():
    probs = [
        ("1. Photo Album Arrays: Ksheera printed 24 holiday photos. She wants to arrange all 24 photos in a "
         "rectangle with MORE than 1 row and MORE than 1 photo per row. List ALL possible equal-row designs "
         "(for example, 2 rows of 12)!",
         "6 designs: 2×12, 3×8, 4×6, 6×4, 8×3, 12×2"),
        ("2. Equal Tent Teams: 18 cousins go camping. Every tent must hold the SAME number of cousins (at least "
         "2 per tent, and more than 1 tent). Which tent sizes work with ZERO cousins left over?",
         "Tents of 2 (9 tents), 3 (6 tents), 6 (3 tents), or 9 (2 tents) — factors of 18!"),
        ("3. Marching Band Mystery: A holiday parade band has MORE than 20 and FEWER than 30 drummers. They can "
         "march in equal rows of 3 AND they can also switch to equal rows of 4! How many drummers are in the band?",
         "24 drummers (the only number between 20 and 30 with both 3 and 4 as factors)"),
        ("4. Cookie Gift Bags: Mom baked 30 gingerbread stars and 18 sugar cookies. What is the GREATEST number "
         "of identical gift bags she can fill so every bag gets the same number of stars and the same number of "
         "sugar cookies with none left over?",
         "6 gift bags (each gets 5 stars and 3 sugar cookies — 6 is the greatest common factor!)"),
    ]
    KEY.append(("Page 15 · Word Problems 3: Factor & Grouping Challenges",
                [a for _, a in probs] + ["5. Own holiday word problem: check equation & solution together!"]))

    def draw(c, W, H):
        y = g3_header(c, W, H, "Word Problems 3 · Factors in Action", "Factor & Equal-Grouping Word Problems",
                      "Whenever a real-world problem asks for ALL equal ways to group things with none left over, "
                      "factors are your secret weapon!", "solar")
        rh = 116
        for i, (s, _) in enumerate(probs):
            top = y - i * rh
            card(c, 0, top - rh + 5, W, rh - 8, T)
            para(c, 12, top - 18, s, W - 24, 9.7, leading=13.2)
            write_line(c, 12, top - rh + 40, W - 12, "Work / Factor Pairs:", 9.5)
            write_line(c, 12, top - rh + 16, W - 12, "Answer:", 9.5)
        y -= len(probs) * rh + 2

        bh = y - 32
        card(c, 0, 32, W, bh, T, fill=True)
        text(c, 12, y - 18, "5. ★ Author Challenge: Write your OWN 2-step holiday word problem for a grown-up!",
             10.3, B, INK)
        ruled_lines(c, 12, y - 22, W - 24, 3, 21)
        g3_footer(c, W, 5)
    return draw


def certificate(c, W, H):
    c.setStrokeColor(INK)
    c.setLineWidth(4)
    c.roundRect(10, 60, W - 20, H - 120, 20, stroke=1, fill=0)
    c.setLineWidth(1.2)
    c.roundRect(22, 72, W - 44, H - 144, 14, stroke=1, fill=0)
    for k, nm in enumerate(("map", "octopus", "solar", "bulb")):
        ICONS[nm](c, 108 + k * 108, H - 150, 74)
    text(c, W / 2, H - 235, "Holiday Certificate of", 22, R, INK, "c")
    text(c, W / 2, H - 285, "Reading & Math Mastery", 33, B, INK, "c")
    text(c, W / 2, H - 340, "proudly awarded to", 15, R, GRAY, "c")
    text(c, W / 2, H - 400, NAME, 46, B, INK, "c")
    for i, ln in enumerate(["for sharp reading comprehension, smart multiplication & division,",
                            "mastering factors, and solving tricky holiday word problems!"]):
        text(c, W / 2, H - 446 - i * 19, ln, 12, R, INK, "c")
    write_line(c, 70, H - 545, 250)
    write_line(c, W - 250, H - 545, W - 70)
    text(c, 160, H - 563, "Holiday Date", 10.5, R, GRAY, "c")
    text(c, W - 160, H - 563, "Signed", 10.5, R, GRAY, "c")
    text(c, W / 2, 110, "☆   ☆   ☆   ☆   ☆", 24, B, INK, "c")


def build():
    pages = [
        r1_mystery(),
        r2_science(),
        r3_folktale(),
        r4_lighthouses(),
        m1_break_apart_and_tens(),
        m2_cross_product_and_tricky(),
        d1_detective_and_leftovers(),
        d2_code_breaker(),
        f1_factor_rainbows(),
        f2_bugs_and_riddles(),
        wp1_choose_op(),
        wp2_two_step(),
        wp3_factor_word_problems(),
    ]
    story = [Page(cover)] + trip_guide() + [Page(p) for p in pages] + [Page(certificate)] + key_story()
    build_pdf(OUT, f"{NAME}'s Grade 3 Holiday Workbook", story)


if __name__ == "__main__":
    build()
