# Marchio Gestioni Tech

La G del logo (stessa forma di prima) disegnata da colonne di lettere GESTIONI TECH
che scorrono come in Matrix, solo dentro la G. Scelto il 2026-12-04.

## File

| File | Uso |
|---|---|
| `logo-scuro-animato.svg` | G + scritta, per fondi scuri, animato (= `img/logo.svg` del sito) |
| `logo-scuro-fermo.svg` / `.png` | come sopra, fermo (stampa, documenti) |
| `logo-chiaro-animato.svg` | G + scritta, per fondi chiari: G blu-grigio scuro (#24344F), animato |
| `logo-chiaro-fermo.svg` / `.png` | come sopra, fermo: carta intestata, biglietti |
| `g-scuro-animato.svg`, `g-scuro-fermo.svg` / `.png` | solo la G, fondi scuri |
| `g-chiaro-animato.svg`, `g-chiaro-fermo.svg` / `.png` | solo la G, fondi chiari |
| `logo-sito.svg` | logo della testata del sito: G grande e piu' accesa (= `img/logo.svg`) |
| `icona-piccola.svg` | G piena nel quadrato viola-azzurro: icona del browser e misure sotto i 48 px (= `img/favicon.svg`) |

I PNG hanno lo sfondo trasparente (G 1024x1024, logo con scritta 2000x352): quelli "scuri"
vanno messi su un fondo scuro, su bianco quasi non si vedono.

Colori: lettere #22D3EE (teste bianche), velo nella G #22D3EE all'8% sul fondo scuro,
G chiara #24344F; scritta Sora 700/500 (#F2F4FF e #8FA2FF su scuro, #0B0D1A e #5B4BE0 su chiaro).

Sotto i 48 px le lettere diventano una grana: lì si usa `icona-piccola.svg`.
Chi ha "riduci movimento" attivo nel sistema vede gli animati fermi.

Negli SVG i caratteri (Sora, JetBrains Mono) si vedono solo se installati o caricati dalla pagina;
per la stampa usare i PNG, dove sono già disegnati.

## Sorgenti

- `sorgenti/pioggia.py`: genera le colonne di lettere (seme fisso 11: stesso disegno ogni volta).
  Ogni colonna ripete "GESTIONI TECH " letto dall'alto verso il basso, con uno spazio dopo TECH.
- `sorgenti/costruisci_marchio.py <tavola> <cartella>`: rigenera tutti gli SVG (anche `logo-sito.svg` = `img/logo.svg`).
- `sorgenti/tavola_logo.dc.html`: la tavola di presentazione con tutte le versioni
  (tela "Logo Gestioni Tech - G fatta di g" su claude.ai).
