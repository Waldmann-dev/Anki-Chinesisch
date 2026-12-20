# Vollständiger Karten-Audit – 20.12.2026

**Neue verbindliche Deck-Regel (Disi): Keine Schreibaufgaben im Grammar-Deck.** Kein „write the character“, kein „trace“, kein Zeichnen, keine Strichreihenfolgen, keine Strichbeschreibungen als abzufragendes Wissen. Grammatik = konkrete Anwendung, Bedeutung, Position/Muster, kurze gesprochene Produktion. Zeichen tatsächlich schreiben nur im eigenen Writing-Stapel. Pinyin-Schreib-/Tippkonventionen sind ebenfalls keine Grammatik-Aufgaben; nur gesondert nach Rücksprache behalten. Bereits bestehende Schreibkarten in Writing sind davon nicht betroffen.

## Umfang und Methode

- Geprüft wurde das **tatsächliche `Anki-Chinesisch.apkg`** (Git-Blob `90ab3c38a64ff4f046cbe6880d1bcbe33d7457cd`), nicht bloß die TSV-Quelle, die 1254 Zeilen statt 1235 Paketnotizen enthält.
- 1235 eindeutige Notizen, 1235 Karten; Karte für Karte nach Deck, Notiztyp, Fragen/Antworten, Beispielen, Audio-Referenzen und Lernziel inventarisiert. Verknüpfte Mediennamen: 0 fehlende referenzierte Audio-/Bilddateien. Audit-Workflow 50649019983, Job 156286082784. Strukturprüfung und gezielte sprachliche Einzelfallprüfung; kein Abhören sämtlicher Aufnahmen, kein Gerätetest, keine Gewähr für jede sprachliche Feinheit oder Unterrichtsvoraussetzung.
- Die iPhone-Screenshots zeigen abweichende Frageformulierungen gegenüber der Repo-Datei (z. B. „Write the character for 'she' (tā).“ statt „How do you write 'she'?“). Die Zuordnung nach Lernziel ist eindeutig plausibel; die ID auf dem Gerät wurde nicht überprüft. Der tatsächliche lokale Kartenbestand und Lernstand sind nicht verfügbar.
- Jede Paketkarte hat einen Eintrag in [der vollständigen Prüfliste](2026-12-20-full-deck-audit.tsv), inklusive vorhandener Notiz-ID, Karten-ID, GUID, Stapel, Lernziel, Priorität und Änderungsvorschlag. Einstufung ist eine Arbeitsentscheidung, keine Aussage über den individuellen Lernerfolg. `keep-design` bedeutet strukturell brauchbar, nicht vollständig sprachlich/audiotechnisch zertifiziert.
- Es wurde **keine Karte hinzugefügt, gelöscht, verschoben, zurückgesetzt oder umgeschrieben**. Kein neuer Import; die Datei bleibt unverändert. Pausieren/Löschen und etwaiges Verschieben erfolgen nur auf ausdrückliche Entscheidung durch Disi.

## Ergebnis

| Bereich | Karten | Strukturell brauchbar | Nachschärfen | Reparatur | Pausieren prüfen |
|---|---:|---:|---:|---:|---:|
| Grammar | 507 | 197 | 147 | 13 | 150 |
| Vocabulary | 382 | 348 | 18 | 16 | 0 |
| Reading | 173 | 158 | 8 | 7 | 0 |
| Writing | 173 | 173 | 0 | 0 | 0 |
| Gesamt | 1235 | 876 | 173 | 36 | 150 |

## Priorität 1 – keine Schreibkarten in Grammar

**78 Karten** mit eigentlichem Zeichen-/Strichschreibziel: 64 im gesamten Basic-Strokes-Stapel, 12 in Phonetic Foundations/Spelling/Characters und 2 in Personal Pronouns. Zusätzlich **37** Pinyin-Orthographie-/Tippkarten als separate Prüfkategorie, nicht als Grammatik. Die 5 Tonzeichenkarten werden als gesprochene Tonerkennung/Produktion vorgeschlagen (keine Schreibfrage). `G-WRITE` ist die engere Auswahlliste; `G-SPELL` betrifft Pinyin-Notation.

- Screenshot Strichkarte: Notiz `1700000001290`, Rückseite „Left-falling stroke that ends with a dot“, Beispiel 女 nǚ; ihre Umkehrkarte `1796713494424` ebenfalls nicht als relevantes Grammatik-Lernziel.
- Screenshot „Write the character for 'she' (tā)“: Notiz `1700000001285`, Karte `1700000002285`. Parallel „it“: Notiz `1700000001286`, Karte `1700000002286`. Nicht als Grammatik umbenennen – das Lernziel ist Schreiben, nicht Sprachstruktur. Wenn Kanji/Hanzi-Erkennung benötigt wird, im Reading-Stapel vorhandene Karten nutzen; nicht duplizieren.
- Einige Schreibkarten haben noch keine echte Zeichenübung, sondern fragen Strichbeschreibungen ab. Das Umwandeln in neue Schreibkarten wäre ohne Disis Freigabe nicht zulässig. Keine automatischen Kartenerzeugungen.

### Auswahl in Anki-Browser (nur suchen; nichts automatisch löschen)

Alle Schreib-/Strichkarten im Grammar-Deck, per vorhandenen Notiz-IDs:

```
nid:1700000001156,1700000001157,1700000001158,1700000001160,1700000001161,1700000001162,1700000001163,1700000001164,1700000001165,1700000001166,1700000001167,1700000001168,1700000001285,1700000001286,1700000001159,1700000001223,1700000001224,1700000001225,1700000001226,1700000001227,1700000001228,1700000001290,1700000001291,1700000001292,1700000001293,1700000001294,1700000001295,1700000001296,1700000001297,1700000001298,1700000001299,1700000001300,1700000001301,1700000001302,1700000001303,1700000001304,1700000001305,1700000001306,1700000001307,1700000001308,1700000001309,1796679988288,1796679990288,1796679992288,1796679994288,1796679996288,1796713480424,1796713482424,1796713484424,1796713486424,1796713488424,1796713490424,1796713492424,1796713494424,1796713496424,1796713498424,1796713500424,1796713502424,1796713504424,1796713506424,1796713508424,1796713510424,1796713512424,1796713514424,1796713516424,1796713518424,1796713520424,1796713522424,1796713524424,1796713526424,1796713528424,1796713530424,1796713532424,1796713534424,1796713536424,1796713538424,1796713540424,1796713542424
```

Pinyin-Schreib-/Tipp-/Notationsfragen (separate Entscheidung):

```
nid:1700000001005,1700000001007,1700000001008,1700000001009,1700000001013,1700000001019,1700000001079,1700000001098,1700000001099,1700000001100,1700000001101,1700000001102,1700000001103,1700000001104,1700000001105,1700000001106,1700000001107,1700000001108,1700000001109,1700000001110,1796713426424,1796713434424,1796713428424,1700000001145,1700000001146,1700000001147,1700000001148,1700000001149,1700000001150,1700000001152,1700000001249,1700000001253,1700000001254,1700000001255,1700000001256,1796713430424,1796713432424
```

Alle 150 Pausierungsvorschläge (einschließlich der obigen 115, weiterer Metafragen und möglicher Dopplungen; **nicht blind als Löschliste**):

```
nid:1700000001005,1700000001007,1700000001008,1700000001009,1700000001010,1700000001011,1700000001013,1700000001019,1796713424424,1700000001020,1700000001026,1700000001031,1700000001035,1700000001045,1700000001057,1700000001067,1700000001072,1700000001073,1700000001074,1700000001075,1700000001076,1700000001077,1700000001078,1700000001079,1700000001080,1700000001081,1700000001098,1700000001099,1700000001100,1700000001101,1700000001102,1700000001103,1700000001104,1700000001105,1700000001106,1700000001107,1700000001108,1700000001109,1700000001110,1796670070296,1796670070298,1796670070300,1796670070302,1796713426424,1796713434424,1700000001132,1700000001133,1796713428424,1700000001140,1700000001145,1700000001146,1700000001147,1700000001148,1700000001149,1700000001150,1700000001152,1700000001156,1700000001157,1700000001158,1700000001160,1700000001161,1700000001162,1700000001163,1700000001164,1700000001165,1700000001166,1700000001167,1700000001168,1700000001249,1700000001253,1700000001254,1700000001255,1700000001256,1796713430424,1796713432424,1796713436424,1700000001285,1700000001286,1796326950494,1796326950496,1700000001159,1700000001223,1700000001224,1700000001225,1700000001226,1700000001227,1700000001228,1700000001290,1700000001291,1700000001292,1700000001293,1700000001294,1700000001295,1700000001296,1700000001297,1700000001298,1700000001299,1700000001300,1700000001301,1700000001302,1700000001303,1700000001304,1700000001305,1700000001306,1700000001307,1700000001308,1700000001309,1796679988288,1796679990288,1796679992288,1796679994288,1796679996288,1796713480424,1796713482424,1796713484424,1796713486424,1796713488424,1796713490424,1796713492424,1796713494424,1796713496424,1796713498424,1796713500424,1796713502424,1796713504424,1796713506424,1796713508424,1796713510424,1796713512424,1796713514424,1796713516424,1796713518424,1796713520424,1796713522424,1796713524424,1796713526424,1796713528424,1796713530424,1796713532424,1796713534424,1796713536424,1796713538424,1796713540424,1796713542424,1796326950490,1796326950492,1795178194256,1795178194261,1796326950488,1796679998288
```

- Weiterer Screenshot – „Draw a stroke with a corner. Do not lift the pen. What changes?“ → „The direction.“: Notiz 1700000001158 (Repo: „How is a derived stroke written?“), eindeutig trivialer Schreib-/Strichwissensabruf. Nicht einmal als textuelle Writing-Karte besonders nützlich.

## Priorität 2 – Anwendung statt Theorie

- Weiterer Screenshot: „Which means 'possibly': 会 (huì) or 可能 (kěnéng)?“ (entspricht im Repo Notiz 1794575172778, Modal Verbs). Keine Auswahlfrage, die die Lösung schon nennt. Besser: „You think he may be busy. Complete: 他___很忙 (tā ___ hěn máng).“ → „可能 (kěnéng)“. Nur ein passendes Beispiel, Aufnahme vorher prüfen. Die sechs Modalverb-Vergleichskarten sind als Nachschärfen bewertet; echte Situation statt isolierter Übersetzungsauswahl. Nicht jeden Modalgebrauch als künstlich eindeutigen Gegensatz behandeln.

- Gruppenfragen wie „How do you pronounce b/p/m?“ (1700000001020) und Fachwortabfragen wie „What does shēngmǔ do?“ (1700000001072) pausieren prüfen. Einzelne Ausspracheziele mit bestehendem Audio bleiben: ein Laut, eine Mundbewegung, ein kurzer englischer Vergleich, kein IPA.
- Fragen nach mehreren Tönen gleichzeitig (z. B. 1700000001229) auf einen Ton bzw. eine echte Zweierunterscheidung beschränken. Hörkarten mit zwei Lauten als gezieltes Kontrastpaar sind zulässig; Drei-/Viererlisten nicht. Bei Audioänderung die Aufnahme neu prüfen, nicht einfach Text und alte Aufnahme kombinieren.
- Minimalpaare: Tonkontur (z. B. 214 · 55) bzw. genau ein Unterscheidungsmerkmal. Keine Beispielwörter in der Antwort, Beispiele mit Pinyin und Audio in korrekter Reihenfolge. Paare mit mehreren Lautunterschieden (z. B. jiào/qiāo oder shāo/juǎn) sind keine echten Minimalpaare.
- Grammatikbeispiel 1796326950500: Statt „What part do you repeat to answer?“ konkret „Someone asks 他忙吗 (tā máng ma). Say no.“ → „不忙 (bù máng).“ Eine konkrete mündliche Antwort.
- 1795178194260: Satzfinales 了 eindeutig benennen, statt allgemein nach 了 zu fragen.
- 1796234193472: 只 nicht als allgemeingültiger Zählausdruck für alle Tiere; konkreter bekannter Tiername oder vorhandene 只/狗-Karte.
- 1794575172780: drei Modalformen in einer Frage; nur eine Funktion pro ID.
- 1795457529390: lange Szenenfrage reduzieren auf kurzen Gegensatz „Class starts / Class ends“.
- Keine Karten automatisch teilen; alte IDs behalten. Fehlt bei der Vereinfachung wirklich ein Lernziel, zuerst Entscheidung einholen.

## Priorität 3 – Vokabeln und Reading

- 191 ZH→EN + 191 EN→ZH = 382 Vokabelkarten. Beide Richtungen jeweils Wort und Beispiel auf der entsprechenden Sprachseite; alle haben Beispiel-, Übersetzungs- und Audiofelder. Die drei mehrfach vorkommenden Schreibweisen 看, 说, 不好意思 sind unterschiedliche Sinne, nicht automatisch doppelte Karten.
- Beispiele mit konkretem Korrekturbedarf: 你好 mit 你好吗 (anderer Grußtyp), 二 mit 十二 (zwölf), 伯伯 mit generischem „uncle“, 英国 mit „England“, 上/下 mit 上课/下课, 觉 mit 觉得. In diesen Fällen Bedeutung und Beispiel aneinander angleichen, keine neue Karte, Audio nicht ungeprüft umhängen.
- 173 Reading-Karten: 12 in Lesson 1, 161 in Basic. Zeichen + chinesischer Beispielsatz auf Vorderseite; Pinyin, Audio und englische Bedeutung/Beispielübersetzung nach Aufdecken. Die Paketvorlage enthält Pinyin im ExampleFront-HTML und blendet es per CSS auf der Vorderseite aus; mobile Darstellung noch prüfen. Kein „Chinese audio“-Label.
- 173 Writing-Karten: gesonderter Stapel, interaktiver Hanzi-Writer mit Umriss-Hilfe; darf bestehen bleiben. Der Umriss macht es zu unterstützt ausgeführtem Schreiben, nicht freier Zeichenerinnerung. Ob alle Skripte und Zeichen tatsächlich auf iOS laufen, wurde nicht getestet.

## Abnahmekriterien für ein späteres Update

1. Keine neue Notiz-/Karten-ID, keine unerlaubten Löschungen, Deckwechsel oder Positionsänderungen. Derselbe GUID-/Notiz-/Kartenbestand.
2. Keine Schreib-/Trace-Aufgabe oder Metafrage in aktiver Grammar; aktive Karte muss eine tatsächliche Sprachleistung abrufen, nicht die bloße Umschreibung eines Strichs.
3. Pro Karte eine bewertete Information, Antwort 2–3 Sekunden, kompletter Abruf höchstens 10 Sekunden. Fachbegriffe nur, wenn selbst Lernziel außerhalb Grammar; Pinyin bei Hanzi in Grammar-Fragen.
4. Eine bekannte, natürliche Beispielsituation; zwei Beispiele nur beim wirklichen Zweierkontrast, Sätze in getrennten Zeilen. Richtige Audio-Reihenfolge/Datei und nur eine Stimme pro Karte. Keine zusätzliche Audio-Beschriftung bei gewöhnlichen chinesischen Audio-Buttons.
5. Paketimport auf Kopie einer realistischen Anki-Sammlung testen: keine neuen Karten, Lernstatus unverändert, nachvollziehbare Update-Anzahl. Bei Versions-/lokalen Importkonflikten zuerst aktuellen Export anfordern. 
