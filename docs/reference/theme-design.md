# Disseny del tema 4Xlabs

## Temes inclosos a `themes/forxlabs.yaml`

El paquet defineix tres temes natius sense dependències de JavaScript ni `card-mod`:

1. **4Xlabs** (mode fosc): tema base de fòsfor verd (`#061008`, `#0C1D10`, `#CBE2CB`, `#90AB91`, `#8CF486`, `#355E3B`), degradat radial de fons i targetes amb radi de `12px`. Inclou tokens semàntics `mc-*` (`--mc-ink`, `--mc-paper`, `--mc-ink-inverted`, `--mc-rule`, `--mc-ghost`, `--mc-faint`, `--mc-chamfer-*`) perquè les targetes de la variant Monochrome Cyberpunk s’hi integrin sense configuració addicional.
2. **4Xlabs Monochrome Cyberpunk** (modes fosc i clar): aplica la variant Monochrome Cyberpunk de la identitat visual de 4Xlabs amb `ha-card-border-radius: 0px`, `ha-card-box-shadow: none`, tipografia `IBM Plex Mono` a tota la interfície i fons pla sense degradat:
   - **Mode fosc:** fòsfor verd `#8CF486` sobre `#061008` / `#0C1D10`, selecció de barra lateral invertida (`#061008` sobre `#8CF486`) i vores de `1px` en `#648A69`.
   - **Mode clar (tèrmic / e-ink):** tinta negra `#111111` sobre paper càlid `#F7F7F4` / `#ECECE8`, capçalera i seleccions en negatiu dur i estats estrictament monocroms.
3. **4Xlabs Monochrome OLED** (mode fosc): monocrom blanc pur `#FFFFFF` sobre `#000000` / `#0A0A0A` amb `0px` de radi i els mateixos tokens `mc-*`.

## Paleta i contrast

A **4Xlabs**, l’ambre `#E1BD75` és d’avís; error `#F28B82` i informació `#88C6EE` són adaptacions semàntiques per no convertir tots els estats en verd. A **4Xlabs Monochrome Cyberpunk** (mode clar) i **4Xlabs Monochrome OLED**, tots els estats es mantenen monocroms i el contrast de text i blocs invertits supera `4,5:1` (verificat automàticament a `tests/validate.py`).

## Tipografia

Capçaleres i codi: IBM Plex Mono → DejaVu Sans Mono → monospace. Cos a **4Xlabs**: IBM Plex Sans → system-ui → sans-serif; als temes **Monochrome**, tota la retícula usa `IBM Plex Mono`. El tema no descarrega fonts ni en distribueix.

## Límits

No inclou `card-mod` ni injecta JS: les formes avançades de la variant Monochrome Cyberpunk (xamflans reals a 45° amb doble vora, barres de tacs tèrmics, DataMatrix 2D, codis de barres SVG i arrays de bytes hex vius) pertanyen al repositori germà de targetes personalitzades (`4xlabs-ha-monochrome-cards`), que consumeix automàticament els tokens `--mc-*` exposats per aquests temes.

## Verificació

El validador comprova el format, les variables requerides (inclosos els tokens `mc-*`), la manca de dependències remotes i el contrast de parelles planes a tots tres temes i quatre modes. La maqueta de [previsualització](../screenshots/01-theme-preview.png) és una pàgina independent amb dades fictícies; no acredita el resultat al frontend real.
