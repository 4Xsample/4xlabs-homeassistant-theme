# Decisions de disseny

## Tema natiu i distribució separada de la identitat

- **Estat:** adoptada per a la prova de concepte.
- **Context:** cal adaptar una identitat existent, amb instal·lació i retirada simples.
- **Opcions:** CSS injectat, targetes pròpies o variables de tema natives.
- **Decisió:** repositori separat amb un fitxer YAML sota `themes/` i `hacs.json`; GitLab és l’origen i GitHub el futur mirror de distribució que gestiona l’operador.
- **Conseqüències:** instal·lar no modifica dashboards. Marketplace/HACS només accepta repositoris públics de GitHub. No s’afegeix una URL de mirror inventada.

## Sense dependències de targetes, efectes o fonts remotes

- **Estat:** adoptada.
- **Context:** es prioritzen controls fiables i una aparença reconeixible sense efectes CRT.
- **Decisió:** només variables natives; cap JavaScript, card-mod, cb-lcars, animació o càrrega externa de fonts.
- **Conseqüències:** la base és reversible i lleugera; les targetes que imposen estils propis poden no seguir el tema. La signatura i els radis fins de botons queden fora d’aquest increment.

## Validació local separada del desplegament

- **Estat:** adoptada.
- **Decisió:** documentar la maqueta com a tal i no publicar captures de dades personals ni declarar compatible una interfície que encara no s’ha revisat en viu.
- **Conseqüències:** la versió continua `-dev` fins a la prova a Home Assistant.

## Estats actius de llum i escalfament en fòsfor verd

- **Estat:** adoptada.
- **Context:** en la prova real sobre Home Assistant, l’ambre `#E1BD75` a baixa opacitat sobre `#0C1D10` produeix un marró oliva a les barres de llum (`big-slider-card`) i a l’arc i halo del termòstat natiu; sense `disabled-color`, la pista inactiva del termòstat es mostrava en gris.
- **Decisió:** assignar `#8CF486` a `state-light-active-color` i `state-climate-heat-color`, reservar l’ambre `#E1BD75` per a avisos i focus, i definir `disabled-color` amb `#648A69`.
- **Conseqüències:** coherència cromàtica sobre fons fosc mantenint el tema 100% natiu sense `card-mod`; les icones enceses sense color RGB/CCT propi també passen a verd, i les bombetes que informen color propi poden mantenir el seu tint en targetes que el prioritzen.

## Variant Monochrome Cyberpunk i tokens `mc-*` sense `card-mod`

- **Estat:** adoptada.
- **Context:** es vol donar suport a la nova variant visual Monochrome Cyberpunk (`4xlabs-visual-identity`, revisió `b6c7eb6`) i a un paquet germà de targetes personalitzades (`4xlabs-ha-monochrome-cards`) amb suport per a mode fòsfor verd, paper tèrmic clar (e-ink) i OLED fosc.
- **Opcions:** afegir `card-mod-theme` al tema per retallar targetes natives, o mantenir el tema 100% natiu exposant tokens CSS `--mc-*` i delegar xamflans/SVG/hex a les targetes personalitzades.
- **Decisió:** incorporar els temes `4Xlabs Monochrome Cyberpunk` (modes fosc i clar) i `4Xlabs Monochrome OLED` dins `themes/forxlabs.yaml`, i exposar tokens `mc-ink`, `mc-paper`, `mc-ink-inverted`, `mc-rule`, `mc-ghost`, `mc-faint` i `mc-chamfer-*` a tots tres temes sense introduir `card-mod` ni JS.
- **Conseqüències:** el tema segueix sent 100% natiu, lleuger i compatible amb HACS sense dependències; les targetes personalitzades hereten automàticament la paleta monocroma activa en canviar entre fòsfor verd, paper tèrmic B/N o OLED.
