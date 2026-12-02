# Automatisch erzeugt aus lehrkraft/muster/4_043_trainingsverlauf.py - nicht von Hand ändern.
# vorlage-hash: ba9a97c0c63b4ced
# text-hash: b794430424a6bca5
# thema: kontrollfluss
# inhalt: accumulate: laufende Werte

def wert_von(aufruf):
    """Führt den Aufruf (eine Funktion ohne Argumente) aus; ein Fehler wird als Text zurückgegeben."""
    try:
        return aufruf()
    except Exception as fehler:
        return f"{type(fehler).__name__}: {fehler}"


def vergleich_abbruch(genauigkeiten, geduld):
    """Vergleichslösung: sucht für jede Epoche das Maximum von vorn (langsam, aber offensichtlich richtig)."""
    for epoche in range(geduld + 1, len(genauigkeiten) + 1):
        if max(genauigkeiten[:epoche]) == max(genauigkeiten[: epoche - geduld]):
            return epoche
    return None


def als_liste(ergebnis):
    """Holt die Werte aus einem Iterator (etwa accumulate ohne list); Listen, Fehlertexte und anderes bleiben, wie sie sind.

    So prüfen die Werttests den Inhalt auch dann, wenn noch list(...) fehlt; das meldet ein eigener Test.
    """
    if isinstance(ergebnis, (list, str)) or not hasattr(ergebnis, "__next__"):
        return ergebnis
    return list(ergebnis)


def listentest(funktion, argument):
    """Meldung, wenn funktion(argument) keine Liste zurückgibt, sonst None."""
    ergebnis = wert_von(lambda: funktion(argument))
    if isinstance(ergebnis, list):
        return None
    meldung = f"{funktion.__name__}({argument}) gibt {type(ergebnis).__name__} zurück, erwartet war eine Liste."
    if hasattr(ergebnis, "__next__"):
        meldung += "\nTipp: accumulate liefert einen Iterator; machen Sie mit list(accumulate(...)) eine Liste daraus."
    return meldung


NICHT_GEPRUEFT = (
    "Nicht geprüft: abbruch_nach liest die Genauigkeiten zu oft (siehe Laufzeittest) und würde bei 100 000 Epochen "
    "das Zeitlimit überschreiten."
)
BEISPIEL = [61.0, 70.5, 68.2, 74.1, 73.9, 74.1, 72.0]

# trainingszeit gibt eine Liste zurück
meldung = listentest(trainingszeit, [1, 2])
assert meldung is None, meldung

# trainingszeit im Beispiel
ergebnis = als_liste(wert_von(lambda: trainingszeit([30, 28, 31])))
assert ergebnis == [30, 58, 89], (
    f"trainingszeit([30, 28, 31]) ergibt {ergebnis!r}, erwartet war [30, 58, 89].\n"
    "Tipp: list(accumulate(sekunden)) liefert alle Zwischensummen."
)

# trainingszeit mit anderen Werten (nicht fest hinschreiben!)
ergebnis = als_liste(wert_von(lambda: trainingszeit([5, 5, 5, 5])))
assert ergebnis == [5, 10, 15, 20], f"trainingszeit([5, 5, 5, 5]) ergibt {ergebnis!r}, erwartet war [5, 10, 15, 20]."

# trainingszeit mit einer einzigen Epoche
ergebnis = als_liste(wert_von(lambda: trainingszeit([10000])))
assert ergebnis == [10000], f"trainingszeit([10000]) ergibt {ergebnis!r}, erwartet war [10000]."

# trainingszeit ohne Epochen
ergebnis = als_liste(wert_von(lambda: trainingszeit([])))
assert ergebnis == [], f"trainingszeit([]) ergibt {ergebnis!r}, erwartet war []."

# bestwerte gibt eine Liste zurück
meldung = listentest(bestwerte, [3.0, 1.0])
assert meldung is None, meldung

# bestwerte im Beispiel
ergebnis = als_liste(wert_von(lambda: bestwerte(BEISPIEL)))
erwartet = [61.0, 70.5, 70.5, 74.1, 74.1, 74.1, 74.1]
assert ergebnis == erwartet, (
    f"bestwerte({BEISPIEL}) ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
    "Tipp: accumulate(genauigkeiten, max) liefert das laufende Maximum."
)

# bestwerte: fallende Genauigkeiten
ergebnis = als_liste(wert_von(lambda: bestwerte([90.0, 80.0, 70.0])))
assert ergebnis == [90.0, 90.0, 90.0], f"bestwerte([90.0, 80.0, 70.0]) ergibt {ergebnis!r}, erwartet war [90.0, 90.0, 90.0]."

# bestwerte: steigende Genauigkeiten
ergebnis = als_liste(wert_von(lambda: bestwerte([10.0, 20.0, 30.0])))
assert ergebnis == [10.0, 20.0, 30.0], f"bestwerte([10.0, 20.0, 30.0]) ergibt {ergebnis!r}, erwartet war [10.0, 20.0, 30.0]."

# bestwerte mit 0 und 100 Prozent
ergebnis = als_liste(wert_von(lambda: bestwerte([0.0, 100.0, 0.0])))
assert ergebnis == [0.0, 100.0, 100.0], f"bestwerte([0.0, 100.0, 0.0]) ergibt {ergebnis!r}, erwartet war [0.0, 100.0, 100.0]."

# bestwerte ohne Epochen
ergebnis = als_liste(wert_von(lambda: bestwerte([])))
assert ergebnis == [], f"bestwerte([]) ergibt {ergebnis!r}, erwartet war []."

# bestwerte lässt die übergebene Liste unverändert
werte = [3.0, 1.0, 2.0]
als_liste(wert_von(lambda: bestwerte(werte)))
assert werte == [3.0, 1.0, 2.0], f"Nach bestwerte([3.0, 1.0, 2.0]) ist die Liste {werte}, erwartet war sie unverändert."

# accumulate wird benutzt
assert verwendet("accumulate"), "Benutzen Sie itertools.accumulate."

# abbruch_nach im Beispiel mit geduld 2
ergebnis = wert_von(lambda: abbruch_nach(BEISPIEL, 2))
assert ergebnis == 6, (
    f"abbruch_nach(genauigkeiten, 2) ergibt {ergebnis!r}, erwartet war 6 "
    "(Bestwert nach Epoche 6 und nach Epoche 4 ist 74.1).\n"
    + (
        "Tipp: bestwerte gibt noch keine Liste zurück (siehe oben); abbruch_nach braucht die Bestwerte als Liste."
        if "accumulate" in str(ergebnis)
        else "Tipp: Vergleichen Sie in der Liste der Bestwerte die Stellen e - 1 und e - 1 - geduld."
    )
)

# abbruch_nach im Beispiel mit geduld 4: kein Abbruch
ergebnis = wert_von(lambda: abbruch_nach(BEISPIEL, 4))
assert ergebnis is None, (
    f"abbruch_nach(genauigkeiten, 4) ergibt {ergebnis!r}, erwartet war None "
    "(Bestwert nach Epoche 7 ist 74.1, nach Epoche 3 noch 70.5)."
)

# abbruch_nach mit geduld 1: die erste Epoche ohne Verbesserung
ergebnis = wert_von(lambda: abbruch_nach(BEISPIEL, 1))
assert ergebnis == 3, f"abbruch_nach(genauigkeiten, 1) ergibt {ergebnis!r}, erwartet war 3 (Epoche 3 ist schlechter als Epoche 2)."

# Eine gleich gute Genauigkeit ist keine Verbesserung
ergebnis = wert_von(lambda: abbruch_nach([50.0, 60.0, 60.0, 60.0], 2))
assert ergebnis == 4, (
    f"abbruch_nach([50.0, 60.0, 60.0, 60.0], 2) ergibt {ergebnis!r}, erwartet war 4 "
    "(nach Epoche 4 und Epoche 2 ist der Bestwert 60.0)."
)

# Genau geduld Epochen: noch kein Abbruch
ergebnis = wert_von(lambda: abbruch_nach([80.0, 70.0], 2))
assert ergebnis is None, (
    f"abbruch_nach([80.0, 70.0], 2) ergibt {ergebnis!r}, erwartet war None.\n"
    "Tipp: Für Epoche e braucht man den Bestwert nach Epoche e - geduld, also mindestens geduld + 1 Epochen."
)

# Abbruch frühestens nach Epoche geduld + 1
ergebnis = wert_von(lambda: abbruch_nach([80.0, 70.0, 60.0], 2))
assert ergebnis == 3, f"abbruch_nach([80.0, 70.0, 60.0], 2) ergibt {ergebnis!r}, erwartet war 3."

# Steigt die Genauigkeit immer, läuft das Training bis zum Ende
ergebnis = wert_von(lambda: abbruch_nach([1.0, 2.0, 3.0, 4.0], 1))
assert ergebnis is None, f"abbruch_nach([1.0, 2.0, 3.0, 4.0], 1) ergibt {ergebnis!r}, erwartet war None."

# Fällt die Genauigkeit, bricht es mit geduld 1 nach Epoche 2 ab
ergebnis = wert_von(lambda: abbruch_nach([4.0, 3.0, 2.0, 1.0], 1))
assert ergebnis == 2, f"abbruch_nach([4.0, 3.0, 2.0, 1.0], 1) ergibt {ergebnis!r}, erwartet war 2."

# abbruch_nach ohne Epochen
ergebnis = wert_von(lambda: abbruch_nach([], 3))
assert ergebnis is None, f"abbruch_nach([], 3) ergibt {ergebnis!r}, erwartet war None."

# abbruch_nach mit einer einzigen Epoche
ergebnis = wert_von(lambda: abbruch_nach([55.5], 1))
assert ergebnis is None, f"abbruch_nach([55.5], 1) ergibt {ergebnis!r}, erwartet war None."

# Verglichen werden die Bestwerte, nicht die einzelnen Genauigkeiten
ergebnis = wert_von(lambda: abbruch_nach([80.0, 90.0, 50.0, 60.0, 70.0], 2))
assert ergebnis == 4, (
    f"abbruch_nach([80.0, 90.0, 50.0, 60.0, 70.0], 2) ergibt {ergebnis!r}, erwartet war 4 "
    "(Bestwert nach Epoche 4 und nach Epoche 2 ist 90.0).\n"
    "Tipp: Vergleichen Sie die Bestwerte aus accumulate(..., max), nicht die Genauigkeiten selbst."
)

# Eine späte Verbesserung zählt: der Vergleich beginnt geduld Epochen vorher
ergebnis = wert_von(lambda: abbruch_nach([10.0, 20.0, 15.0, 25.0, 24.0, 23.0, 22.0], 3))
assert ergebnis == 7, f"abbruch_nach([10.0, 20.0, 15.0, 25.0, 24.0, 23.0, 22.0], 3) ergibt {ergebnis!r}, erwartet war 7."

# Die Ausgabe des Programms
erwartet = "[30, 58, 89]\n[61.0, 70.5, 70.5, 74.1, 74.1, 74.1, 74.1]\n6\nNone"
assert vergleichbar(AUSGABE) == vergleichbar(erwartet), f"Erwartete Ausgabe:\n{erwartet}\nIhr Programm:\n{AUSGABE}"

# Viele zufällige Trainingsverläufe: trainingszeit
zufall = Zufall(4043)
faelle = []
for _ in range(400):
    anzahl = zufall.randint(0, 12)
    sekunden = [zufall.randint(1, 10000) for _ in range(anzahl)]
    werte = [float(zufall.randint(0, 20) * 5) for _ in range(anzahl)]
    faelle.append((sekunden, werte, zufall.randint(1, 5)))
for sekunden, _, _ in faelle:
    ergebnis = als_liste(wert_von(lambda: trainingszeit(sekunden)))
    erwartet = [sum(sekunden[: stelle + 1]) for stelle in range(len(sekunden))]
    assert ergebnis == erwartet, f"trainingszeit({sekunden}) ergibt {ergebnis!r}, erwartet war {erwartet!r}."

# Viele zufällige Trainingsverläufe: bestwerte
for _, werte, _ in faelle:
    ergebnis = als_liste(wert_von(lambda: bestwerte(werte)))
    erwartet = [max(werte[: stelle + 1]) for stelle in range(len(werte))]
    assert ergebnis == erwartet, f"bestwerte({werte}) ergibt {ergebnis!r}, erwartet war {erwartet!r}."

# Viele zufällige Trainingsverläufe: abbruch_nach
for _, werte, geduld in faelle:
    ergebnis = wert_von(lambda: abbruch_nach(werte, geduld))
    erwartet = vergleich_abbruch(werte, geduld)
    assert ergebnis == erwartet, f"abbruch_nach({werte}, {geduld}) ergibt {ergebnis!r}, erwartet war {erwartet!r}."

# Laufzeit: abbruch_nach liest jede Genauigkeit nur wenige Male
werte = Zaehlliste([float(stelle) / 1000 for stelle in range(4000)])
ergebnis = wert_von(lambda: abbruch_nach(werte, 10))
abbruch_zu_langsam = werte.lesezugriffe > 5 * 4000
assert ergebnis is None and not abbruch_zu_langsam, (
    f"abbruch_nach liest bei 4000 steigenden Genauigkeiten {werte.lesezugriffe}-mal aus der Liste; "
    "bei O(n) wären es höchstens einige Tausend.\n"
    "Tipp: Berechnen Sie die Bestwerte einmal mit accumulate, statt für jede Epoche max(...) von vorn zu suchen."
    if ergebnis is None
    else f"abbruch_nach mit 4000 steigenden Genauigkeiten und geduld 10 ergibt {ergebnis!r}, erwartet war None."
)

# Obere Grenze: trainingszeit mit 100 000 Epochen
sekunden = [zufall.randint(1, 10000) for _ in range(100000)]
ergebnis = als_liste(wert_von(lambda: trainingszeit(sekunden)))
assert isinstance(ergebnis, list) and len(ergebnis) == 100000 and ergebnis[-1] == sum(sekunden), (
    f"Bei 100 000 Epochen ergibt trainingszeit "
    + (f"{len(ergebnis)} Werte, der letzte {ergebnis[-1:]!r}" if isinstance(ergebnis, list) else repr(ergebnis))
    + f"; erwartet waren 100 000 Werte, der letzte {sum(sekunden)}."
)

# Obere Grenze: bestwerte mit 100 000 Epochen
werte = [stelle / 1000 for stelle in range(99000)] + [50.0] * 1000
ergebnis = als_liste(wert_von(lambda: bestwerte(werte)))
assert isinstance(ergebnis, list) and len(ergebnis) == 100000 and ergebnis[-1] == 98.999, (
    f"Bei 100 000 Epochen ergibt bestwerte "
    + (f"{len(ergebnis)} Werte, der letzte {ergebnis[-1:]!r}" if isinstance(ergebnis, list) else repr(ergebnis))
    + "; erwartet waren 100 000 Werte, der letzte 98.999."
)

# Obere Grenze: geduld 1000 bricht erst nach der letzten von 100 000 Epochen ab
ergebnis = (
    NICHT_GEPRUEFT  # nach gerissenem Laufzeittest nicht aufrufen: O(n²) bräche am Zeitlimit die ganze Prüfung ab
    if abbruch_zu_langsam
    else wert_von(lambda: abbruch_nach(werte, 1000))
)
assert ergebnis == 100000, NICHT_GEPRUEFT if abbruch_zu_langsam else (
    f"Bei 100 000 Epochen (Bestwert ab Epoche 99 000 gleich) ergibt abbruch_nach mit geduld 1000 {ergebnis!r}, "
    "erwartet war 100000."
)

# Obere Grenze: mit geduld 999 eine Epoche früher
ergebnis = NICHT_GEPRUEFT if abbruch_zu_langsam else wert_von(lambda: abbruch_nach(werte, 999))
assert ergebnis == 99999, NICHT_GEPRUEFT if abbruch_zu_langsam else (
    f"Bei 100 000 Epochen (Bestwert ab Epoche 99 000 gleich) ergibt abbruch_nach mit geduld 999 {ergebnis!r}, "
    "erwartet war 99999."
)
