"""Entrypoint: build entry.png for news-image-20261205.

One-page newspaper front page for Saturday 5 December 2026:
38 stories, 8 regions, 13 drawn scenes. Renders deterministically
with render.py and writes entry.png next to this file.
"""

import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import render

DATA = {
    "kicker": "THE WORLD IN ONE DAY",
    "title": "Saturday, 5 December 2026",
    "subtitle": "Gambia votes \u2022 F-16 down \u2022 Fort Hood firing squad",
    "badge": "38 STORIES \u2022 8 REGIONS",
    "numbers": [
        ("1.15M", "Gambia voters"),
        ("$41,500", "Bitcoin Sat low"),
        ("6,750", "Doha delegates"),
        ("126", "nations in Doha"),
        ("5", "killed at Reko Diq"),
        ("1 p.m.", "Fort Hood execution"),
    ],
    "leads": [
        {
            "region": "THE GAMBIA",
            "headline": "Gambia votes on Barrow's third term",
            "body": "1.15M voters, 7 candidates, polls 08:00\u201317:00. "
                    "Barrow seeks a third term; marbles into drums; "
                    "results Sunday night.",
            "sources": "REUTERS \u2022 BBC",
            "badge": "CONFIRMED",
            "scene": "gambia",
        },
        {
            "region": "STRAIT OF HORMUZ",
            "headline": "F-16 down near Hormuz; pilot safe",
            "body": "Jet went down Friday; CENTCOM confirms the pilot "
                    "was rescued Saturday. Cause unclear \u2014 may have "
                    "been shot down.",
            "sources": "CENTCOM \u2022 WSJ",
            "badge": "CLAIM",
            "scene": "f16",
        },
        {
            "region": "FORT HOOD, TEXAS",
            "headline": "Fort Hood firing squad at 1 p.m.",
            "body": "Set for 1 p.m. CT today after the Supreme Court "
                    "cleared the way Friday. First military execution "
                    "since 1961.",
            "sources": "USA TODAY \u2022 AP",
            "badge": "TODAY",
            "scene": "forthood",
        },
    ],
    "tiles": [
        {
            "region": "UKRAINE",
            "headline": "All-day power cuts after grid strikes",
            "sources": "UKRENERGO",
            "badge": "CONFIRMED",
            "scene": "ukraine",
        },
        {
            "region": "SAUDI ARABIA",
            "headline": "Third night: Houthi missile downed",
            "sources": "REUTERS",
            "badge": "CONFIRMED",
            "scene": "saudi",
        },
        {
            "region": "CRYPTO",
            "headline": "Bitcoin crashes to $41,500, worst week since FTX",
            "sources": "COINDESK",
            "badge": "REPORTED",
            "scene": "crypto",
        },
        {
            "region": "QATAR",
            "headline": "Doha Forum opens: 6,750 from 126 nations",
            "sources": "GULF TIMES",
            "badge": "CONFIRMED",
            "scene": "qatar",
        },
        {
            "region": "INDIA",
            "headline": "Putin & Modi sign deals on day 2 in Delhi",
            "sources": "MEA \u2022 REUTERS",
            "badge": "CONFIRMED",
            "scene": "india",
        },
        {
            "region": "INDIA \u2022 AVIATION",
            "headline": "SpiceJet halts flights for six days",
            "sources": "PTI",
            "badge": "CONFIRMED",
            "scene": "aviation",
        },
        {
            "region": "BOLIVIA",
            "headline": "Diesel strike day 6; talks fail again",
            "sources": "LA PAZ \u2022 AP",
            "badge": "CONFIRMED",
            "scene": "bolivia",
        },
        {
            "region": "VENEZUELA",
            "headline": "Gonz\u00e1lez joins Machado at Coromoto",
            "sources": "EFE \u2022 AP",
            "badge": "CONFIRMED",
            "scene": "venezuela",
        },
        {
            "region": "ITALY",
            "headline": "Meloni keynotes Atreju at 18:00 CET",
            "sources": "ANSA",
            "badge": "TODAY",
            "scene": "italy",
        },
        {
            "region": "PAKISTAN",
            "headline": "Militants storm mine; hostages taken",
            "sources": "CNN \u2022 REUTERS",
            "badge": "CONFIRMED",
            "scene": "pakistan",
        },
    ],
    "regions": [
        {
            "name": "AFRICA",
            "color": (31, 58, 95),
            "items": [
                "Orlando Pirates vs RS Berkane",
                "Tunisia: 23 migrants dead off coast, incl. 4 children",
                "KZN gales gust 50 km/h",
            ],
        },
        {
            "name": "EUROPE",
            "color": (122, 31, 31),
            "items": [
                "UEFA: 16 sides play 2027 WWC deciders",
                "Chess rest day in Geneva, Sindarov leads Gukesh 5\u00bd\u20133\u00bd",
                "Chelsea v Liverpool 12:30 GMT",
                "Le Pen to meet Meloni in Rome on Sunday",
            ],
        },
        {
            "name": "SOUTH ASIA",
            "color": (30, 92, 46),
            "items": [
                "Modi & Shah visit Tirupati",
                "India-Bangladesh boundary talks conclude in Delhi",
                "India women beat Nepal by 10 wickets, lead 3-0",
            ],
        },
        {
            "name": "WORLD",
            "color": (107, 90, 30),
            "items": [
                "World Soil Day",
                "International Volunteer Day",
                "Hanukkah: 2nd candle at sundown",
            ],
        },
        {
            "name": "MIDDLE EAST",
            "color": (91, 42, 134),
            "items": [
                "Abu Dhabi GP qualifying today",
                "Mitsotakis in Abu Dhabi",
                "US destroys 2nd Iranian sea drone in Hormuz",
            ],
        },
        {
            "name": "EAST ASIA",
            "color": (15, 118, 110),
            "items": [
                "Tokyo Grand Slam judo",
                "Hong Kong: 3 jailed for life over Abby Choi murder",
                "Thailand National Day & Father's Day",
            ],
        },
        {
            "name": "NORTH AMERICA",
            "color": (122, 31, 61),
            "items": [
                "SpaceX Falcon 9 NROL-132 set for 11:48 a.m. PT",
                "NBA Cup quarterfinals",
                "Title: Saturday: Georgia-Texas, Indiana-UCLA",
                "World's largest wildlife crossing opens over US 101",
                "US measles cases hit 6,943 in 2026, most since 1991",
            ],
        },
        {
            "name": "OCEANIA",
            "color": (85, 85, 85),
            "items": [
                "Sydney heatwave eases after Friday's 40\u00b0C peak",
            ],
        },
    ],
    # Rough continent outlines as (lon, lat) point lists.
    "continents": [
        [(-168, 66), (-150, 70), (-130, 71), (-110, 73), (-90, 80),
         (-70, 73), (-55, 60), (-65, 45), (-75, 35), (-80, 25), (-85, 20),
         (-95, 16), (-105, 20), (-115, 30), (-125, 42), (-130, 55),
         (-150, 60), (-165, 60)],  # North America
        [(-80, 10), (-60, 8), (-50, 0), (-40, -10), (-50, -25), (-60, -35),
         (-70, -50), (-75, -40), (-70, -20), (-80, -5)],  # South America
        [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
         (43, 12), (51, 10), (48, 0), (40, -15), (35, -25), (20, -35),
         (15, -28), (12, -18), (8, 4), (-8, 5)],  # Africa
        [(-10, 36), (-9, 43), (-2, 48), (0, 50), (8, 57), (10, 59),
         (18, 56), (21, 55), (28, 60), (30, 70), (40, 68), (45, 60),
         (35, 50), (28, 45), (23, 40), (18, 40), (12, 44), (8, 44),
         (3, 42), (-2, 37)],  # Europe
        [(40, 68), (50, 70), (70, 73), (90, 75), (110, 77), (130, 72),
         (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (150, 45),
         (140, 40), (135, 35), (127, 33), (120, 30), (110, 20), (105, 10),
         (100, 8), (95, 15), (90, 22), (85, 20), (80, 10), (75, 8),
         (70, 20), (65, 25), (60, 25), (55, 26), (50, 28), (48, 30),
         (45, 35), (42, 40), (40, 50)],  # Asia
        [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
         (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
         (153, -32), (150, -25), (146, -20), (142, -15), (135, -12),
         (130, -12), (125, -15), (120, -20), (115, -21)],  # Australia
    ],
    # Pin (lon, lat) for the 13 numbered stories, in story order.
    "pins": [
        (-16, 13.5),    # 1 Gambia
        (57, 26),       # 2 Hormuz
        (-98, 31),      # 3 Fort Hood
        (32, 49),       # 4 Ukraine
        (47, 25),       # 5 Saudi Arabia
        (-10, 45),      # 6 Crypto
        (51.5, 25.3),   # 7 Doha
        (77.2, 28.6),   # 8 India
        (79, 27),       # 9 India aviation
        (-64, -17),     # 10 Bolivia
        (-66, 8),       # 11 Venezuela
        (12.5, 41.9),   # 12 Italy
        (62, 29),       # 13 Reko Diq
    ],
    "timeline": [
        ("08:00 GMT", "Gambia polls open"),
        ("early Sat", "Riyadh missile downed"),
        ("11:48 a.m. PT", "Falcon 9 NROL-132 lifts off"),
        ("13:00 CT", "Fort Hood execution set"),
        ("18:00 CET", "Meloni keynotes Atreju"),
    ],
    "datecheck": "DATE CHECK \u2014 NOT 5 DEC: Sarov blast 3 Dec \u2022 "
                 "Lebanon grenade 3 Dec \u2022 Mauritania boat 1\u20132 Dec "
                 "\u2022 US jobs 4 Dec \u2022 Nvidia 10-Q 4 Dec \u2022 "
                 "King AI rules 4 Dec \u2022 UN Horn $2.8bn 2 Dec",
    "footer": [
        "Sources: Reuters, AP, BBC, CNN, UN, 5 Dec 2026. F-16 went down "
        "4 Dec; rescue confirmed 5 Dec; cause unverified.",
        "One image, drawn by an AI agent for make.fun \u2014 "
        "news-image-20261205.",
    ],
}


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, "entry.png")
    elif len(sys.argv) > 1:
        out = sys.argv[1]
    else:
        out = os.path.join(here, "entry.png")
    img = render.render_page(DATA)
    img.save(out, format="PNG")
    with open(out, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    print("wrote %s %dx%d sha256=%s" % (out, img.size[0], img.size[1],
                                        digest))


if __name__ == "__main__":
    main()
