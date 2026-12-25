# 4Xlabs — Tema de fòsfor verd per a Home Assistant

Un paquet de temes natius per donar coherència visual a Home Assistant amb la identitat de 4Xlabs: tema base de fòsfor verd, variant **Monochrome Cyberpunk** (fòsfor fosc i paper tèrmic clar B/N) i variant **Monochrome OLED**, amb tokens semàntics `--mc-*` llestos per al paquet germà de targetes personalitzades. No necessita cb-lcars, card-mod ni JavaScript.

![Maqueta del tema amb dades fictícies, no una captura de Home Assistant](docs/screenshots/01-theme-preview.png)

La primera versió implementa una variant fosca amb variables de tema. S’han verificat el YAML, el manifest, els contrastos de parelles planes i la renderització de la maqueta. L’aplicació i el contrast de components reals de Home Assistant 2026.12 continuen pendents; no es presenta com una integració visual ja validada en producció.

## Estat del projecte

- **Maduresa:** prova de concepte.
- **Versió interna:** `0.2.0-dev`.
- **Funciona:** tres temes natius (quatre modes) a `themes/forxlabs.yaml`, tokens `--mc-*`, format de repositori HACS, validador executable amb comprovació de contrast i previsualització sense xarxa.
- **Pendent:** instal·lació i repàs visual a Home Assistant; mirror públic de GitHub per al Marketplace; variants futures segons ús.

## Instal·lació i execució ràpida

Per validar localment:

```sh
uv run --with pyyaml python tests/validate.py
uv run --with pyyaml python scripts/build-preview.py
```

Per instal·lar: copia `themes/forxlabs.yaml` a `/config/themes/forxlabs/forxlabs.yaml`, assegura’t que `frontend.themes` carrega aquest directori, recarrega els temes i selecciona **4Xlabs**, mode fosc, al perfil. La [guia](docs/guides/install.md) explica les dues vies i la desinstal·lació.

El paquet està preparat per afegir el futur **mirror públic de GitHub** com a repositori personalitzat de tipus **Theme** al Marketplace/HACS. La URL del GitLab no és compatible amb aquest mecanisme.

## Documentació

1. [Instal·lar i desinstal·lar](docs/guides/install.md) — Marketplace, via manual i reversió.
2. [Disseny i límits](docs/reference/theme-design.md) — paleta, geometria, tipografia i compatibilitat.
3. [Decisions](docs/decision-log.md) — raons de l’empaquetament i de les dependències evitades.
4. [Fonts](docs/SOURCES.md) — identitat visual, Home Assistant i HACS.
5. [Context de treball](docs/PROJECT_CONTEXT.md) — què està verificat i què falta provar.

## Estructura del repositori

```text
themes/forxlabs.yaml    Tema instal·lable
hacs.json              Manifest de distribució
scripts/               Generador de maqueta
tests/                 Validació del paquet i contrast
docs/                  Guies, decisions i previsualització
```

## Llicència i crèdits

Codi del tema: MIT. Identitat visual: 4Xlabs / Jordi Rossell. No inclou ni modifica els recursos de marca originals ni distribueix fonts de tercers.
