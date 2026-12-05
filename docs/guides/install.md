# Instal·lar i desinstal·lar el tema

## Via Marketplace / HACS

1. Publica el mirror d’aquest repositori a GitHub amb visibilitat pública. No cal donar-lo d’alta al catàleg general.
2. Obre Marketplace/HACS → menú de tres punts → **Custom repositories**.
3. Introdueix la URL real del mirror i selecciona **Theme**.
4. Instal·la **4Xlabs**. Segueix qualsevol avís de recàrrega.
5. Si Home Assistant encara no carrega temes, integra aquest fragment al `configuration.yaml` existent:

```yaml
frontend:
  themes: !include_dir_merge_named themes
```

No dupliquis la clau `frontend:` ni sobreescriguis la configuració existent. Si has modificat `configuration.yaml`, comprova la configuració i reinicia Home Assistant perquè llegeixi aquesta opció.

6. Executa l’acció `frontend.reload_themes` si escau i selecciona **4Xlabs** al perfil, en mode **Dark**.
7. Verifica una targeta nativa, una pantalla de configuració i els diàlegs. Canvia de tema per confirmar que el canvi és reversible.

## Via manual

1. Copia el fitxer del repositori `themes/forxlabs.yaml` a `/config/themes/forxlabs/forxlabs.yaml`.
2. Comprova l’include de `frontend.themes` anterior sense substituir la resta.
3. Recarrega els temes i selecciona **4Xlabs** al perfil en mode fosc.

## Desinstal·lació

1. Torna al tema predeterminat al perfil. Si havies imposat 4Xlabs a una vista o com a tema per defecte del servidor, retira també aquesta selecció.
2. Desinstal·la el tema des del Marketplace/HACS, o elimina només el fitxer/carpeta que has copiat manualment.
3. Recarrega els temes amb `frontend.reload_themes` i recarrega el navegador.
4. No eliminis `frontend.themes` si altres temes el necessiten. Els panells, scripts i automatitzacions no s’han modificat.

## Resolució d’incidències

- **No apareix:** comprova l’include, la ruta, la recàrrega i que no hi hagi una altra còpia amb la clau `4Xlabs`.
- **El panell segueix semblant LCARS:** les targetes personalitzades i els estils explícits poden ignorar un tema global. Aquest paquet no converteix les targetes ni redistribueix el dashboard.
- **La font canvia entre dispositius:** IBM Plex no s’empaqueta. S’usen fonts locals o les alternatives del sistema; no hi ha Google Fonts ni peticions externes.
- **Una actualització canvia un control:** algunes variables són internes del frontend. Revisa primer les variables afectades; evita injectar CSS a cegues.

L’estat d’instal·lació real encara és pendent; no hi ha captures de passos de Home Assistant perquè no s’ha desplegat.
