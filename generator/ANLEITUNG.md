# Klarsteg Social – Wochenproduktion

Diese Anleitung liest die Montags-Routine, bevor sie Beiträge baut. Sie gilt für alle Bilder und Texte
auf Facebook (Seite Klarsteg), Instagram (@klarsteg.official) und LinkedIn (Profil Samir Kahrovic).

## Ablauf jeden Montag (Woche = Dienstag bis Montag)

1. `bash generator/woche.sh --pruefen` gibt es nicht: alles läuft mit den Befehlen unten.
2. Fakten frisch nachlesen: www.klarsteg.at, www.klarsteg.at/telefon.html, klarsteg.store
   (WebFetch). Nur was dort steht, darf behauptet werden. Rechtsangaben (z. B. Verzugszinsen)
   per Websuche bei einer offiziellen Quelle bestätigen.
3. Themen der Woche aus dem 30-Tage-Plan (Doc „Klarsteg Social-Media-Strategie & 30-Tage-Plan“)
   bzw. aus dieser Datei unten übernehmen; schwaches Thema der Vorwoche durch stärkeres ersetzen.
4. Wochen-Datei anlegen: `generator/wochen/JJJJ-MM-TT.json` (Datum des Dienstags), Aufbau wie
   `wochen/2026-11-17.json`. Texte in `wochen/JJJJ-MM-TT-texte.json` wie `2026-11-17-texte.json`.
5. Bilder bauen:
   ```
   cd generator && npm install && python3 render.py wochen/JJJJ-MM-TT.json ../posts
   ```
   Jedes Bild mit dem Read-Werkzeug ansehen. Leere Flächen, Überlappungen, abgeschnittene Wörter,
   Text auf unruhigem Hintergrund: Position (`imgpos`) oder Text anpassen, neu bauen.
6. Prüf-Agent: einen eigenen Agenten (Agent-Werkzeug) starten, der die Beiträge nicht geschrieben
   hat; Prüfliste siehe unten. Nur FREIGEGEBENE Beiträge weiter.
7. Commit nur `posts/*.jpg` und `generator/wochen/*`, Push nach main.
   Bild-Adresse: `https://raw.githubusercontent.com/Samko-1000/klarsteg-social/main/posts/<datei>.jpg`
8. Zeilen an das Sheet „Klarsteg Redaktionsplan“ (ID 1W0KgPrc_w2e-h-Qki0PcLYRpbaWhi7_9KoUEOBd44w8,
   Blatt Tabellenblatt1) anhängen: Datum TT.MM.JJJJ | 09:30 | Kanal (Facebook/Instagram/LinkedIn) |
   Text | Bild-URL | geplant | (leer). Make postet um 09:30 alle Zeilen mit dem heutigen Datum.
   Pro Tag und Kanal genau eine Zeile.
9. `plan.json` im Repository-Wurzelordner aktualisieren (für das Cockpit, Aufbau siehe Datei).

## Gestaltung (fest)

- Format 1080 × 1350 (4:5). Hintergrund #F7F6F2, Petrolblau #13303D, Türkis #6FD0C1 / #3FA89A,
  Text #0F2833 / #465A63. Schrift Sora (Überschrift, 700) und IBM Plex Sans (Text).
- Logo oben links (Netzwerk-Logo, unverändert), Themen-Pille oben rechts.
- Überschrift zweizeilig: erste Zeile Petrol, zweite Zeile Türkis (`<em>`).
- Wien: nur das 3D-Wien der eigenen Website (Ordner `wien/`). Keine Stockfotos, keine KI-Menschen,
  keine fremden Logos, nichts Religiöses.
- Vorlagen: `light` (Wien unten, Glaskarte mit Preis), `dark` (Petrol, Wien im Rahmen),
  Vergleich (`extra` mit `.bars`), Checkliste (`extra` mit `.list`).
- Bildtext neutral (weder Du noch Sie), damit er auf Instagram und Facebook passt.

## Texte (fest)

- Facebook: Sie-Form, voller Link zur passenden Unterseite, 4–5 Hashtags.
- Instagram: Du-Form, kurz, „Link in der Bio“, 5–7 Hashtags.
- LinkedIn: Ich-Perspektive Samir (27 Jahre Bau und Büro, Disposition), Sie-Form, 2–3 Hashtags,
  nur Di, Mi, Do, Mo.
- BKS-Beiträge (lateinische Schrift) nur auf Facebook und Instagram.
- Zielgruppe: Wiener Bau- und Handwerksbetriebe. Hausverwaltungen nicht aktiv bewerben.
- Jeder Beitrag: ein Schmerz, ein nächster Schritt. Keine erfundenen Zahlen, Kunden oder Bewertungen.
  Kein „noch X Plätze frei“ ohne aktuelle Zahl von der Website.

## Prüfliste für den Prüf-Agenten

Rechtschreibung (DE/BKS) · jede Zahl gegen die Website · keine erfundenen Aussagen · Links
erreichbar · Bild: lesbar, nichts abgeschnitten, CI · Bildtext passt zur Caption · Instagram max.
2.200 Zeichen und 30 Hashtags · LinkedIn max. 3.000 Zeichen · Werberecht (nichts Irreführendes) ·
Datenschutz · Urheberrecht.
