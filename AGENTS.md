# AGENTS.md

Leitfaden für alle, die Inhalte zu diesem Buch beitragen — Menschen und Agenten.
Er beschreibt, wie dieses Skript gebaut ist, wie Zahlen, Tabellen und Abbildungen
entstehen und was vor einer Änderung gelesen sein muss.

**Verbindlich ist das Kapitel
[Gestaltungsrichtlinien](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Gestaltungsrichtlinien)**
— das erste Kapitel des Buchs, veröffentlicht unter
<https://lg-eng.github.io/HWE-Skript/>. Es legt Normen, Symbole, Bezeichner,
Einheiten, Diagramme und die No-Gos fest. Diese Datei ersetzt es nicht: Sie sagt,
wie man diese Regeln im Quarto-Projekt einhält. Bei Widerspruch gilt das Kapitel,
nicht dieser Leitfaden.

## Zuerst lesen

| Datei | Warum |
|---|---|
| [`Projekte/00_Gestaltungsrichtlinien.qmd`](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Gestaltungsrichtlinien) | Das Regelwerk: Normen, Schaltplan, Simulation, Diagramme, Leiterplatte, No-Gos. Jede Regel dort ist Vorgabe, nicht Erläuterung. |
| `CONTRIBUTING.md` | Umgebung, Build, Pull Requests. |
| `Projekte/04.02_H-Bruecke.qmd` | Referenzkapitel: Rechnungen, Tabellen, Kurven, Abbildungen in der aktuell gültigen Form. Wer neu schreibt, kopiert die Muster von hier. |
| `AGENTS.md` | Arbeitsweise: was man nicht anfasst und wie man prüft. |

## Wo welche Regel steht

| Thema | Abschnitt der Gestaltungsrichtlinien |
|---|---|
| Symbole, Signalfluss, Bezeichner, Schriftfeld, ERC | [Schaltplan](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Schaltplan) |
| Angaben zu einer Simulation (Eingangssignal, Einstellung, Ergebnis), Netznamen | [Simulation](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Simulation) |
| Achsen, Einheiten, Zahlen, Kurven aus CSV, Legende, Nulllinie | [Simulation, Abschnitt Diagramme](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Simulation) |
| Fertigung, Netzklassen, DRC, Bestückungsdruck, 3D-Ansicht | [Leiterplatte](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Leiterplatte) |
| Gegenbeispiele mit Normbezug (`U [V]`, `10V`, elf Stützstellen, Bildschirmfoto) | [No-Gos](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-NoGos) |

Wer eine Abbildung, eine Tabelle oder einen Satz mit Größe und Einheit schreibt,
prüft ihn gegen den genannten Abschnitt, bevor er committet.

## Unverhandelbare Regeln

1. **Nicht rendern.** `quarto render` und `quarto preview` startet der Autor.
   Prüfen heißt: die Python-Chunks des Kapitels ausführen (siehe
   [Prüfen](#prüfen)).
2. **Fremde Änderungen nicht zurücksetzen.** Der Autor bearbeitet dieselben
   Dateien parallel. Vor jedem Eingriff `git status` und `git diff` ansehen,
   niemals `git checkout --` auf eine `.qmd`, niemals `git stash`. Unfertige
   Handänderungen sind kein Fehler, sondern Arbeit.
3. **Berechnete Zahlen.** Einfache Rechenbeispiele dürfen direkt im Fließtext
   stehen. Komplexere Werte, etwa aus Mess- oder Simulationsdaten, werden im
   Kapitel mit Python berechnet und ausgegeben; der Text zitiert das Ergebnis.
   Datenblatt- und Normwerte dürfen direkt zitiert werden. Rechnung, Simulation
   und Messung klar unterscheiden. Annahmen und Grenzen nennen, soweit sie für
   die Aussage wichtig sind.
4. **Kein Abschnitt mit genau einem Unterabschnitt.** Entweder mindestens zwei
   Unterabschnitte oder keiner. Gilt für `#`, `##` und `###` gleichermaßen.
5. **Deutsch.** Fließtext, Tabellenköpfe, Achsentitel und Abbildungsunterschriften
   auf Deutsch. Englisch bleibt Fachbegriffen und Datenblattzitaten vorbehalten.
   Deutsche Fachbegriffe nur verwenden, wenn sie in anderer deutschsprachiger
   Fachliteratur belegt sind; andernfalls den englischen Fachbegriff beibehalten.
   Erklärungen knapp und verständlich halten. Wiederholungen und unwichtige
   Nebenthemen vermeiden; notwendige Voraussetzungen und hilfreiche Rechnungen
   beibehalten.
6. **Konsistente Fachbegriffe.** Jedes Kapitel verwendet für dieselbe Sache denselben
   Fachbegriff, dieselbe Schreibweise und dieselbe deutsche Übersetzung. Englische
   Netznamen und unveränderte Bezeichnungen aus der Werkzeugoberfläche bleiben
   unverändert und werden als Code gekennzeichnet, zum Beispiel `E`, `nB`,
   `exclude from simulation` oder `Symbolproperties > Simulation`. Die deutsche
   Erklärung steht daneben und übernimmt nicht die Bezeichnungsvariante des
   Werkzeugs.
7. **KiCad-Projekte liegen außerhalb des Repos** (`01_Unterlagen/HWE/4_HEL/…`).
   Im Repo liegen nur die exportierten Abbildungen und CSV-Dateien. `.kicad_sch`
   und `.kicad_pro` sind ohnehin ignoriert und werden nicht bearbeitet.
8. **Kleiner Diff.** Nur die Stelle ändern, um die es geht. Keine Umformulierung
   der Nachbarabsätze, keine Umsortierung, keine neuen Überschriften aus Anlass
   einer Textkorrektur.
9. **Bauteiltypen nur, wenn beauftragt.** Im Fließtext keine Typenbezeichnungen
   und Bestellnummern nennen, etwa `IRF540N`, `74LS04` oder den maxon RE 25;
   stattdessen beschreiben, was das Bauteil tut (`der MOSFET`, `der
   Operationsverstärker`, `der Motor`). Eine Typenangabe steht nur, wenn der
   Autor sie ausdrücklich verlangt.

## Quellen

Technische Angaben anhand belastbarer Quellen prüfen, vorzugsweise anhand von
Datenblättern und Normen. Übernommene Erkenntnisse belegen und eigenständig
formulieren.

Abbildungen nur verwenden, wenn ihre Lizenz die beabsichtigte Veröffentlichung
und Weiterverbreitung erlaubt. Bei fremden Abbildungen Herkunft, Urheber und
Lizenz prüfen und die geforderten Angaben einschließlich etwaiger Änderungen
in der Bildunterschrift nennen. Fremde Abbildungen behalten ihre eigene Lizenz
oder ihren Gemeinfreiheitsstatus. Selbst erstellte Abbildungen stehen unter
Creative Commons Attribution 4.0 International (CC BY 4.0), sofern keine Rechte
Dritter entgegenstehen.

## Aufbau des Repos

| Pfad | Inhalt |
|---|---|
| `_quarto.yml` | Buchtitel, Kapitelreihenfolge, `lang: de`, `tbl-cap-location: bottom`. Ein Kapitel, das hier nicht steht, ist nicht Teil des Buchs. |
| `index.qmd` | Startseite. |
| `Common/QuartoBookHelpers.qmd` | Gemeinsamer Chunk: Plot- und sympy-Helfer, Imports. |
| `GET/`, `Logik/`, `OPV/`, `Transistoren/`, `Projekte/` | Kapitel nach Fachgebiet und Jahrgang. |
| `Projekte/Grafiken/<Thema>/` | Abbildungen und Simulationsdaten des jeweiligen Projekts. |
| `references.bib`, `diabetologia.csl` | Literaturverzeichnis und Zitierstil. |
| `styles.css` | Buchweites CSS. |
| `_book/`, `_site/`, `*_files/`, `site_libs/` | Erzeugte Ausgabe, nicht versioniert. |

## Gerüst eines Kapitels

```markdown
# Titel des Kapitels {#sec-Kurzname}
{{< include /Common/QuartoBookHelpers.qmd >}}

Einleitung: Warum das Thema, was am Ende herauskommt.

## Erster Abschnitt

Text, Rechnung, Abbildung.

### Unterabschnitt A
### Unterabschnitt B

## Zweiter Abschnitt
```

- Die Include-Zeile steht direkt unter der Kapitelüberschrift, immer mit
  führendem `/` (relativ zur Projektwurzel). Sie zieht `sympy`, `numpy`, `pandas`,
  `plotly`, `scipy` und `quantiphy` mit. Ein Kapitel importiert davon nichts
  erneut; zusätzliche Importe holen nur, was der Helper nicht mitbringt, etwa
  `from sympy.logic.boolalg import truth_table`.
- Jeder Chunk, der rechnet oder zeichnet, trägt `#| code-fold: true` und
  `#| echo: true`: Im HTML-Buch ist der Code zunächst eingeklappt und kann
  aufgeklappt werden; das Ergebnis ist sichtbar.
- Die Kapitelüberschrift trägt eine ID `{#sec-…}`; darauf verweisen andere
  Kapitel.
- Jedes Kapitel steht in `_quarto.yml`.
- Dateien haben CRLF-Zeilenenden. Bearbeitungswerkzeuge, die Zeilenenden
  erhalten, verwenden; Shell-Heredocs verstümmeln reguläre Ausdrücke und
  Backslashes.

## Rechnen: `MySymbol`, `calculate_num_value`, `print_*`

Bei Python-Berechnungen wird jede physikalische Größe einmal als `MySymbol`
angelegt, mit Beschreibung, Wert und Einheit. Der Wert kommt aus Datenblatt,
Annahme oder Messung; die Quelle steht im Text und in einer Tabelle. Einfache
Rechenbeispiele dürfen stattdessen direkt im Fließtext stehen.

```{python}
#| code-fold: true
#| echo: true

#Datenblattwerte des IRF540N und Einstellungen der Simulation
QG = MySymbol('Q_G', description='Gate-Ladung des IRF540N', value=71e-9, unit=u.C)
tr = MySymbol('t_r', description='Flankenzeit des Gates', value=100e-9, unit=u.s)
ImaxTL = MySymbol('I_maxTL', description='Ausgangsstrom des TL084', value=20e-3, unit=u.A)

IG = MySymbol('I_G', description='Strom für die gewünschte Flanke', unit=u.A)
trTL = MySymbol('t_rTL', description='Flanke mit dem TL084', unit=u.s)

QBookHelpers.calculate_num_value(Eq(IG, QG/tr))
QBookHelpers.calculate_num_value(Eq(trTL, QG/ImaxTL))

QBookHelpers.print_equation(Eq(IG, QG/tr), label='eq-IG')
QBookHelpers.print_equation(Eq(trTL, QG/ImaxTL), label='eq-trTL')

QBookHelpers.print_values([IG, trTL])
```

- `calculate_num_value` schreibt den Zahlenwert auf die linke Seite; ohne diesen
  Aufruf bleibt `print_values` leer.
- `print_equation(…, label='eq-…')` setzt eine Gleichung mit Label, auf das
  `@eq-…` verweist.
- `print_values([…])` gibt Wert und Einheit aus. Die Ausgabe ist die Wahrheit:
  Vorsatz automatisch so, dass der Zahlenwert zwischen 1 und 999 liegt, Einheit
  aus `unit`, Dezimalkomma.
- **Der Fließtext übernimmt genau die ausgegebene Schreibweise.** Steht in der
  Ausgabe `680 ps`, schreibt der Text `680 ps` und nicht `0,68 ns`. Wer umrechnet,
  führt zwei Zahlenstände ein, die auseinanderlaufen.
- Rohdaten (Messreihen, CSV) werden mit `pandas` gelesen und mit `np` ausgewertet;
  die Ergebnisse laufen über dieselben `MySymbol`-Objekte.

## Tabellen

Tabellen, deren Inhalt aus Daten oder Rechnungen folgt, werden im Chunk gebaut und
als Markdown ausgegeben; die Unterschrift steht darunter (`tbl-cap-location:
bottom`).

```{python}
#| code-fold: true
#| echo: true

zeilen = [
    {'Versuch': 'Rechnung 20 V', 'Stromwelligkeit in A': als_zahl(dI.value, 2)},
    {'Versuch': 'Simulation 20 V',
     'Stromwelligkeit in A': f'{als_zahl(min(welligkeit), 2)} … {als_zahl(max(welligkeit), 2)}'},
]
display(Markdown(pd.DataFrame(zeilen).to_markdown(index=False, tablefmt='github') +
                 '\n\n: Stromwelligkeit bei $D = 0{,}5$ und 10 kHz {#tbl-Welligkeit}\n'))
```

- Spaltenköpfe nennen Größe und Einheit: `Stromwelligkeit in A`, nicht `ΔI` und
  nicht `[A]`.
- Handgeschriebene Markdown-Tabellen sind für Datenblätter, Zuordnungen und
  Regeln in Ordnung — also für alles, was nicht gerechnet wird.
- Jede Tabelle bekommt eine ID `{#tbl-…}` und wird im Text mit `@tbl-…`
  referenziert.
- Für Zahlen im Text gibt es die Helfer aus dem Referenzkapitel: `als_zahl`
  (Dezimalkomma, geschütztes Leerzeichen bei Tausendern) und `als_zeit` (so viele
  Stellen, wie der Datensatz braucht). Wer ein neues Kapitel beginnt, legt sie
  dort einmal an.

## Abbildungen

### Schaltpläne und Layouts

Für Symbole, Signalfluss, Leitungsführung, Bezeichner und Schriftfeld gilt der
Abschnitt [Schaltplan](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Schaltplan)
der Gestaltungsrichtlinien (EN 60617, EN 61082-1, EN IEC 81346-2, ISO 7200); für
die Leiterplatte gilt
[Leiterplatte](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Leiterplatte).
Die Abbildung im Kapitel zeigt dieselbe Schaltung wie der Plan, nur beschnitten —
sie ersetzt den Plan nicht und darf ihm nicht widersprechen.

- Export aus KiCad als SVG nach `Grafiken/<Thema>/`, benannt nach dem Inhalt:
  `H-Bridge_ControlLogic_S2.svg`. Die Ausschnitte entstehen außerhalb des Repos
  aus dem KiCad-Projekt; im Repo wird nur die fertige SVG ersetzt.
- Die Abbildung zeigt die Schaltung, keinen Blattrahmen, keine Notiztexte, keine
  gestrichelten Rahmen um Teilschaltungen. Was erklärt werden muss, steht im
  Kapitel.
- Konkrete Bauteiltypen und Artikelnummern, etwa `IRF540N`, im Schaltplan
  ausblenden. Referenzbezeichner und Bauteilwerte, etwa `R1` und `1k`, bleiben
  sichtbar.
- Hintergrund: als SVG ohne Hintergrundrechteck (`--no-background-color`), es steht
  im Buch auf der weißen Seite. Als PNG (3D-Ansicht, Bildschirmfoto) mit deckendem
  weißen Hintergrund, wie es der Callout *Abbildungen* der Gestaltungsrichtlinien
  verlangt.
- Mehrere Teilbilder: Fenced Div mit ID und `layout-ncol`.

```markdown
::: {#fig-LogikAnschluesse layout-ncol=2}
![Eingänge mit den Netznamen `E`, `B`, `D` und `P`](Grafiken/Hbruecke/H-Bridge_ControlLogic_Eingaenge.svg){#fig-LogikEingaenge}

![Inverter U2A und U2B für die Netze `nB` und `nD`](Grafiken/Hbruecke/H-Bridge_ControlLogic_Negation.svg){#fig-LogikNegation}

Eingänge, Inverter und Versorgung der Steuerlogik
:::
```

### Export mit kicad-cli

`kicad-cli` ist der einzige Weg zu Abbildungen aus dem Projekt; Bildschirmfotos
des Editors sind keiner. Das Werkzeug liegt unter Windows nicht im `PATH`:

```bash
CLI="/c/Program Files/KiCad/10.0/bin/kicad-cli.exe"      # Git Bash
"$CLI" version                                            # 10.0.7
```

Die Optionen unten gelten für KiCad 10.0. Nach einem Versionswechsel `--help`
zum jeweiligen Unterkommando lesen, statt sich auf diese Liste zu verlassen. Bei
`pcb render` ist `-h` die Bildhöhe, nicht die Hilfe — dort lange Optionen
schreiben.

| Ziel | Befehl |
|---|---|
| Schaltplan als SVG | `"$CLI" sch export svg --exclude-drawing-sheet --no-background-color -o "$TMP/svg" Projekt.kicad_sch` |
| Netzliste für SPICE | `"$CLI" sch export netlist --format spice -o "$TMP/projekt.cir" Projekt.kicad_sch` |
| Elektrische Regelprüfung | `"$CLI" sch erc --severity-error --exit-code-violations -o "$TMP/erc.rpt" Projekt.kicad_sch` |
| Platine als SVG | `"$CLI" pcb export svg --layers F.Cu,F.SilkS,Edge.Cuts --mode-single --page-size-mode 2 -o "$TMP/platine.svg" Platine.kicad_pcb` |
| 3D-Ansicht als PNG | `"$CLI" pcb render --side top --background opaque --quality high --width 2000 --height 1400 -o "$TMP/platine.png" Platine.kicad_pcb` |
| Designregelprüfung | `"$CLI" pcb drc --severity-error --exit-code-violations -o "$TMP/drc.rpt" Platine.kicad_pcb` |

Regeln dazu:

- **Auf einer Kopie arbeiten.** `pcb drc --refill-zones --save-board` und
  `sch upgrade` schreiben in die Datei; alles andere schreibt nur in `-o`. Projekt
  nach `%TEMP%` kopieren, dort exportieren, und nur das fertige Ergebnis ins Repo
  legen. Die Projektordner liegen außerdem außerhalb des Repos.
- **Ein Aufruf, alle Blätter.** `sch export svg` ohne `--pages` schreibt eine Datei
  je Seite, benannt `<Projekt>.svg`, `<Projekt>-<Blatt>.svg`. Mit `--pages 2,3`
  gezielt einzelne Seiten.
- **Beschnitten wird nach dem Export.** Der Export liefert die ganze Seite in
  Originalgröße (A3 = 420 mm × 297 mm), also überwiegend Weißraum. Die Figuren im
  Repo sind auf den Inhalt beschnitten: `width`/`height` entsprechen dem Inhalt,
  der `viewBox` ist entsprechend versetzt.
- **Notizen entfernen.** Textnotizen auf dem Blatt gehören nicht in die Abbildung,
  sie stehen im Kapitel. Damit sie maschinell verschwinden, bekommen sie im Plan
  eine eigene Farbe, die sonst nirgends vorkommt (im H-Brücken-Projekt Blau
  `#0000C2`); der Beschnitt- und Filterschnitt läuft nach dem Export außerhalb des
  Repos.
- **Prüfen statt hoffen.** Nach jedem Export die SVG als PNG ansehen (headless
  Browser oder Inkscape), bevor sie ins Repo wandert: kein abgeschnittenes
  Bauteil, keine leeren Ränder, Beschriftung lesbar.
- **Keine Simulation über die CLI.** KiCad 10 hat kein `sim`-Unterkommando. Die
  Simulation wird aus der exportierten SPICE-Netzliste gefahren (ngspice); das
  Ergebnis ist die CSV, aus der `trans_plot` die Kurven zeichnet.

### Bildschirmfotos

Ein Bildschirmfoto ist die Ausnahme und braucht einen Grund im Text. Zulässig ist
es nur nach dem Callout *Abbildungen* der
[Gestaltungsrichtlinien](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Gestaltungsrichtlinien)
und nur, wenn die Information ausschließlich in der Oberfläche steckt: Liste der
Designregelverletzungen, Simulatorfenster, Bauteileigenschaften, Fehlerdialog. Das
No-Go *Bildschirmfoto des Simulatorfensters* gilt weiter: Eine Kurve wird aus der
CSV gezeichnet, ein Foto zeigt nur, was sonst nirgends sichtbar ist.

- Weißer Hintergrund, wie es der Callout *Abbildungen* der Gestaltungsrichtlinien
  verlangt: helles Farbschema im Werkzeug, kein dunkles Theme, keine graue oder
  transparente Fläche. Ein dunkler Dialog ist im Druck nicht lesbar, ein
  transparenter wird beim Einbetten grau.
- Nur das Fenster oder der Dialog, exakt beschnitten. Kein Desktop, keine
  Taskleiste, kein Mauszeiger, keine Benachrichtigung.
- Vollständig, nicht angeschnitten: Der Dialog zeigt alle Zeilen, die der Text
  erwähnt; abgeschnittene Spalten sind ein Fehler.
- Ausreichend aufgelöst (2× Skalierung oder mehr), Schrift so groß wie im
  Buchtext, nichts unscharf.
- Keine persönlichen Daten: Pfade mit Benutzernamen, Lizenzschlüssel,
  Projektnamen aus anderen Arbeiten entfernen oder unkenntlich machen.
- Eine Sprache: Oberfläche und Beschriftung passen zur Sprache des Kapitels.
- PNG, nicht JPEG; Dateiname nach dem Inhalt (`drc_verletzungen.png`), Ablage in
  `Grafiken/<Thema>/`, Einbindung mit ID und Unterschrift, die sagt, was zu sehen
  ist und warum das Foto nötig war.
- Keine Markierungen ins Bild malen. Was gezeigt werden soll, benennt der Text und
  die Bildunterschrift; rote Pfeile und Rahmen sind kein Ersatz für eine Erklärung.

### Kurven aus Simulationen

Kurven sind keine Bildschirmfotos: KiCad schreibt die Transientenanalyse als CSV
(Semikolon, Dezimalkomma, Zeit in `time` in Sekunden, Größen unter ihrem
Netznamen), der Kapitelcode zeichnet daraus bei jedem Rendern neu.

```python
QBookHelpers.trans_plot(simulationen['bruecke']['datei'],
                        simulationen['bruecke']['spalten'], labels)
```

- `labels` bildet jede CSV-Spalte auf `(Größensymbol, Einheit, Faktor)` ab,
  `spalten` jede Spalte auf ihre Teilbildnummer. Beide Tabellen stehen genau einmal
  im Kapitel, damit Übersicht, Achsentitel und Kurve nicht auseinanderlaufen.
- `trans_plot(filepath, thing_to_plot, labels, time_axis=('ms', 1e3))` schreibt das
  SVG neben die CSV und setzt Achsentitel der Form `U~S2~ in V`, Teilstriche mit
  Dezimalkomma. Eine Legende erscheint nur, wenn ein Teilbild mehrere Kurven
  trägt.
- Zu jeder Kurve gehört die Angabe, aus welcher Datei und Spalte sie stammt —
  im Referenzkapitel `@tbl-Simulationsdaten`, erzeugt aus denselben Tabellen.
- Faktor in `labels` rechnet SI auf die Achseneinheit um, etwa
  `60/(2π)` für rad/s auf min⁻¹.

### Interaktive Simulatoren

Ein interaktives HTML-Dokument (etwa `H-Bruecken-Simulator.html`) liegt neben den
Kurven in `Grafiken/<Thema>/` und wird als `<iframe>` im Kapitel eingebettet.
Drei Stellen gehören zusammen, sonst fehlt die Datei in der veröffentlichten
Fassung:

1. der Eintrag unter `project.resources` in `_quarto.yml`,
2. eine Ausnahme in `.gitignore`, weil `*.html` sonst ignoriert wird,
3. der `<iframe>` in einem Fenced Div mit ID und Unterschrift.

## Verweise und IDs

| Präfix | Wofür | Beispiel |
|---|---|---|
| `sec-` | Abschnitt | `@sec-Gate-Treiber` |
| `fig-` | Abbildung | `@fig-BridgeSim` |
| `tbl-` | Tabelle | `@tbl-Welligkeit` |
| `eq-` | Gleichung | `@eq-dI` |

- IDs sind sprechend und einmalig im Buch. Verweise dürfen auf später definierte
  Ziele zeigen; Quarto löst sie beim Rendern auf.
- Kein `#` in einer ID: `#| label: #tbl-…` erzeugt keine Referenz, sondern eine
  ID mit Raute.
- Chunk-Optionen immer mit `#|`. Die alten Zeilen `##| echo: false` in manchen
  Kapiteln sind auskommentiert und wirkungslos.

## Typografie

Die Liste ist eine Kurzfassung. Verbindlich sind
[Simulation, Abschnitt Diagramme](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Simulation)
und die [No-Gos](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-NoGos); für
Größen, Einheiten und Zahlenangaben gilt ISO 80000-1:2022 in der Ausführung von
Kapitel 1.1 des MTRS-Skripts, auf das die Gestaltungsrichtlinien verweisen.

- Größen kursiv, Einheiten aufrecht, dazwischen ein geschütztes Leerzeichen
  (U+00A0), damit die Zeile nicht zwischen Zahl und Einheit umbricht:
  `10 V` für den Leser, `$10\ \mathrm{V}$` im Formelsatz.
- Dezimalkomma, Tausender mit geschütztem Leerzeichen; Vorsatz so, dass der
  Zahlenwert zwischen 1 und 999 liegt.
- `µ` und `Ω` als Zeichen; im Formelsatz `\mu` und `\Omega`.
- Logische Negationen immer mit Überstrich darstellen, etwa `$\overline{B}$`,
  nicht mit `¬`.
- Gedankenstrich (—) mit Leerzeichen davor und danach für Einschübe.
- Keine Emoji, keine Autor- oder Lizenzköpfe in Dateien, keine
  Änderungsvermerke im Text.

## Prüfen

Vor „fertig“ gilt: die Chunks laufen durch und liefern die Werte, die im Text
stehen. Der Weg dorthin ohne `quarto render`:

1. Den Körper von `Common/QuartoBookHelpers.qmd` als ersten Chunk ausführen.
2. Danach jeden `{python}`-Block des Kapitels in Dokumentreihenfolge, im
   Arbeitsverzeichnis des Kapitels (die Pfade in den Chunks sind relativ, etwa
   `Grafiken/Hbruecke/…`).
3. Ausgaben gegen den Fließtext halten: Zahl, Vorsatz, Einheit, Vorzeichen.

Ein Wegwerf-Skript dafür im Temp-Verzeichnis genügt; es gehört nicht ins Repo.
Zusätzlich prüfen:

- [ ] Komplexere berechnete Zahlen im Text haben eine Python-Ausgabe im Kapitel;
      einfache Rechenbeispiele dürfen direkt im Text stehen.
- [ ] Jede Abbildung und jede Tabelle hat eine ID und mindestens einen Verweis.
- [ ] Kein Abschnitt mit genau einem Unterabschnitt.
- [ ] Das Kapitel steht in `_quarto.yml`.
- [ ] `git status` zeigt nur Dateien, die zu dieser Änderung gehören.
- [ ] Abbildung, Tabelle und Zahlenangaben gegen den zuständigen Abschnitt der
  [Gestaltungsrichtlinien](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Gestaltungsrichtlinien)
  geprüft; bei Schaltplan- oder Layoutänderungen ERC bzw. DRC nach
  [Schaltplan](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Schaltplan)
  und
  [Leiterplatte](Projekte/00_Gestaltungsrichtlinien.qmd#sec-Richtlinien-Leiterplatte)
  ohne Fehler.

## Commits

- Ein Thema pro Commit. Betreff in der Befehlsform, deutsch, ohne Punkt:
  `Erklärt den Nadelimpuls bei 4 ms in Abbildung 9.9`.
- Im Rumpf das Warum, die Quelle der Zahlen und was bewusst nicht geändert wurde.
- Kurven-SVGs aus einem Renderlauf nicht beimischen: erst zurücksetzen, dann den
  Text committen, die Abbildungen separat.
- Nicht committen und nicht pushen, was nicht beauftragt wurde.

## Notizen des Autors

Dateien wie `Projekte/04.02_H-Bruecke.review.md` sind Arbeitslisten des Autors.
Fundstellen darin sind Vorschläge: Ein Punkt wird erst umgesetzt, wenn er
freigegeben ist, und der Status im Dokument wird nach der Umsetzung nachgeführt.
