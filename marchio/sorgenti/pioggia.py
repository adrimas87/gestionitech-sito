import random
LIV = [0.07, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.78, 0.9]

def livello(v):
    return min(range(len(LIV)), key=lambda i: abs(LIV[i] - v))

def blocco(nome, seed, rows=28, ncol=24):
    random.seed(seed)
    frase = list("GESTIONI TECH ")
    defs, cols, fermi = [], [], []
    step = 36.0 / rows
    for c in range(ncol):
        x = (c + 0.5) * 36.0 / ncol
        lv = [0] * rows
        head = [False] * rows
        for s in random.sample(range(rows), random.choice([1, 2, 2])):
            L = random.randint(6, 13)
            head[s] = True
            for k in range(1, L):
                r = (s - k) % rows
                if not head[r]:
                    lv[r] = max(lv[r], livello(0.95 - 0.85 * k / L))
        off = random.randrange(len(frase))
        g = []
        for r in range(rows):
            ch = frase[(r + off) % len(frase)]
            if ch == ' ':
                continue
            y = (r + 0.78) * step
            cl = 'testa' if head[r] else f'o{lv[r]}'
            g.append(f'<text y="{y:.2f}" class="{cl}">{ch}</text>')
        defs.append(f'<g id="{nome}{c}" transform="translate({x:.2f} 0)" font-family="JetBrains Mono, monospace" font-weight="700" text-anchor="middle" fill="currentColor">' + ''.join(g) + '</g>')
        dur = round(random.uniform(3.5, 9.0), 1)
        delay = round(-random.uniform(0, dur), 1)
        u = f'<use href="#{nome}{c}"></use><use href="#{nome}{c}" y="-36"></use>'
        cols.append(f'<g class="colonna" style="animation-duration: {dur}s; animation-delay: {delay}s">{u}</g>')
        sp = round((-delay / dur) * 36, 2)
        fermi.append(f'<g transform="translate(0 {sp})">{u}</g>')
    return ('\n'.join(defs)
            + f'\n<g id="{nome}" font-size="1.22">' + ''.join(cols) + '</g>'
            + f'\n<g id="{nome}Fermo" font-size="1.22">' + ''.join(fermi) + '</g>')

print(blocco('pF', 11))
