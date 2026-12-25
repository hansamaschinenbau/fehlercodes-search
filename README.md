# Fehlercode-Suche

Nachschlagewerk für Diagnose-Fehlercodes. Code eingeben, Bedeutung und Prüfschritte ablesen.

## Inhalt

| Quelle | System | Einträge |
|---|---|---|
| FPT P1208 V590 | Motor EDC17C49 | 463 |
| FPT P1208 V323/V350 | Motor EDC17C49 | 1468 |
| Bosch Rexroth BODAS (ASopen) | Fahrzeugrechner BODAS RC | 214 Codes mit 1042 Unterparametern |

Jeder Eintrag nennt seine Quelle. Die Angaben stammen unverändert aus den
Herstellerlisten. Wo eine deutsche Übersetzung vorliegt, steht der englische
Originaltext aufklappbar darunter.

## Dateien

```
index.html      Oberfläche und Suchlogik
daten.json      Fehlercodes
de.json         deutsche Texte
.nojekyll       für GitHub Pages
```

Mehr braucht es nicht. Kein Server, keine Datenbank, keine Internetverbindung
zur Laufzeit.

## Hosting

**GitHub Pages:** Dateien ins Repository legen, unter *Settings → Pages* die
Quelle auf den Branch stellen. Die Datei `.nojekyll` muss mit ins Repository,
sonst ignoriert GitHub Dateien, deren Name mit einem Unterstrich beginnt.

**Eigener Webserver:** Die vier Dateien in ein Verzeichnis kopieren. Läuft auf
IIS, Apache und nginx ohne Konfiguration.

**Ohne Webserver:** `index.html` lässt sich nicht direkt per Doppelklick öffnen,
da Browser das Nachladen lokaler Dateien unterbinden. Entweder über einen
Webserver ausliefern oder lokal starten mit:

```
python -m http.server 8000
```

Dann im Browser `http://localhost:8000` aufrufen.

## Suche

Der Code wird in jeder gängigen Schreibweise erkannt:

```
3058-18        SPN und FMI dezimal
F20B12         sechsstellig hexadezimal
07EEB3 - 00    Schreibweise des Diagnosegeräts
0x8011         BODAS-Code
978674         Dezimaldarstellung des Hexwerts
P2174          OBD-Code
```

Auch Stichwörter aus dem Klartext funktionieren, etwa `NOx`, `Fahrpedal`
oder `Partikelfilter`.

Steht ein Code nicht in den Listen, aber die SPN ist bekannt, zeigt die Suche
die Einträge zur selben SPN mit anderem FMI – mit dem Hinweis, dass die
Herstellerangaben nur für den dort genannten FMI gelten.

## Listen ergänzen

`build.py` liest die Herstellerdateien ein und erzeugt `daten.json`. Die Pfade
stehen oben im Skript. Benötigt wird `xlrd` für die Excel-Listen und
`pdftotext` aus den poppler-utils für die BODAS-Dokumentation:

```
pip install xlrd
python build.py
```

Für eigene Inhalte empfiehlt sich ein zusätzliches Feld im Datensatz, das in
der Oberfläche vom Herstellertext abgesetzt dargestellt wird. So bleibt
erkennbar, was vom Hersteller stammt und was intern ergänzt wurde.

## Hinweis zu den Daten

Die Fehlercodelisten stammen aus Dokumentationen der Hersteller. Vor einer
öffentlich erreichbaren Veröffentlichung ist zu klären, ob die Weitergabe
zulässig ist.
