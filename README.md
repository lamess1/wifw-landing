# Was ich dich fragen wollte – Landing Page

Public landing page for the iOS app "Was ich dich fragen wollte".

## Local preview

Open `index.html` directly or serve the folder:

```powershell
python -m http.server 8780
```

Then open `http://localhost:8780/`.

## Fragenpaket-Unterseiten

Die SEO-Unterseiten unter `fragen/` werden aus der App-JSON erzeugt. Texte pro Paket stehen in `tools/generate_pack_pages.py`.

```powershell
python tools/generate_pack_pages.py ../wasichdichfragenwollte/assets/packs/wifw_converted.json
```

Neue Unterseiten zusätzlich in `sitemap.xml` eintragen.
