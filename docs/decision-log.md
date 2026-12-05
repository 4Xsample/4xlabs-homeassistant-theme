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
