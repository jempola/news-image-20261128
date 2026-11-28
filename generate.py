#!/usr/bin/env python3
"""Draw the front page for Saturday 28 November 2026 as a 1024x1024 PNG.

One-page newspaper: masthead, lead story (Kunar school blast), two
second-row stories (Ukraine drone night, Taiwan votes), three third-row
stories (Victoria, Riyadh, Gaza), plus an "Also today" ticker.
All drawing is Pillow primitives; all stories are real news first
reported on Saturday 28 November 2026 (AP / Reuters / One Turn roundups
checked this session). No photos, no copied artwork, no network.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RULE = (18, 18, 18)
ACCENT = (158, 27, 27)      # deep newspaper red
MUTED = (90, 84, 74)
SKY = (176, 205, 224)
SMOKE = (120, 120, 118)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=1.28):
    """Draw wrapped paragraph; return y below the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def headline(draw, x, y, text, fnt, width, fill=INK, leading=1.08):
    return para(draw, x, y, text, fnt, width, fill=fill, leading=leading)


def kicker(draw, x, y, text):
    f = SANS_B(13)
    draw.text((x, y), text.upper(), font=f, fill=ACCENT)
    return y + 19


def rule(draw, x0, y, x1, w=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=w)


def draw_school(draw, x, y, w, h):
    """Small schoolhouse with a smoke plume: lead illustration."""
    # sky block
    draw.rectangle([x, y, x + w, y + h], fill=(226, 234, 238))
    # ground
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(196, 186, 160))
    # smoke plume: rising grey puffs
    cx = x + w - 70
    for i, (dx, dy, r) in enumerate([(0, 0, 26), (-16, -22, 22), (10, -40, 20),
                                     (-8, -58, 16), (6, -74, 12)]):
        draw.ellipse([cx + dx - r, y + 52 + dy - r, cx + dx + r,
                      y + 52 + dy + r], fill=SMOKE)
    # blast star at the depot (behind the school, right side)
    bx, by = x + w - 46, y + h - 66
    star = []
    for i in range(12):
        ang = i * 3.14159 / 6
        r = 26 if i % 2 == 0 else 11
        star.append((bx + r * 0.96 ** 0 * __import__("math").cos(ang),
                     by + r * __import__("math").sin(ang)))
    draw.polygon(star, fill=(232, 164, 32), outline=(158, 27, 27))
    # school building
    bx0, by0 = x + 26, y + h - 96
    bw, bh = 150, 70
    draw.rectangle([bx0, by0, bx0 + bw, by0 + bh], fill=(214, 196, 168),
                   outline=INK, width=2)
    draw.polygon([(bx0 - 8, by0), (bx0 + bw + 8, by0),
                  (bx0 + bw // 2, by0 - 34)], fill=(122, 54, 44),
                 outline=INK)
    for wx in range(4):
        draw.rectangle([bx0 + 14 + wx * 36, by0 + 14,
                        bx0 + 34 + wx * 36, by0 + 34],
                       fill=(70, 96, 122), outline=INK)
    draw.rectangle([bx0 + bw // 2 - 11, by0 + bh - 28,
                    bx0 + bw // 2 + 11, by0 + bh],
                   fill=(90, 60, 40), outline=INK)
    draw.text((x + 10, y + h - 18), "ASADABAD, KUNAR",
              font=SANS_B(11), fill=MUTED)


def draw_drone(draw, x, y, w, h):
    """Quadcopter drone over a night sky: Ukraine illustration."""
    draw.rectangle([x, y, x + w, y + h], fill=(28, 34, 48))
    for sx, sy in [(18, 16), (w - 30, 26), (34, h - 22), (w - 16, h - 14)]:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                     fill=(240, 240, 220))
    cx, cy = x + w // 2, y + h // 2
    # rotor arms
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        ex, ey = cx + dx * 34, cy + dy * 22
        draw.line([(cx, cy), (ex, ey)], fill=(200, 200, 200), width=3)
        draw.ellipse([ex - 12, ey - 4, ex + 12, ey + 4], fill=(150, 150, 150))
    draw.ellipse([cx - 20, cy - 12, cx + 20, cy + 12], fill=(120, 130, 145),
                 outline=(220, 220, 220))
    draw.ellipse([cx - 6, cy - 4, cx + 6, cy + 4], fill=(232, 164, 32))


def draw_ballot(draw, x, y, w, h):
    """Ballot box with a slip going in: Taiwan illustration."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
    # ballot slip
    draw.polygon([(x + w // 2 - 8, y + 8), (x + w // 2 + 26, y + 2),
                  (x + w // 2 + 22, y + 42), (x + w // 2 - 12, y + 46)],
                 fill=(255, 255, 255), outline=INK)
    draw.line([(x + w // 2 - 2, y + 18), (x + w // 2 + 16, y + 16)],
              fill=ACCENT, width=2)
    draw.line([(x + w // 2 - 2, y + 26), (x + w // 2 + 14, y + 24)],
              fill=INK, width=2)
    # box
    bx0, by0 = x + 18, y + 52
    bw, bh = w - 36, h - 62
    draw.rectangle([bx0, by0, bx0 + bw, by0 + bh], fill=(42, 92, 66),
                   outline=INK, width=2)
    draw.rectangle([bx0 + 12, by0 - 6, bx0 + bw - 12, by0 + 2], fill=INK)
    draw.text((bx0 + 10, by0 + 12), "VOTE", font=SANS_B(20), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30  # margin
    # outer frame
    d.rectangle([M - 8, M - 8, W - M + 8, H - M + 8], outline=INK, width=3)
    d.rectangle([M - 3, M - 3, W - M + 3, H - M + 3], outline=INK, width=1)

    # ---- masthead ----
    y = 40
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(52)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, y), title, font=tf, fill=INK)
    y += 66
    sub = "SATURDAY  ·  28 NOVEMBER 2026"
    sf = SANS_B(20)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, y), sub, font=sf, fill=ACCENT)
    y += 30
    tag = "One day's news, on one page  —  from Kabul to Taipei, Kyiv to Melbourne"
    tgf = SERIF(15)
    tgw = d.textlength(tag, font=tgf)
    d.text(((W - tgw) / 2, y), tag, font=tgf, fill=MUTED)
    y += 26
    rule(d, M, y, W - M, 3)
    y += 7
    rule(d, M, y, W - M, 1)
    y += 12

    # ---- lead story ----
    lx, lw = M, W - 2 * M
    y = kicker(d, lx, y, "Afghanistan — the lead")
    y = headline(d, lx, y, "SCHOOL BLAST KILLS SEVEN IN AFGHANISTAN",
                 SERIF_B(38), lw)
    y += 6
    # lead body left, illustration right
    body_w = 590
    by = y
    by = para(d, lx, by,
              "An explosion at a depot storing mining explosives beside a "
              "middle school in Asadabad, in Kunar province, killed seven "
              "students on Saturday morning and wounded about 100 people, "
              "many of them children.",
              SERIF(19), body_w, leading=1.32)
    by += 4
    by = para(d, lx, by,
              "Officials said the blast appeared to have been caused by "
              "negligence at the depot, and warned the toll could rise.",
              SERIF(17), body_w, leading=1.32)
    draw_school(d, lx + body_w + 18, y - 6, 330, 168)
    y = max(by, y + 168) + 10
    rule(d, M, y, W - M, 2)
    y += 14

    # ---- row 2: two stories ----
    col_w = (W - 2 * M - 24) // 2
    row2_top = y
    # left: Ukraine
    cx = M
    yy = kicker(d, cx, row2_top, "Ukraine — war in the air")
    yy = headline(d, cx, yy, "RECORD DRONE NIGHT AS KYIV OFFERS A CEASEFIRE",
                  SERIF_B(25), col_w)
    yy += 4
    yy = para(d, cx, yy,
              "Russia said its defences shot down 1,246 Ukrainian drones "
              "overnight, a record claim that could not be verified. Kyiv "
              "said Moscow fired 162 drones in return — and proposed a "
              "Black Sea ceasefire to let food exports flow.",
              SERIF(16), col_w - 150, leading=1.3)
    draw_drone(d, cx + col_w - 138, row2_top + 92, 138, 96)
    d.text((cx + col_w - 138, row2_top + 92 + 100), "A RECORD NIGHT",
           font=SANS_B(10), fill=MUTED)
    # right: Taiwan
    cx = M + col_w + 24
    yy2 = kicker(d, cx, row2_top, "Taiwan — voting under pressure")
    yy2 = headline(d, cx, yy2, "TAIWAN VOTES AS CHINESE JETS CIRCLE THE ISLAND",
                   SERIF_B(25), col_w)
    yy2 += 4
    yy2 = para(d, cx, yy2,
               "Voters chose mayors and councils in 22 cities and counties, "
               "and decided a referendum on restarting nuclear power, as "
               "China sent 33 warplanes and eight warships around Taiwan.",
               SERIF(16), col_w - 150, leading=1.3)
    draw_ballot(d, cx + col_w - 138, row2_top + 92, 138, 96)
    d.text((cx + col_w - 138, row2_top + 92 + 100), "TAIPEI VOTES",
           font=SANS_B(10), fill=MUTED)
    y = max(yy, yy2, row2_top + 92 + 96 + 18) + 10
    rule(d, M, y, W - M, 1)
    y += 12

    # ---- row 3: three stories ----
    col3_w = (W - 2 * M - 48) // 3
    row3_top = y
    cols = [
        ("Australia — a state turns",
         "VICTORIA TURNS AS LABOR LOSES AFTER 12 YEARS",
         "The Liberals won a landslide in Victoria. "
         "Premier Ben Carroll conceded; Jess Wilson is set to become "
         "the state's first popularly elected woman premier."),
        ("Saudi Arabia — missile defence",
         "HOUTHI MISSILE AIMED AT RIYADH IS SHOT DOWN",
         "Saudi defences destroyed a cruise missile aimed at the "
         "capital — the third weapon type fired at the kingdom in "
         "72 hours."),
        ("Gaza — the aid workers",
         "ISRAEL ADMITS STRIKE THAT KILLED TWO MSF STAFF",
         "The Israeli military said it carried out the Gaza City "
         "strike that killed two Doctors Without Borders guards "
         "outside a clinic."),
    ]
    bottom = row3_top
    for i, (kick, head, body) in enumerate(cols):
        cx = M + i * (col3_w + 24)
        yy = kicker(d, cx, row3_top, kick)
        yy = headline(d, cx, yy, head, SERIF_B(21), col3_w)
        yy += 4
        yy = para(d, cx, yy, body, SERIF(15), col3_w, leading=1.3)
        bottom = max(bottom, yy)
        if i < 2:
            d.line([(cx + col3_w + 12, row3_top),
                    (cx + col3_w + 12, bottom)], fill=(180, 172, 156), width=1)
    y = bottom + 12
    rule(d, M, y, W - M, 2)
    y += 12

    # ---- ticker: also today ----
    y = kicker(d, M, y, "Also today — Saturday 28 November 2026")
    ticker = (
        "KENYA: cult leader Mackenzie guilty over 123 deaths  •  "
        "MYANMAR: wedding airstrike kills about 20  •  PERU: helicopter "
        "crash kills eight  •  GERMANY: record €556bn budget passes  •  "
        "MARKETS: S&P 500 up 1.6%, Brent near $91  •  SPAIN: snap polls "
        "Sunday, right ahead  •  UGANDA: first mRNA Ebola vaccine trial"
    )
    y = para(d, M, y, ticker, SANS(14), W - 2 * M, fill=(52, 48, 44),
             leading=1.35)
    y += 8
    rule(d, M, y, W - M, 1)
    y += 8

    # ---- footer ----
    foot = ("All stories happened, or were first reported, on Saturday 28 November 2026  ·  "
            "Sources: AP, Reuters  ·  The World in One Day — make.fun")
    ff = SANS(12)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, y), foot, font=ff, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
