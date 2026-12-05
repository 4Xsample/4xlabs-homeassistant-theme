# Disseny del tema 4Xlabs

## Paleta

Es conserva el llenç `#061008`, panells `#0C1D10`, text `#CBE2CB`, secundari `#90AB91`, accent `#8CF486` i línia `#355E3B`. L’ambre `#E1BD75` és d’avís; error `#F28B82` i informació `#88C6EE` són adaptacions semàntiques per no convertir tots els estats en verd. Els controls perfilats tenen `#648A69` com a referència, no la línia decorativa fosca.

## Fons i geometria

El degradat radial prové de la guia visual. Targetes de 12 px, marcs d’1 px i ombra interior subtil. No s’imposa la forma als botons només d’icona. No hi ha textura CRT, parpelleig, halo sobre text ni cap capa que pugui capturar els clics.

## Tipografia

Capçaleres i codi: IBM Plex Mono → DejaVu Sans Mono → monospace. Cos: IBM Plex Sans → system-ui → sans-serif. El tema no descarrega fonts ni en distribueix: les alternatives del sistema són una decisió deliberada per mantenir una instal·lació de tema autocontinguda. No es garanteix una reproducció tipogràfica idèntica entre dispositius.

## Límits

Una sola variant fosca. No reescriu targetes LCARS, ni modifica dashboards, entitats o automatitzacions. No canvia tots els radis interns de controls ni garanteix focus ambre a components que no exposin variables adequades. La signatura no s’injecta al shell: un tema YAML no té una ranura nativa per a aquest recurs; es reserva per a una futura capçalera o peu de dashboard, si s’autoritza.

## Verificació

El validador comprova el format, les variables requerides, la manca de dependències remotes i el contrast de parelles planes. La maqueta de [previsualització](../screenshots/01-theme-preview.png) és una pàgina independent amb dades fictícies; no acredita el resultat al frontend real. Cal revisar contrast renderitzat, focus, teclat, mòbil i targetes natives després d’instal·lar.
