"""Chico Curumim za svitani, pohled z reky: scena pro unorovou stranku.

Prosincova scena (scene_village.py) se diva z vesnice k rece: reka je
vzadu, vesnice vpredu, Samauma vlevo. Tahle to otaci. Reka tece v popredi
s kanoi, vesnice stoji na brehu nad ni, Samauma je vpravo a nad pralesem
vlevo vychazi slunce.

Kresli se stejnymi tvary jako prosincova, aby obe stranky drzely jeden
rukopis: stromy, kupixawa a postavy se berou z scene_village.py a tady se
jen jinak rozmisti. Barvy si scene_village.py prepne sam podle VYPRAVA.
"""

import importlib.util
import pathlib

_spec = importlib.util.spec_from_file_location(
    "scene_village", pathlib.Path(__file__).parent / "scene_village.py")
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)

W, H = S.W, S.H
GREEN, MID, ZEM, CREAM = S.GREEN, S.GREEN_MID, S.TEAL, S.CREAM

out = []
add = out.append


def kus(ident, dx, dy, s=1.0):
    """Hotova skupina z prosincove sceny, posunuta na nove misto."""
    blok = next(b for b in S.out if b.startswith('<g id="%s"' % ident))
    return '<g transform="translate(%.1f %.1f) scale(%s)">%s</g>' % (dx, dy, s, blok)


add('<defs><path id="frond" d="M0 0 C 40 -28, 106 -25, 144 0 '
    'C 106 25, 40 28, 0 0 Z" /></defs>')

add("<!-- slunce nad pralesem -->")
add('<circle cx="300" cy="150" r="160" fill="#F8BC4C" opacity="0.26" />'
    '<circle cx="300" cy="150" r="98" fill="#F8BC4C" opacity="0.5" />'
    '<circle cx="300" cy="150" r="56" fill="#ED6E2C" opacity="0.9" />')

add("<!-- vzdaleny kopec -->")
add(f'<path d="M0 180 Q 170 126 340 158 Q 500 188 660 146 Q 830 100 1000 150 '
    f'Q 1110 182 1200 156 L1200 280 L0 280 Z" fill="{MID}" opacity="0.30" />')

add("<!-- prales za vesnici -->")
add(S.canopy_wall(246, 24, 96, 150, MID, 0.6))
add(S.jungle(262, 12, 118, 162, GREEN, skip=((860, 1160),)))
add(f'<g fill="{GREEN}">'
    + "".join(f'<ellipse cx="{x}" cy="{256 + (x % 7) - 3}" rx="{44 + (x % 5) * 8}" '
              f'ry="{34 + (x % 4) * 7}" />' for x in range(-20, 1240, 54))
    + '<rect x="-30" y="256" width="1260" height="22" /></g>')

add("<!-- breh, na kterem stoji vesnice -->")
add(f'<path d="M0 274 L1200 274 L1200 700 L0 700 Z" fill="{ZEM}" />')

add("<!-- hamaky mezi kuly -->")
add(kus("hamaky", -1050, -40))

add("<!-- kupixawa -->")
add(f'<g id="kupixawa">{S.kupixawa(380, 430, 196, 86, 30)}</g>')

add("<!-- dum na kulech -->")
add(kus("hospedaria", -150, -50))

add("<!-- Samauma -->")
add(S.samauma(1000, 500, 380))

add("<!-- palmy -->")
add(S.palm(612, 446, 124, GREEN, lean=-0.05) + S.palm(1160, 468, 96, GREEN, lean=0.05))

add("<!-- ohen, kruh a hudba -->")
add(kus("ohniste", 30, -62) + kus("kruh", 30, -62) + kus("hudba", 30, -62))

add("<!-- bylinna lazen -->")
add(kus("lazen", -40, -80))

add("<!-- malovani kene a tance -->")
add(kus("kene", -90, -68) + kus("kene-vzor", -90, -68) + kus("tance", -30, -60))

add("<!-- reka Jordao v popredi -->")
add(f'<path d="M0 622 Q 300 606 600 624 Q 900 642 1200 618 L1200 700 L0 700 Z" '
    f'fill="{MID}" />')
add(f'<g fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round" '
    f'opacity="0.45">'
    '<path d="M90 656 Q 164 648 238 658" /><path d="M330 684 Q 404 692 478 684" />'
    '<path d="M840 664 Q 914 656 988 666" /><path d="M1010 690 Q 1070 684 1130 692" />'
    '</g>')
add(kus("kanoe", 87.5, 180.8, 1.25))


def svg():
    return (f'<svg class="scena__svg" viewBox="0 0 {W} {H}" '
            f'aria-hidden="true" focusable="false">\n' + "\n".join(out) + "\n</svg>")


# hotspoty: stejne klice jako v prosincove scene, jen na novych mistech
HOTSPOTS = [
    ("samauma",  941, 166),
    ("reka",     638, 626),
    ("kupixawa", 380, 340),
    ("hamaka",   800, 334),
    ("ohen",     278, 490),
    ("lazen",    609, 524),
    ("kene",     816, 538),
    ("tance",   1042, 562),
]
