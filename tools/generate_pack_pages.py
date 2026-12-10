"""Erzeugt die SEO-Unterseiten der Fragenpakete unter fragen/.

Aufruf aus dem Repo-Wurzelverzeichnis:
    python tools/generate_pack_pages.py ../wasichdichfragenwollte/assets/packs/wifw_converted.json

Die Paketdaten (Name, Unterkategorien, Fragenanzahl, Beispielfragen) kommen aus der
App-JSON. Die SEO-Texte pro Paket stehen unten in PAGES.
"""

import html
import json
import sys
from pathlib import Path

BASE = "https://lamess1.github.io/wifw-landing/"
APP_STORE = "https://apps.apple.com/de/app/was-ich-dich-fragen-wollte/id6830353100"
APP_ID = "6830353100"

PAGES = {
    "zwischen_uns": {
        "slug": "deep-talk-fragen",
        "nav": "Deep Talk Fragen",
        "title": "Deep Talk Fragen – tiefgründige Fragen für echte Gespräche",
        "description": "Deep Talk Fragen statt Smalltalk: 200 tiefgründige Fragen über Kindheit, Familie, Ängste und Träume. Fragenpaket „Zwischen uns“ in der App – kein Abo.",
        "h1": "Deep Talk Fragen für Menschen, die sich schon kennen",
        "intro": "Ihr kennt euch, aber wisst ihr auch, welcher Geruch den anderen sofort in die Kindheit zurückversetzt? Das Fragenpaket „Zwischen uns“ sammelt tiefgründige Fragen für Deep Talk mit Freunden, Partnern oder Geschwistern – für Abende, an denen ihr nicht über das Wetter reden wollt.",
        "audience": "Für alle, die sich schon kennen und tiefer gehen wollen: beste Freunde, Paare, Geschwister oder die Runde am Küchentisch. Ihr könnt zu zweit spielen oder in einer größeren Gruppe.",
        "extra": "Neugierig? Das kostenlose Probe-Paket „Zwischen uns — Probe“ enthält eine Auswahl dieser Fragen zum Ausprobieren.",
    },
    "zwischen_zwei": {
        "slug": "fragen-fuer-paare",
        "nav": "Fragen für Paare",
        "title": "Fragen für Paare – 200 Fragen, die euch näher bringen",
        "description": "Fragen für Paare über euren Anfang, den Alltag, Streit und eure Zukunft. 200 Paarfragen im Fragenpaket „Zwischen zwei“ – als App, ohne Abo.",
        "h1": "Fragen für Paare, die euch wieder näher bringen",
        "intro": "Was dachtest du bei unserem ersten Kuss? Wie stellst du dir uns in zwanzig Jahren vor? Das Fragenpaket „Zwischen zwei“ bringt Paare über das ins Gespräch, was im Alltag oft untergeht – vom Kennenlernen über kleine Reibereien bis zu gemeinsamen Plänen.",
        "audience": "Für frisch verliebte Paare genauso wie für Paare nach vielen gemeinsamen Jahren. Ideal für ein Date zu Hause, eine lange Autofahrt oder den Jahrestag.",
        "extra": "Für Gespräche über Nähe, Lust und Intimität gibt es das eigene Paket „Zwischen den Laken“.",
    },
    "zwischen_generationen": {
        "slug": "fragen-an-grosseltern",
        "nav": "Fragen an Großeltern",
        "title": "Fragen an Oma und Opa – Familiengeschichte im Gespräch",
        "description": "Fragen an Großeltern und Eltern über Herkunft, die Welt von damals und Lebenswege. 200 Fragen im Paket „Zwischen Generationen“ – Familiengeschichte bewahren.",
        "h1": "Fragen an Oma, Opa und Eltern: Familiengeschichte erzählen",
        "intro": "Woher kommt unsere Familie? Welches historische Ereignis hast du am stärksten miterlebt? Mit dem Fragenpaket „Zwischen Generationen“ stellen Enkel ihren Großeltern und Kinder ihren Eltern die Fragen, die man sich oft zu spät stellt – und die ältere Generation fragt zurück.",
        "audience": "Für Familienfeste, Besuche bei Oma und Opa oder ruhige Abende mit den Eltern. Die App weiß bei jeder Frage, ob die jüngere oder die ältere Generation fragt, und wechselt fair zwischen beiden Seiten.",
        "extra": "Tipp: Viele Familien halten die Antworten fest – als Sprachnachricht, Notiz oder kleines Familienbuch.",
    },
    "zwischen_besten_freunden": {
        "slug": "fragen-fuer-beste-freunde",
        "nav": "Fragen für beste Freunde",
        "title": "Fragen für beste Freunde – 200 Fragen für eure Freundschaft",
        "description": "Fragen für beste Freunde und die beste Freundin: über euren Anfang, gemeinsame Erinnerungen und was bleibt. 200 Fragen im Paket „Zwischen besten Freunden“.",
        "h1": "Fragen für beste Freunde und die beste Freundin",
        "intro": "Was war dein erster Eindruck von mir – ehrlich? Das Fragenpaket „Zwischen besten Freunden“ feiert eure geteilte Geschichte und bringt auf den Tisch, was ihr euch selten sagt: Bewunderung, Enttäuschungen und Wünsche für die nächsten Jahre.",
        "audience": "Für beste Freundinnen und Freunde, alte Clique-Runden, Mädels- oder Jungsabende und Freundschaften, die schon viel erlebt haben.",
        "extra": "Ihr seid mehr als zwei? Die App legt fest, wer fragt und wer antwortet – oder ihr entscheidet es selbst.",
    },
    "zwischen_den_laken": {
        "slug": "intime-fragen-fuer-paare",
        "nav": "Intime Fragen für Paare",
        "title": "Intime Fragen für Paare – offen über Nähe und Lust reden",
        "description": "Intime Fragen für Paare über Anziehung, Berührung, Wünsche und Nähe. 200 einfühlsame Fragen im Paket „Zwischen den Laken“ – respektvoll statt plump.",
        "h1": "Intime Fragen für Paare: offen über Nähe reden",
        "intro": "Welche Art von Berührung beruhigt dich – und welche elektrisiert dich? Das Fragenpaket „Zwischen den Laken“ hilft Paaren, über Lust, Körper und Wünsche zu sprechen. Die Fragen sind einfühlsam formuliert, nicht plump – und jede Antwort bleibt freiwillig.",
        "audience": "Für Menschen, die miteinander schlafen und sich dabei besser verstehen möchten – ob neu zusammen oder seit Jahren ein Paar.",
        "extra": "Für Gespräche über eure Beziehung jenseits des Schlafzimmers passt das Paket „Zwischen zwei“.",
    },
    "zwischen_eltern_kindern": {
        "slug": "fragen-an-eltern",
        "nav": "Fragen an Eltern",
        "title": "Fragen an Eltern – und an die eigenen Kinder",
        "description": "Fragen an Mama und Papa über Kindheit, Werte und Unausgesprochenes – und Fragen der Eltern an ihre Kinder. 200 Fragen, als App, ohne Abo.",
        "h1": "Fragen an Eltern – und an die eigenen Kinder",
        "intro": "Was war die glücklichste Phase deines Lebens, bevor ich kam? Welche Werte wolltest du mir mitgeben – und ist das angekommen? Das Fragenpaket „Zwischen Eltern und Kindern“ öffnet Gespräche zwischen Müttern, Vätern und ihren Kindern, die im Alltag selten Platz haben.",
        "audience": "Für erwachsene Kinder und ihre Eltern, für Besuche, gemeinsame Urlaube oder besondere Geburtstage. Die App weiß bei jeder Frage, ob das Kind oder Vater bzw. Mutter fragt.",
        "extra": "Ihr wollt auch die Großeltern einbeziehen? Dafür gibt es das Paket „Zwischen Generationen“.",
    },
    "zwischen_fremden": {
        "slug": "fragen-zum-kennenlernen",
        "nav": "Fragen zum Kennenlernen",
        "title": "Fragen zum Kennenlernen, die nicht oberflächlich bleiben",
        "description": "Fragen zum Kennenlernen für Dates, neue Kolleg:innen oder Gruppen: 200 Fragen, die über Smalltalk hinausgehen. Fragenpaket „Zwischen Fremden“ in der App.",
        "h1": "Fragen zum Kennenlernen, die nicht oberflächlich bleiben",
        "intro": "Welche Person hat dein Leben am stärksten geprägt? Das Fragenpaket „Zwischen Fremden“ führt Menschen, die sich gerade erst begegnen, Schritt für Schritt vom ersten Hallo zu einem echten Gespräch – ohne peinliche Pausen und ohne Smalltalk.",
        "audience": "Für erste Dates, neue Mitbewohner:innen, Teamabende, Workshops oder Reisebekanntschaften – überall dort, wo sich Menschen wirklich kennenlernen wollen.",
        "extra": "Die Unterkategorien steigern sich: vom leichten Einstieg bis zu Fragen, die noch lange nachhallen.",
    },
    "zwischen_dir_und_dir": {
        "slug": "fragen-an-sich-selbst",
        "nav": "Fragen an sich selbst",
        "title": "Fragen an sich selbst – 200 Fragen zur Selbstreflexion",
        "description": "Fragen an sich selbst für Selbstreflexion, Journaling und ehrliche Momente mit dir. 200 Fragen im Paket „Zwischen dir und dir“ – als App, ohne Abo.",
        "h1": "Fragen an sich selbst: Selbstreflexion mit 200 Fragen",
        "intro": "Wie geht es dir heute, ehrlich – nicht die Höflichkeitsantwort? Das Fragenpaket „Zwischen dir und dir“ ist für ein Gespräch mit dir selbst gedacht: zum Nachdenken, für dein Tagebuch oder als Impuls für Journaling.",
        "audience": "Für alle, die sich regelmäßig Zeit für sich nehmen wollen – morgens mit Kaffee, abends vor dem Schlafen oder an Wendepunkten im Leben.",
        "extra": "Tipp: Zieh jeden Tag eine Frage und schreib deine Antwort auf. Nach ein paar Wochen erkennst du Muster.",
    },
}

CSS = """
    :root { --yellow:#ffd500; --yellow-light:#fff5bd; --ink:#171717; --muted:#686868; --paper:#fffdf7; --line:#e9e2ca; }
    * { box-sizing: border-box; }
    body { margin:0; font-family:'DM Sans',sans-serif; color:var(--ink); background:var(--paper); }
    a { color:inherit; }
    .nav { height:76px; display:flex; align-items:center; justify-content:space-between; max-width:1180px; margin:0 auto; padding:0 24px; }
    .brand img { width:180px; display:block; }
    .button { display:inline-flex; align-items:center; justify-content:center; min-height:52px; padding:0 22px; border-radius:8px; border:1px solid var(--ink); background:var(--yellow); color:var(--ink); font-weight:800; text-decoration:none; }
    .secondary { background:white; }
    h1, h2, h3 { font-family:'Manrope',sans-serif; letter-spacing:0; }
    .page { max-width:860px; margin:0 auto; padding:40px 24px 80px; }
    .crumbs { font-size:14px; color:var(--muted); }
    .crumbs a { text-decoration:none; }
    .eyebrow { display:inline-flex; align-items:center; gap:8px; font-weight:800; text-transform:uppercase; letter-spacing:0.08em; font-size:13px; margin-top:28px; }
    .eyebrow::before { content:''; width:32px; height:3px; background:var(--pack-color); }
    h1 { font-size:clamp(36px,6vw,58px); line-height:1.03; margin:14px 0 18px; }
    h2 { font-size:28px; margin:48px 0 14px; }
    p, li { font-size:18px; line-height:1.6; }
    .lead { font-size:20px; color:var(--muted); }
    .actions { display:flex; flex-wrap:wrap; gap:12px; margin:28px 0; }
    .categories { list-style:none; padding:0; margin:0; display:grid; gap:12px; }
    .categories li { background:white; border:1px solid var(--line); border-left:5px solid var(--pack-color); border-radius:8px; padding:16px 20px; }
    .categories strong { display:block; font-size:18px; }
    .categories q { color:var(--muted); font-style:italic; }
    .price { background:var(--yellow-light); border:1px solid var(--line); border-radius:8px; padding:24px; margin-top:40px; }
    .price p { margin:0 0 16px; }
    .more { display:flex; flex-wrap:wrap; gap:10px; padding:0; list-style:none; }
    .more a { display:inline-block; border:1px solid var(--line); background:white; border-radius:999px; padding:8px 14px; font-size:15px; text-decoration:none; }
    footer { border-top:1px solid var(--line); }
    .footer-inner { max-width:1180px; margin:0 auto; padding:30px 24px; display:flex; justify-content:space-between; gap:20px; flex-wrap:wrap; }
    .footer-links { display:flex; flex-wrap:wrap; gap:18px; }
    .footer-links a { text-decoration:none; color:var(--muted); }
    @media (max-width: 820px) {
      .nav { padding:0 16px; gap:12px; }
      .brand img { width:130px; }
      .nav .button { min-height:44px; padding:0 14px; font-size:14px; white-space:nowrap; }
    }
"""


def e(text: str) -> str:
    return html.escape(text, quote=True)


def question_text(item) -> str:
    return item["text"] if isinstance(item, dict) else str(item)


def render(pack: dict, page: dict, all_packs: dict) -> str:
    url = f"{BASE}fragen/{page['slug']}.html"
    count = sum(len(c["questions"]) for c in pack["categories"])
    categories = "\n".join(
        f'        <li><strong>{e(c["name"])}</strong><q>{e(question_text(c["questions"][0]))}</q></li>'
        for c in pack["categories"]
    )
    others = "\n".join(
        f'        <li><a href="{p["slug"]}.html">{e(p["nav"])}</a></li>'
        for pid, p in PAGES.items()
        if pid != pack["id"] and pid in all_packs
    )
    breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Was ich dich fragen wollte", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": page["nav"], "item": url},
        ],
    }
    return f"""<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(page['title'])}</title>
  <meta name="description" content="{e(page['description'])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#ffd500">
  <meta name="apple-itunes-app" content="app-id={APP_ID}">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/png" href="../assets/logo-quadarat.png">
  <link rel="apple-touch-icon" href="../assets/logo-quadarat.png">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="de_DE">
  <meta property="og:site_name" content="Was ich dich fragen wollte">
  <meta property="og:title" content="{e(page['title'])}">
  <meta property="og:description" content="{e(page['description'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Logo der App Was ich dich fragen wollte">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{BASE}assets/og-image.png">
  <script type="application/ld+json">
  {json.dumps(breadcrumb, ensure_ascii=False)}
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700&family=Manrope:wght@700;800&display=swap" rel="stylesheet">
  <style>{CSS}  </style>
</head>
<body style="--pack-color:{e(pack['color'])}">
  <header class="nav">
    <a class="brand" href="../" aria-label="Startseite"><img src="../assets/logo.png" alt="Was ich dich fragen wollte"></a>
    <a class="button" href="{APP_STORE}">Jetzt App downloaden</a>
  </header>

  <main class="page">
    <nav class="crumbs" aria-label="Brotkrumen"><a href="../">Startseite</a> › <a href="../#pakete">Fragenpakete</a> › {e(pack['name'])}</nav>
    <div class="eyebrow">Fragenpaket „{e(pack['name'])}“</div>
    <h1>{e(page['h1'])}</h1>
    <p class="lead">{e(page['intro'])}</p>
    <div class="actions">
      <a class="button" href="{APP_STORE}">Jetzt App downloaden</a>
      <a class="button secondary" href="../#pakete">Alle Fragenpakete</a>
    </div>

    <h2>Für wen ist das Paket?</h2>
    <p>{e(page['audience'])}</p>

    <h2>{len(pack['categories'])} Unterkategorien, {count} Fragen</h2>
    <p>In jeder Runde wählt die antwortende Person eine Unterkategorie, die App zieht daraus eine Frage – ohne Wiederholung. Je eine Beispielfrage:</p>
    <ul class="categories">
{categories}
    </ul>
    <p>{e(page['extra'])}</p>

    <h2>So spielt ihr</h2>
    <p>App öffnen, Fragenpaket wählen, Namen eintragen – los geht's. Antworten sind freiwillig, Nachfragen erwünscht. Euer Gespräch wird auf dem Gerät gespeichert, damit ihr beim nächsten Treffen genau dort weitermacht. Ganz ohne Kundenkonto.</p>

    <div class="price">
      <p><strong>{e(pack['name'])}: 2,99 € einmalig.</strong> Einmal kaufen, für immer behalten – kein Abo. Das Probe-Paket ist kostenlos.</p>
      <a class="button" href="{APP_STORE}">Jetzt App downloaden</a>
    </div>

    <h2>Weitere Fragenpakete</h2>
    <ul class="more">
{others}
    </ul>
  </main>

  <footer>
    <div class="footer-inner">
      <div class="footer-links"><a href="../">Startseite</a><a href="../impressum.html">Impressum</a><a href="mailto:hello@fwd45.com">Kontakt</a><a href="https://lamess1.github.io/fwd45-privacy/">Datenschutz</a></div>
      <div>© 2026 Fwd45 GmbH</div>
    </div>
  </footer>
</body>
</html>
"""


def main() -> None:
    packs = {p["id"]: p for p in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))}
    out_dir = Path("fragen")
    out_dir.mkdir(exist_ok=True)
    for pack_id, page in PAGES.items():
        if pack_id not in packs:
            raise SystemExit(f"Paket fehlt in der JSON: {pack_id}")
        target = out_dir / f"{page['slug']}.html"
        target.write_text(render(packs[pack_id], page, packs), encoding="utf-8", newline="\n")
        print(f"geschrieben: {target}")


if __name__ == "__main__":
    main()
