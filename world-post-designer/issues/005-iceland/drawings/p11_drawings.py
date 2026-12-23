"""Issue 005 page 11 drawings. Usage: python3 p11_drawings.py strip OUT.svg  (photo folder in the PHOTOS env var)

strip: the four White House photographs of 10-12 October 1986 laid out as a strip of film on a contact sheet, with the roll and
  frame numbers on the edge and a red grease-pencil box round the last frame, as a picture editor marks the one to print.
  Photographs: Ronald Reagan Presidential Library, White House Photo Collection (US federal works, public domain):
    C37391-18  Fri 10 Oct 1986, Reagan and President Vigdís Finnbogadóttir at Bessastaðir (the file's own caption; the gallery
               says Höfði, wrongly: see research_notes/verify-hofdi-dayoff-1940.md, section 2)
    C37401-8A  Sat 11 Oct 1986, "Arrival of General Secretary Mikhail Gorbachev at Hofdi House"
    C37409-29  Sat 11 Oct 1986, at the table, with the two interpreters (gallery caption)
    C37428-18  Sun 12 Oct 1986, "departure after final meeting" (roll C37428, photographer Souza)
  The film, sprocket holes and markings are drawn; nothing in the photographs is changed apart from the crop to 3:2.
offer: Reagan's offer as read out after the break on Sunday 12 October 1986, from the American record (FRUS 1981-88 vol. V, doc 308,
  p. 1337, public domain): ten years in the ABM Treaty with research, development and testing "which is permitted by the ABM Treaty";
  strategic offensive arms cut by 50 percent "through 1991"; all remaining offensive ballistic missiles gone "by the end of 1996";
  either side free to deploy defences after ten years. Gorbachev's "laboratory" (pp. 1337-41) and the all-nuclear-weapons exchange
  (p. 1340). The wedge is a schematic of the order of the cuts, not a count of weapons.
"""
import base64, os, sys
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

GRAVEL = '#d3cbbb'
FRAMES = [('reagan_c37391-18_vigdis.jpg', 'C37391', '18'), ('reagan_c37401-8a.jpg', 'C37401', '8A'),
          ('reagan_c37409-29.jpg', 'C37409', '29'), ('reagan_c37428-18_goodbye.jpg', 'C37428', '18')]


def strip(out):
    W, H, o = start('312x62.2')
    o.pop()                                  # no frame rule round the whole drawing
    M, G, BAND = 3.5, 3.5, 6.55
    FW = (W - 2 * M - 3 * G) / 4
    FH = FW / 1.5
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{INK}"/>')
    # sprocket holes along both edges
    pitch, hw, hh = 6.2, 3.1, 2.15
    n = int((W - 2) / pitch)
    x0 = (W - (n - 1) * pitch) / 2
    for i in range(n):
        cx = x0 + i * pitch
        for cy in (BAND / 2, H - BAND + 0.45 + hh / 2):
            o.append(f'<rect x="{cx - hw / 2:.2f}" y="{cy - hh / 2:.2f}" width="{hw}" height="{hh}" rx="0.45" fill="{CRUMB}"/>')
    pdir = os.environ.get('PHOTOS', '.')
    for i, (f, roll, fr) in enumerate(FRAMES):
        x = M + i * (FW + G); y = BAND
        b64 = base64.b64encode(open(os.path.join(pdir, f), 'rb').read()).decode()
        o.append(f'<clipPath id="c{i}"><rect x="{x:.3f}" y="{y:.3f}" width="{FW:.3f}" height="{FH:.3f}"/></clipPath>')
        o.append(f'<image x="{x:.3f}" y="{y:.3f}" width="{FW:.3f}" height="{FH:.3f}" preserveAspectRatio="xMidYMid slice" '
                 f'clip-path="url(#c{i})" href="data:image/jpeg;base64,{b64}"/>')
        # edge printing, as on a contact sheet: the library's roll and frame number under each frame
        text(o, x + 1.2, H - 1.05, f'{roll}', 1.75, fam='Oswald', weight=500, fill=GRAVEL, ls=0.25)
        text(o, x + FW - 1.2, H - 1.05, f'▸ {fr}', 1.75, 'end', fam='Oswald', weight=500, fill=GRAVEL, ls=0.25)
    # grease-pencil box round frame 4, slightly uneven, as drawn by hand
    x = M + 3 * (FW + G); y = BAND
    pts = [(x - 1.6, y - 1.9), (x + FW * 0.5, y - 2.25), (x + FW + 1.7, y - 1.7), (x + FW + 1.5, y + FH * 0.5),
           (x + FW + 1.9, y + FH + 1.8), (x + FW * 0.45, y + FH + 2.15), (x - 1.8, y + FH + 1.6), (x - 1.45, y + FH * 0.45),
           (x - 1.5, y - 1.3)]
    d = 'M' + ' L'.join(f'{px:.2f},{py:.2f}' for px, py in pts)
    o.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="0.95" opacity="0.92"/>')
    finish(o, out, 'strip')


def offer(out):
    W, H, o = start('206.67x90')
    o.pop()
    CLAY, GRAV = '#e6dcc6', '#d3cbbb'
    text(o, 0, 5.0, 'THE OFFER ON THE TABLE', 4.6, fam='Oswald', weight=600, ls=0.5)
    text(o, 0, 9.6, 'What Reagan read out after the break, at about 5.30 on the Sunday afternoon, from the American record', 2.6, italic=True, fill=SOFT)
    TX0, TX1 = 31.0, W - 1.0
    yw = (TX1 - TX0) / 11
    X = lambda yr: TX0 + (yr - 1987) * yw        # the start of a year
    # year ruler
    yR = 16.0
    o.append(f'<line x1="{TX0}" y1="{yR}" x2="{TX1}" y2="{yR}" stroke="{INK}" stroke-width="0.3"/>')
    for k in range(12):
        x = X(1987 + k)
        o.append(f'<line x1="{x:.2f}" y1="{yR - 1.2}" x2="{x:.2f}" y2="{yR}" stroke="{INK}" stroke-width="0.3"/>')
        if k < 11:
            lab = str(1987 + k) if k < 10 else '1997 →'
            text(o, x + yw / 2, yR - 2.0, lab, 2.5, 'middle', 'Oswald', 500 if k < 10 else 400, INK if k < 10 else SOFT, ls=0.3)
    # the two five-year halves
    for a, b, s_ in ((1987, 1992, 'THE FIRST FIVE YEARS, TO 1991'), (1992, 1997, 'THE NEXT FIVE, TO THE END OF 1996')):
        x0, x1 = X(a) + 0.6, X(b) - 0.6
        o.append(f'<path d="M{x0:.2f},{yR + 4.2} V{yR + 3.0} H{x1:.2f} V{yR + 4.2}" fill="none" stroke="{SOFT}" stroke-width="0.3"/>')
        text(o, (x0 + x1) / 2, yR + 2.3, s_, 2.0, 'middle', 'Oswald', 500, SOFT, ls=0.5)
    def rowlab(y, lines):
        for i, l in enumerate(lines):
            text(o, 0, y + i * 3.4, l, 2.9, fam='Oswald', weight=600, ls=0.6)
    # row A: the cuts, as a wedge
    yB, hA = 46.5, 23.0
    rowlab(yB - hA + 3.5, ['THE CUTS'])
    xa, xm, xe = X(1987), X(1992), X(1997)
    o.append(f'<polygon points="{P([(xa, yB - hA), (xm, yB - hA / 2), (xm, yB), (xa, yB)])}" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<polygon points="{P([(xm, yB - hA / 2), (xe, yB), (xm, yB)])}" fill="{CLAY}" stroke="{INK}" stroke-width="0.35"/>')
    text(o, xa + 2.2, yB - 8.6, 'Strategic offensive arms', 3.1, fam='Fraunces', weight=600)
    text(o, xa + 2.2, yB - 4.4, 'cut by half', 3.1, fam='Fraunces', weight=600)
    text(o, xm + 2.2, yB - hA / 2 - 6.6, 'All remaining offensive ballistic', 3.1, fam='Fraunces', weight=600)
    text(o, xm + 2.2, yB - hA / 2 - 2.4, 'missiles eliminated', 3.1, fam='Fraunces', weight=600)
    o.append(f'<circle cx="{xe:.2f}" cy="{yB:.2f}" r="1.15" fill="{RED}"/>')
    text(o, xe + 2.0, yB + 0.9, 'None left', 2.5, 'start', 'Oswald', 500, RED, ls=0.3)
    # row B: all nuclear weapons, talked of
    yC = 58.0
    rowlab(yC - 1.0, ['AND THEN?'])
    o.append(f'<path d="M{xa:.2f},{yC} H{xe - 1.6:.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.6 1.0"/>')
    o.append(f'<polygon points="{P([(xe, yC), (xe - 2.2, yC - 1.1), (xe - 2.2, yC + 1.1)])}" fill="{RED}"/>')
    text(o, xa + 2.2, yC - 2.0, 'All nuclear weapons? “It would be fine with him,” Reagan; “We can eliminate them,” Gorbachev; “Let’s do it,” Shultz', 2.6, 'start', 'Newsreader', 400, INK, italic=True)
    text(o, xa + 2.2, yC + 4.0, 'Talked of across the table, never agreed', 2.5, 'start', 'Oswald', 500, RED, ls=0.3)
    # row C: defences, and the word
    y0, hB = 66.0, 10.5
    rowlab(y0 + 4.2, ['DEFENCES'])
    o.append(f'<rect x="{xa:.2f}" y="{y0}" width="{xe - xa:.2f}" height="{hB}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    text(o, xa + 2.2, y0 + 4.2, 'Neither side leaves the ABM Treaty, and research, development and testing go on', 2.75)
    text(o, xa + 2.2, y0 + 8.1, '“which is permitted by the ABM Treaty”', 2.75, italic=True)
    o.append(f'<path d="M{xe + 0.8:.2f},{y0 + hB / 2} H{TX1 - 1.2:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<polygon points="{P([(TX1 - 0.4, y0 + hB / 2), (TX1 - 2.4, y0 + hB / 2 - 1.1), (TX1 - 2.4, y0 + hB / 2 + 1.1)])}" fill="{INK}"/>')
    for i, l in enumerate(['After ten years,', 'either side may', 'deploy defences']):
        text(o, TX1, y0 + hB + 3.4 + i * 3.0, l, 2.4, 'end', fam='Newsreader', fill=INK)
    cx = X(1991) + 4
    o.append(f'<text x="{cx:.2f}" y="{y0 + hB + 4.4:.2f}" font-family="Fraunces" font-weight="600" font-size="2.9" fill="{RED}">Gorbachev: only in the <tspan font-style="italic">“laboratory”</tspan></text>')
    text(o, cx, y0 + hB + 8.2, 'Reagan: no. The talks ended there.', 2.6, 'start', 'Newsreader', 400, RED, italic=True)
    o.append(f'<path d="M{cx - 1.4:.2f},{y0 + hB + 3.4} C{cx - 3.5:.2f},{y0 + hB + 3.4} {cx - 5.0:.2f},{y0 + hB + 1.6} {cx - 5.0:.2f},{y0 + hB - 1.6}" fill="none" stroke="{RED}" stroke-width="0.45"/>')
    o.append(f'<polygon points="{P([(cx - 5.0, y0 + hB - 2.4), (cx - 6.0, y0 + hB - 0.6), (cx - 4.0, y0 + hB - 0.6)])}" fill="{RED}"/>')
    finish(o, out, 'offer')


if __name__ == '__main__':
    {'strip': strip, 'offer': offer}[sys.argv[1]](sys.argv[2])
