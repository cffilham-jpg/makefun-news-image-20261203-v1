"""Render a compact newspaper front page, using only supplied story facts.

Pillow is needed only for this authoring script; main.py is standard library.
All artwork is constructed from geometric drawing primitives.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FONT = Path('/usr/share/fonts/truetype/dejavu')
PAPER = '#F7F4EA'
INK = '#172A30'
ACCENT = '#B7432E'


def font(size, bold=False):
    return ImageFont.truetype(str(FONT / ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')), size)


def label(draw, xy, text, size, width, bold=False, fill=INK):
    face = font(size, bold)
    assert draw.textlength(text, font=face) <= width, (text, size, width, draw.textlength(text, font=face))
    draw.text(xy, text, font=face, fill=fill, anchor='lt')


def icon(draw, x, y, kind):
    """Small symbolic marks, each made entirely from PIL shapes."""
    c = ACCENT
    if kind == 'ship':
        draw.polygon([(x,y+10),(x+26,y+10),(x+21,y+22),(x+6,y+22)], fill=c)
        draw.rectangle((x+9,y+1,x+17,y+9), fill=c)
    elif kind == 'vote':
        draw.rectangle((x+2,y+9,x+25,y+25), outline=c, width=3)
        draw.line((x+6,y+2,x+12,y+7,x+22,y), fill=c, width=3)
    elif kind == 'shield':
        draw.polygon([(x+2,y+2),(x+24,y+2),(x+23,y+16),(x+13,y+26),(x+3,y+16)], outline=c, width=3)
    elif kind == 'rain':
        for dx in (2,12,22):
            draw.line((x+dx,y+2,x+dx-3,y+14), fill=c, width=3)
        draw.line((x,y+23,x+8,y+19,x+17,y+23,x+26,y+19), fill=c, width=3)
    elif kind == 'chip':
        draw.rectangle((x+5,y+5,x+22,y+22), outline=c, width=3)
        for t in (8,17):
            draw.line((x+t,y,x+t,y+27), fill=c, width=2)
            draw.line((x,y+t,x+27,y+t), fill=c, width=2)
    elif kind == 'lock':
        draw.arc((x+5,y,x+22,y+20),180,360,fill=c,width=3)
        draw.rectangle((x+2,y+11,x+25,y+26), fill=c)
    elif kind == 'chart':
        draw.line((x,y+2,x+8,y+8,x+15,y+6,x+26,y+24), fill=c,width=4)
        draw.polygon([(x+26,y+24),(x+16,y+21),(x+25,y+14)],fill=c)
    elif kind == 'sun':
        draw.ellipse((x+6,y+6,x+21,y+21), outline=c,width=3)
        for a,b,cx,cy in ((13,0,13,3),(13,24,13,27),(0,13,3,13),(24,13,27,13)):
            draw.line((x+a,y+b,x+cx,y+cy),fill=c,width=3)
    elif kind == 'mountain':
        draw.line((x,y+25,x+10,y+3,x+17,y+16,x+22,y+9,x+28,y+25),fill=c,width=3)
    elif kind == 'building':
        draw.polygon([(x,y+8),(x+14,y),(x+28,y+8)],fill=c)
        for dx in (4,12,21):
            draw.rectangle((x+dx,y+11,x+dx+3,y+23),fill=c)
        draw.line((x,y+26,x+28,y+26),fill=c,width=3)
    elif kind == 'diplomacy':
        draw.line((x+2,y+1,x+2,y+27),fill=c,width=3)
        draw.polygon([(x+5,y+2),(x+26,y+2),(x+20,y+9),(x+26,y+16),(x+5,y+16)],fill=c)
    else:
        draw.ellipse((x+1,y+1,x+26,y+26),outline=c,width=3)
        draw.polygon([(x+13,y+7),(x+20,y+12),(x+17,y+21),(x+9,y+21),(x+6,y+12)],fill=c)


def skyline(draw):
    # Abstract Obolon skyline and a shopping centre with a visibly broken roof.
    for x,y,w in ((626,316,38),(672,298,34),(714,329,31),(904,308,34),(946,326,35)):
        draw.rectangle((x,y,x+w,405),outline=INK,width=3)
        for yy in range(y+10,394,17):
            draw.line((x+9,yy,x+w-8,yy),fill=INK,width=3)
    draw.polygon([(754,355),(790,355),(802,368),(818,350),(832,365),(894,355),(894,410),(754,410)],fill=ACCENT)
    draw.rectangle((767,382,785,410),fill=PAPER)
    draw.rectangle((843,382,880,396),fill=PAPER)
    draw.line((620,413,984,413),fill=INK,width=3)
    draw.line((806,339,815,326,809,317),fill=ACCENT,width=4)


STORIES = [
    ('Hormuz mine', 'IRGC: tanker caught fire', 'ship'),
    ('Israel talks', 'Eisenkot talks revived', 'vote'),
    ('Gaza force', '500 may go in 60 days', 'shield'),
    ('Gaza floods', '20,000+ tents hit', 'rain'),
    ('Huang testifies', 'Nvidia shares fall 1.3%', 'chip'),
    ('AI warning', 'Update encryption now', 'lock'),
    ('Bitcoin dives', 'Nearly 14% on Dec. 3', 'chart'),
    ('Record El Niño', 'Strongest since 1950s', 'sun'),
    ('Nepal toll', 'Death toll rises to 5,366', 'mountain'),
    ('India bills', 'Upper house: 177–65', 'building'),
    ('Kim ends visit', 'China: Xi talks; Tianjin', 'diplomacy'),
    ('Senegal boat', '100+ feared dead', 'ship'),
    ('Yamal out for 2026', 'Hamstring injury; at least five matches missed', 'ball'),
]


def render():
    image = Image.new('RGB', (1024,1024), PAPER)
    d = ImageDraw.Draw(image)
    d.rectangle((0,0,1023,91),fill=INK)
    label(d,(24,10),'THE WORLD IN ONE DAY',30,976,True,PAPER)
    label(d,(24,46),'Thursday, 3 December 2026',36,976,True,PAPER)
    for y,text in ((108,'KYIV HIT AGAIN:'),(188,'SHOPPING CENTRE'),(268,'STRUCK')):
        label(d,(24,y),text,72,976,True,ACCENT)
    label(d,(24,354),'At least 4 killed; German embassy',29,590)
    label(d,(24,391),'damaged, Berlin summons envoy',29,590)
    skyline(d)
    d.line((24,438,1000,438),fill=INK,width=3)
    top, step = 451, 80
    for i,(headline,summary,kind) in enumerate(STORIES):
        row,col = divmod(i,2)
        x,y = 24+col*500,top+row*step
        width = 976 if i == 12 else 476
        icon(d,x,y+5,kind)
        label(d,(x+37,y),headline,46,width-37,True)
        label(d,(x,y+46),summary,34,width)
        if row < 6:
            d.line((x,y+79,x+width,y+79),fill=INK,width=1)
    image.save(ROOT/'entry.png',optimize=True)
    assert (ROOT/'entry.png').stat().st_size <= 1048576
    print('Rendered entry.png: 1024 x 1024;', (ROOT/'entry.png').stat().st_size, 'bytes')


if __name__ == '__main__':
    render()
