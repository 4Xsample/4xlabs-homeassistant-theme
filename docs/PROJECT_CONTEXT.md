# Context de treball

## Objectiu

Tema natiu 4Xlabs per a Home Assistant, fàcil d’instal·lar i retirar. Base visual: identitat v0.1, revisió `06f0e3b`. El repositori origen està publicat al GitLab de l’operador; l’operador gestionarà el mirror públic de GitHub.

## Estat

YAML i manifest creats. Hi ha proves de format, resolució de referències locals i contrast de colors plans; la previsualització és una maqueta independent amb dades fictícies. No s’ha modificat Home Assistant ni la identitat visual de referència.

## Acceptació pendent

Revisar contrast renderitzat, teclat, mòbil i targetes representatives amb les noves variants `v0.2.0` (`4Xlabs Monochrome Cyberpunk` fosc/clar i `4Xlabs Monochrome OLED`). No afirmar que una targeta amb CSS propi seguirà el tema global.

## Exploracions futures

- **Via soft de variables CSS per a controls (`0px`):** explorar l’addició de variables natives de forma (`--ha-border-radius-sm/md/lg/pill`, `--control-border-radius`, `--mdc-shape-small/medium`, `--chip-border-radius`) als temes `4Xlabs Monochrome Cyberpunk` i `4Xlabs Monochrome OLED` per quadrar botons i xips sense introduir `card-mod` ni injecció sobre el Shadow DOM de targetes de tercers.
