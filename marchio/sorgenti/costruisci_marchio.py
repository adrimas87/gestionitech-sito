"""Rigenera gli SVG del marchio da sorgenti/tavola_logo.dc.html (colonne di pioggia.py)."""
import re, sys
tavola, out = sys.argv[1], sys.argv[2]
s = open(tavola, encoding='utf-8').read()
defs = '\n'.join(re.findall(r'<g id="pF\d+"[^\n]*', s))
a = s.index('<g id="pF" '); b = s.index('<g id="pFFermo"'); c = s.index('<symbol', b)
pf = s[a:b].strip(); pff = s[b:c].strip()
LIV = '.o0{fill-opacity:.07}.o1{fill-opacity:.15}.o2{fill-opacity:.25}.o3{fill-opacity:.35}.o4{fill-opacity:.45}.o5{fill-opacity:.55}.o6{fill-opacity:.65}.o7{fill-opacity:.78}.o8{fill-opacity:.9}'
LIV_SITO = '.o0{fill-opacity:.3}.o1{fill-opacity:.38}.o2{fill-opacity:.46}.o3{fill-opacity:.54}.o4{fill-opacity:.62}.o5{fill-opacity:.7}.o6{fill-opacity:.78}.o7{fill-opacity:.88}.o8{fill-opacity:.95}'
BASE = ('.colonna{animation-name:cade;animation-timing-function:linear;animation-iteration-count:infinite}'
        '@keyframes cade{from{transform:translateY(0)}to{transform:translateY(36px)}}'
        '@media (prefers-reduced-motion: reduce){.colonna{animation:none}}.testa{fill:#fff}')

def g(chiaro, animato, velo):
    fondo = ('<use href="#gPath" fill="none" stroke="#24344F" stroke-width="7.4" stroke-linecap="round" stroke-linejoin="round"/>'
             '<circle cx="32.8" cy="10.2" r="2.3" fill="#24344F"/>') if chiaro else ''
    tinta = '' if chiaro else f'<rect x="2" y="4" width="36" height="36" fill="#22D3EE" fill-opacity="{velo}"/>'
    return f'{fondo}<g style="color:#22D3EE" mask="url(#maskG)">{tinta}<use href="#{"pF" if animato else "pFFermo"}" x="2" y="4"/></g>'

def svg(vb, livelli, animato, corpo):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="Gestioni Tech">
<style>{BASE}{livelli}</style>
<defs>
<path id="gPath" d="M27.5 15.5a9 9 0 1 0 2 7H21"/>
<mask id="maskG" maskUnits="userSpaceOnUse" x="2" y="4" width="36" height="36">
<use href="#gPath" fill="none" stroke="#fff" stroke-width="7.4" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="32.8" cy="10.2" r="2.3" fill="#fff"/>
</mask>
{defs}
{pf if animato else pff}
</defs>
{corpo}</svg>
'''

def testo(chiaro, x, y, fs):
    col, col2 = ('#0B0D1A', '#5B4BE0') if chiaro else ('#F2F4FF', '#8FA2FF')
    return (f'<text x="{x}" y="{y}" font-family="Sora, Inter, Segoe UI, Arial, sans-serif" font-size="{fs}" font-weight="700" '
            f'fill="{col}" letter-spacing="-0.3">Gestioni<tspan fill="{col2}" font-weight="500"> Tech</tspan></text>\n')

for chiaro in (False, True):
    for anim in (True, False):
        t = f"{'chiaro' if chiaro else 'scuro'}-{'animato' if anim else 'fermo'}"
        open(f'{out}/g-{t}.svg', 'w', encoding='utf-8', newline='\n').write(svg('2 4 36 36', LIV, anim, g(chiaro, anim, 0.08) + '\n'))
        open(f'{out}/logo-{t}.svg', 'w', encoding='utf-8', newline='\n').write(svg('0 0 250 44', LIV, anim, g(chiaro, anim, 0.08) + '\n' + testo(chiaro, 50, 30, 21)))
# logo del sito: G grande e piu' accesa
sito = ('<svg x="0" y="0" width="144" height="144" viewBox="2 4 36 36" overflow="visible">' + g(False, True, 0.2) + '</svg>\n'
        + testo(False, 158, 82, 29))
open(f'{out}/logo-sito.svg', 'w', encoding='utf-8', newline='\n').write(svg('0 0 385 144', LIV_SITO, True, sito))
