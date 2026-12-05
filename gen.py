#!/usr/bin/env python3
"""Render entry.png: petrol/cream breadth edition, Friday 4 Dec 2026, 41 stories."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PETROL = (6, 59, 63)
PETROL2 = (10, 84, 88)
CREAM = (246, 238, 220)
PAPER = (252, 248, 236)
INK = (24, 32, 32)
RED = (178, 34, 34)
GOLD = (201, 150, 44)
TEAL_TXT = (190, 224, 218)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def block(x, y, text, font, width, fill, lh):
    for line in wrap(text, font, width):
        d.text((x, y), line, font=font, fill=fill)
        y += lh
    return y

# ---------- masthead: petrol, full width ----------
d.rectangle([0, 0, W, 68], fill=PETROL)
d.rectangle([0, 68, W, 72], fill=GOLD)
d.text((16, 8), "THE DAILY SIGNAL", font=f(FSB, 34), fill=CREAM)
d.text((16, 46), "ALL THE NEWS THAT CHECKED OUT  ·  TWO SOURCES EACH", font=f(FB, 10), fill=TEAL_TXT)
r = "FRIDAY 4 DECEMBER 2026"
d.text((W - 16 - d.textlength(r, font=f(FB, 19)), 10), r, font=f(FB, 19), fill=CREAM)
r2 = "41 STORIES  ·  13 LEADS  ·  28 ALSO"
d.text((W - 16 - d.textlength(r2, font=f(FB, 11)), 38), r2, font=f(FB, 11), fill=GOLD)

# ---------- hero row ----------
# Hormuz CLAIM card, petrol, left
d.rectangle([14, 80, 508, 240], fill=PETROL)
d.rectangle([14, 80, 508, 86], fill=RED)
d.text((26, 94), "5 · IRAN — STRAIT OF HORMUZ", font=f(FB, 12), fill=GOLD)
d.rectangle([392, 92, 496, 116], fill=RED)
d.text((404, 96), "⚠ CLAIM", font=f(FB, 14), fill=(255, 255, 255))
block(26, 120, "IRGC: 3 TANKERS HIT MINES, BURNING", f(FB, 21), 470, CREAM, 24)
block(26, 170, "IRGC claimed Friday 3 tankers struck mines overnight in the Strait of Hormuz "
      "and burned — 2 north of Khasab, 1 near Musandam. No names/casualties; not "
      "independently verified. Distinct from 1 Dec and 3 Dec claims.", f(FR, 12), 470, TEAL_TXT, 15)
d.text((26, 220), "AP · Arab News   —   STATUS: CLAIM", font=f(FB, 10), fill=GOLD)

# Papua hero, paper, right top
d.rectangle([520, 80, 1010, 240], fill=PAPER, outline=PETROL, width=3)
d.text((534, 90), "1 · INDONESIA — PAPUA / KENDARI", font=f(FB, 12), fill=RED)
d.text((534, 108), "64", font=f(FB, 62), fill=RED)
d.text((640, 116), "DEAD IN UNREST", font=f(FB, 24), fill=INK)
d.text((640, 146), "62 Papua + 2 Kendari", font=f(FB, 15), fill=PETROL2)
block(534, 178, "Police said Friday 62 people were killed in Papua plus 2 in Kendari "
      "(64 across the unrest, mainly 1–2 Dec — not all on Friday); 69 injured, "
      "11,111 displaced. Wamena alone: 39 dead.", f(FR, 12), 462, INK, 15)
d.text((534, 220), "Reuters · AP   —   STATUS: OFFICIAL", font=f(FB, 10), fill=PETROL2)
# mini scene: ridge line
for i, hh in enumerate([18, 30, 22, 38, 26, 34, 20]):
    x = 880 + i * 17
    d.polygon([(x, 176), (x + 9, 176 - hh), (x + 18, 176)], fill=PETROL2)

# ---------- checker grid 4 x 3 ----------
cards = [
 ("9 · MARKETS — CRYPTO", "BITCOIN TESTS $50,000",
  "Friday tested $50,000, ~$51,100 intraday, lowest since Aug 2024 (CoinDesk); US spot "
  "Bitcoin ETFs lost $715.6m Thursday. Friday snapshot, not a close.",
  "CoinDesk · Reuters — TODAY"),
 ("2 · RUSSIA — NUCLEAR SITE", "5 DEAD AT SAROV",
  "Five staff died at Sarov nuclear-weapons centre Thu night 3 Dec, disclosed Friday. "
  "Official: gunpowder charge self-detonated at conventional ammo facility; fire out, "
  "radiation normal, no public threat.",
  "Reuters · AP — OFFICIAL"),
 ("11 · SOUTH KOREA — COURTS", "YOON: 30 → 23 YEARS",
  "Seoul appeals court Friday cut Yoon Suk Yeol's sentence 30→23 years in the North Korea "
  "drone case tied to a 2024 martial-law pretext; Kim Yong-hyun 23 years, Yeo In-hyung 10.",
  "Reuters · Yonhap — CONFIRMED"),
 ("8 · INDIA — RATES", "RBI HIKES 50BP TO 6.00%",
  "Friday repo rate 5.50%→6.00%, MPC vote 5–1; October retail inflation 6.09%, above the "
  "6% tolerance ceiling; stance stays “calibrated tightening”.",
  "RBI · Reuters — OFFICIAL"),
 ("4 · GAZA — AID", "CAMPS “DISASTER ZONES”",
  "Gaza Winter Emergency Committee Friday urged relocation to higher ground. 22,500 "
  "flooded/damaged tents announced Thursday; a 5-year-old drowned in Khan Younis Wednesday.",
  "Anadolu · ANTARA — REPORTED"),
 ("12 · NORTH KOREA — SUBMARINE", "SUB HULL NEARLY DONE",
  "S. Korean military-intel assessment disclosed Friday: first nuclear-powered sub, said "
  "8,700t, exterior in final construction stage; reactor/service date unclear.",
  "Reuters · Yonhap — REPORTED"),
 ("7 · UNITED STATES — JOBS", "PAYROLLS −6,000 IN NOV",
  "Released Friday: nonfarm payrolls −6,000 vs Reuters forecast +90,000; unemployment "
  "4.1%→4.0% as labour force shrank. October revised to +144,000.",
  "Reuters · BLS — OFFICIAL"),
 ("6 · RUSSIA — UK / FRANCE", "TRANSCRIPT ROW RISES",
  "Burnham–Macron dispute rose Friday: UK envoy Nigel Casey at Russia's MFA called "
  "transcript fake; France summoned senior Russian official in Paris. Summons announced "
  "Thu; alleged call 16 Oct.",
  "Reuters · AP — CONFIRMED"),
 ("10 · TECH — OPENAI", "REVENUE FLAT ~$50BN",
  "WSJ Friday: annualised revenue to end-November ~$50bn, flat ~2 months, ~20% below Q4 "
  "internal target; AI/chip shares pressured, Nvidia −~4% early. Media report, not results.",
  "WSJ · Investopedia — REPORTED"),
 ("13 · SAUDI ARABIA — HOUTHI", "MISSILE INTERCEPTED",
  "Saudi air defences intercepted a Houthi cruise missile toward the Riyadh region Friday, "
  "second straight night. Debris injuring four was Thursday, not Friday.",
  "Al Jazeera · Gulf News/SPA — REPORTED"),
 ("3 · UKRAINE — WAR", "SVERDLOV PLANT HIT",
  "Ukraine said it struck Sverdlov explosives plant, Dzerzhinsk (Nizhny Novgorod), "
  "overnight into Friday; targets incl. GRAU 53rd Arsenal; governor: 2 industrial sites "
  "damaged by drones.",
  "Reuters · Ukraine General Staff — REPORTED"),
 ("AT A GLANCE", "NUMBERS OF THE DAY",
  "64 dead Papua+Kendari · 3 tankers (CLAIM) · −6,000 US payrolls · 6.00% RBI repo · "
  "$50k Bitcoin test · 8,700t N. Korea sub · 23 yrs Yoon · 41 stories, 2 sources each.",
  "See cards 1–13 — FRIDAY 4 DEC"),
]
gx, gy, cw, chh, gap = 14, 248, 242, 108, 8
for i, (kick, head, body, src) in enumerate(cards):
    col, row = i % 4, i // 4
    x, y = gx + col * (cw + gap), gy + row * (chh + gap)
    dark = (col + row) % 2 == 0
    d.rectangle([x, y, x + cw, y + chh], fill=PETROL if dark else PAPER,
                outline=PETROL, width=2)
    kc = GOLD if dark else RED
    hc = CREAM if dark else INK
    bc = TEAL_TXT if dark else INK
    d.text((x + 9, y + 6), kick, font=f(FB, 9), fill=kc)
    yy = block(x + 9, y + 19, head, f(FB, 13.5), cw - 18, hc, 15)
    block(x + 9, yy + 1, body, f(FR, 9.5), cw - 18, bc, 11)
    d.text((x + 9, y + chh - 14), src, font=f(FB, 8.5), fill=kc)

# ---------- ALSO ticker, middle ----------
ay = 592
d.rectangle([0, ay, 512, 884], fill=PETROL)
d.rectangle([512, ay, W, 884], fill=CREAM)
d.rectangle([0, ay, W, ay + 26], fill=RED)
d.text((16, ay + 4), "ALSO TODAY — 28 MORE, TWO SOURCES EACH  (14–41)", font=f(FB, 14), fill=CREAM)
also = [
 "14 OECD raises global growth forecast 3.2% in 2026, 3.3% 2027–28, published Fri — OECD · Reuters",
 "15 EU anti-subsidy duties Fri: China tyres 23.89–24.01%, light thermal paper 28.8–70.5%, 5 yrs — Reuters · MLex",
 "16 Mercosur leaders meet Montevideo Fri amid Milei–Lula tension; collective vs solo trade talks — Reuters · CNA",
 "17 Abby Choi's ex-husband + 2 ex-in-laws guilty Fri in Hong Kong, life sentences — AP · BBC",
 "18 Ethiopia parliament Fri: amended constitution effective 8 Dec; amendments passed Thu 3 Dec — Abay Times/Fana · EthioAffairs/EBC",
 "19 France+UK lead Paris conference Fri, ~40 states, on Russia “shadow fleet”, fuel-ship sanctions plan — Reuters · Le Monde",
 "20 Estonia FM Tsahkna, interview Fri: would close Baltic Sea to Russia if it attacks EU/NATO state — RND/Der Spiegel · DW",
 "21 Kyiv mayor Fri: day of mourning; city sometimes 700MW of 1,600MW needed — Reuters · SRN News",
 "22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi Arabia — officially training accident, others link Houthi attack — SANA · Middle East Eye",
 "23 Trump Fri: doesn't expect Putin at Florida G20 summit 14–15 Dec; Russia to send senior official — AP · NY Post",
 "24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m fine; outcome unconfirmed at cut-off — Reuters · AP",
 "25 Japan weighs 5-yr defence budget ~¥70tn ($439bn) vs current ¥43tn plan; final undecided — Reuters · Traders Union",
 "26 France Fri to back EU authorisation of Tesla assisted-driving tech ahead of 15 Dec vote — Reuters · CryptoBriefing",
 "27 Six EU public banks plan defence-infrastructure fund ≥€500m in two funds, possible 2027 — Reuters · Euronext",
 "28 Tesla starts sending assisted-driving upgrade to some China models Fri; activation est. 2–6 wks after delivery + package — Reuters · CarNewsChina",
 "29 Kioxia files draft registration for US listing Fri; buyback up to 25% of shares, ¥2.2tn — Reuters · Morningstar",
 "30 AirAsia Fri: mandatory carbon surcharge RM2–RM15/passenger, intl flights from 15 Jan — Reuters · AFP",
 "31 Sensex closes Fri +429.57 (0.52%) at 83,796.94; Nifty +50.40 to 25,698.90 — Hindu BusinessLine · TradeBrains",
 "32 European shares open lower Fri, STOXX 600 −0.25% to 654.91 at 08:00 GMT after 6 rising sessions — Reuters · Sharecast",
 "33 Brent ~$93, gold ~$3,735/oz in Fri snapshot amid US–Iran tension, safe-haven demand — Moneycontrol/TradingView · Hindu BusinessLine",
 "34 Verstappen fastest Abu Dhabi GP FP1 Fri 1:26.381; Leclerc +0.254s, Hamilton +0.292 — BBC · F1i",
 "35 Real Madrid Fri extends captain Fede Valverde's contract to 30 Jun 2031 — Real Madrid · Reuters",
 "36 Andhra chase 204/5, beat Punjab 203/8 by 5 wkts Fri, first Syed Mushtaq Ali Trophy final — IANS · UniqueScores",
 "37 BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain, Sri Lanka home series 13–27 Dec — Reuters · ESPNcricinfo",
 "38 Capt Amarinder Singh quits BJP, returns to Congress Fri after 5 years — Hindu BusinessLine · Devdiscourse",
 "39 Esther Wanja Muthoni, Kenyan mother earlier sentenced 100 lashes in Saudi Arabia, back in Kenya Fri with baby; verdict overturned 28 Nov — People Daily · PS Korir Sing'Oei",
 "40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Islands, depth 10km — USGS via EarthquakeToday · Mastodon Earth Alerts",
 "41 Baroda beat Vidarbha by 7 wkts Fri, 167/3 chasing 162; face Andhra in Sunday final — Hollywoodbets Live Scores · TechWordNews",
]
buckets = [[], [], [], []]
loads = [0, 0, 0, 0]
for item in sorted(also, key=len, reverse=True):
    c = loads.index(min(loads))
    buckets[c].append(item); loads[c] += len(item)
for b in buckets:
    b.sort(key=lambda t: int(t.split()[0]))
cols = [t for b in buckets for t in b]
colw = 242
for c in range(4):
    x = 14 + c * (colw + 8)
    y = ay + 32
    for item in buckets[c]:
        y = block(x, y, item, f(FR, 9.8), colw, CREAM if c < 2 else INK, 11) + 3
        d.line([x, y - 2, x + colw, y - 2], fill=PETROL2, width=1)

# ---------- bottom: cream map left + DATE CHECK band ----------
by = 884
d.rectangle([14, by, 368, 1010], fill=(238, 230, 205), outline=PETROL, width=2)
d.text((24, by + 6), "WHERE IT HAPPENED", font=f(FB, 11), fill=PETROL)
# schematic continents
for (x0, y0, x1, y1) in [(30, by+34, 110, by+78), (70, by+82, 118, by+118),
                         (150, by+36, 215, by+66), (168, by+68, 212, by+112),
                         (222, by+30, 330, by+72), (272, by+76, 322, by+104),
                         (322, by+96, 356, by+116)]:
    d.ellipse([x0, y0, x1, y1], fill=(196, 214, 196), outline=PETROL2, width=1)
pins = [("7", 62, by+52), ("6", 178, by+44), ("2", 232, by+40), ("3", 222, by+50),
        ("4", 205, by+60), ("13", 218, by+72), ("5", 228, by+80), ("8", 262, by+66),
        ("12", 318, by+52), ("11", 326, by+62), ("1", 330, by+92)]
for label, x, y in pins:
    d.ellipse([x-8, y-8, x+8, y+8], fill=RED)
    tw = d.textlength(label, font=f(FB, 9))
    d.text((x - tw/2, y - 6), label, font=f(FB, 9), fill=(255, 255, 255))
d.text((24, by + 112), "Pins = lead-story locations (5 = Hormuz CLAIM)", font=f(FR, 9), fill=INK)

d.rectangle([376, by, 1010, 1010], fill=CREAM, outline=PETROL, width=2)
d.rectangle([376, by, 1010, by + 24], fill=RED)
d.text((388, by + 4), "DATE CHECK — NOT FRIDAY NEWS · QUARANTINE: THU 3 DEC", font=f(FB, 12), fill=(255,255,255))
quar = [
 "González returns to Venezuela — 3 Dec",
 "Carney: Canada misses 2030 target — 3 Dec",
 "Kyiv mall attack, 4 dead — 3 Dec",
 "Nepal: 3,915 missing declared dead — 3 Dec",
 "WMO record El Niño warning — 3 Dec",
 "Kim Jong Un ends China visit — 3 Dec",
 "Jensen Huang Senate testimony — 3 Dec",
 "One-tanker Hormuz claim — 3 Dec (≠ Fri CLAIM)",
 "Houthi debris injures 4 in Riyadh — 3 Dec",
 "22,500 Gaza tents figure announced — 3 Dec",
]
for c in range(2):
    x = 388 + c * 318
    y = by + 32
    for item in quar[c * 5:(c + 1) * 5]:
        y = block(x, y, "✕ " + item, f(FR, 10.5), 308, INK, 12.5) + 2

img.save("entry.png")
print("saved entry.png", img.size)
