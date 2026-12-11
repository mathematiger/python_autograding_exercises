# Automatisch erzeugt aus lehrkraft/muster/3_005_merge_sort.py - nicht von Hand ändern.
# vorlage-hash: db6d13c215138a1a
# text-hash: 3bab97e47c2c7f1a
# thema: algorithmen
# inhalt: Merge Sort rekursiv

# Das Beispiel aus der Aufgabe: zwei sortierte Listen zusammenführen
ergebnis = zusammenfuehren([3, 8, 9], [1, 8, 12])
erwartet = [1, 3, 8, 8, 9, 12]
if isinstance(ergebnis, list) and len(ergebnis) < len(erwartet) and ergebnis == erwartet[: len(ergebnis)]:
    hinweis = "Tipp: Ist eine Liste aufgebraucht, hängen Sie den Rest der anderen an."
else:
    hinweis = "Tipp: Vergleichen Sie links[i] mit rechts[j] und hängen Sie den kleineren Wert an das Ergebnis."
assert ergebnis == erwartet, f"zusammenfuehren([3, 8, 9], [1, 8, 12]) ergibt {ergebnis!r}, erwartet war {erwartet}.\n{hinweis}"

# Weitere Paare (nicht fest hinschreiben!)
for links, rechts, erwartet in [
    ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6]),
    ([4, 5, 6], [1, 2, 3], [1, 2, 3, 4, 5, 6]),
    ([1, 5, 9], [2, 3, 4, 10, 11], [1, 2, 3, 4, 5, 9, 10, 11]),
    ([7], [7], [7, 7]),
]:
    ergebnis = zusammenfuehren(links, rechts)
    assert ergebnis == erwartet, (
        f"zusammenfuehren({links}, {rechts}) ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: Ist eine Liste aufgebraucht, hängen Sie den Rest der anderen an, z. B. mit rechts[j:]."
    )

# Eine leere Liste beim Zusammenführen
for links, rechts in [([], [4, 5]), ([4, 5], []), ([], [])]:
    ergebnis = zusammenfuehren(links, rechts)
    erwartet = links + rechts
    assert ergebnis == erwartet, f"zusammenfuehren({links}, {rechts}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Das Beispiel aus der Aufgabe wird sortiert
try:
    ergebnis = merge_sort([17, 3, 12, 3, 8])
    hinweis = (
        "Tipp: Teilen Sie die Liste in der Mitte, sortieren Sie beide Hälften mit merge_sort "
        "und geben Sie zusammenfuehren(links, rechts) zurück."
    )
except RecursionError:
    ergebnis = "RecursionError (die Funktion ruft sich endlos selbst auf)"
    hinweis = (
        "Tipp: Eine Liste mit höchstens einem Element ist schon sortiert; brechen Sie bei len(werte) <= 1 ab. "
        "Bei len(werte) == 0 allein zerfällt eine Liste mit einem Element in [] und sich selbst und wird nie kleiner."
    )
assert ergebnis == [3, 3, 8, 12, 17], (
    f"merge_sort([17, 3, 12, 3, 8]) ergibt {ergebnis!r}, erwartet war [3, 3, 8, 12, 17].\n{hinweis}"
)

# Weitere Listen (nicht fest hinschreiben!)
for werte, erwartet in [
    ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
    ([1, 2, 3, 4], [1, 2, 3, 4]),
    ([2, 1], [1, 2]),
    ([83500, 83410, 83455], [83410, 83455, 83500]),
    ([9, 9, 1, 9], [1, 9, 9, 9]),
]:
    ergebnis = merge_sort(list(werte))
    assert ergebnis == erwartet, f"merge_sort({werte}) ergibt {ergebnis!r}, erwartet war {erwartet}."


def kurz_sortiert(werte):
    """Ruft merge_sort für eine kurze Liste auf; liefert bei endloser Rekursion eine Beschreibung statt einer Liste."""
    try:
        return merge_sort(list(werte))
    except RecursionError:
        return "RecursionError (die Funktion ruft sich endlos selbst auf)"


TIPP_ABBRUCH = (
    "Tipp: Eine Liste mit höchstens einem Element ist schon sortiert; das ist die Abbruchbedingung "
    "(len(werte) <= 1)."
)

# Eine leere Liste
ergebnis = kurz_sortiert([])
assert ergebnis == [], f"merge_sort([]) ergibt {ergebnis!r}, erwartet war [].\n" + TIPP_ABBRUCH

# Eine Liste mit einem Element
ergebnis = kurz_sortiert([42])
assert ergebnis == [42], f"merge_sort([42]) ergibt {ergebnis!r}, erwartet war [42].\n" + TIPP_ABBRUCH

# Auch kurze Listen kommen als neue Liste zurück
for werte in [[], [42]]:
    ergebnis = merge_sort(werte)
    assert ergebnis == werte and ergebnis is not werte, (
        f"merge_sort({werte}) gibt die übergebene Liste selbst zurück, erwartet war eine neue Liste.\n"
        "Tipp: Geben Sie im Abbruchfall list(werte) oder werte[:] zurück."
    )

# Hilfsfunktion für die folgenden Meldungen: Wo weicht das Ergebnis zuerst ab?
def erste_abweichung(ergebnis, erwartet):
    """Beschreibt die erste Stelle, an der ergebnis von der Liste erwartet abweicht."""
    if not isinstance(ergebnis, list):
        return f"Ihr Ergebnis ist {ergebnis!r}, keine Liste."
    for index in range(min(len(ergebnis), len(erwartet))):
        if ergebnis[index] != erwartet[index]:
            return f"An Index {index} steht {ergebnis[index]}, erwartet war {erwartet[index]}."
    return f"Ihre Liste hat {len(ergebnis)} Elemente, erwartet waren {len(erwartet)}."


# Eine längere Liste wird richtig sortiert
ergebnis = merge_sort([(37 * zahl) % 1009 for zahl in range(1009)])
assert ergebnis == list(range(1009)), (
    "Eine gemischte Liste der Zahlen 0 bis 1008 ist nach merge_sort nicht sortiert. "
    + erste_abweichung(ergebnis, list(range(1009)))
)

# merge_sort lässt die übergebene Liste unverändert
werte = [17, 3, 12, 8]
ergebnis = merge_sort(werte)
assert werte == [17, 3, 12, 8], (
    f"Nach ergebnis = merge_sort(werte) mit werte = [17, 3, 12, 8] ist werte {werte}; "
    "erwartet war werte unverändert.\n"
    "Tipp: Arbeiten Sie mit den Hälften werte[:mitte] und werte[mitte:]; das sind neue Listen."
)

# sorted(...) wird nicht benutzt
assert not verwendet("sorted"), "Benutzen Sie nicht sorted(...), sondern führen Sie die Listen selbst zusammen."

# liste.sort() wird nicht benutzt
assert not verwendet("sort"), "Benutzen Sie nicht .sort(), sondern führen Sie die Listen selbst zusammen."


# Diese Funktion ersetzt merge_sort bzw. zusammenfuehren zeitweise und zählt die Aufrufe
def zaehle_aufrufe(name, werte):
    """Ruft merge_sort(werte) auf und zählt dabei die Aufrufe der Funktion name."""
    original = globals()[name]
    aufrufe = []

    def spion(*argumente):
        """Merkt sich den Aufruf und ruft dann die echte Funktion auf."""
        aufrufe.append(argumente)
        return original(*argumente)

    globals()[name] = spion
    try:
        globals()["merge_sort"](werte)
    finally:
        globals()[name] = original
    return len(aufrufe)


# merge_sort ruft sich selbst auf
anzahl = zaehle_aufrufe("merge_sort", [4, 3, 2, 1])
assert anzahl >= 3, (
    f"merge_sort([4, 3, 2, 1]) hat sich {anzahl - 1}-mal selbst aufgerufen; Merge Sort sortiert beide Hälften "
    "rekursiv mit merge_sort."
)

# merge_sort benutzt zusammenfuehren
anzahl = zaehle_aufrufe("zusammenfuehren", [4, 3, 2, 1])
assert anzahl >= 3, (
    f"merge_sort([4, 3, 2, 1]) hat zusammenfuehren {anzahl}-mal aufgerufen, erwartet war dreimal "
    "(zweimal für die Hälften, einmal für die ganze Liste).\n"
    "Tipp: Geben Sie am Ende zusammenfuehren(links, rechts) mit den beiden sortierten Hälften zurück."
)

# zusammenfuehren führt selbst zusammen, statt mit liste.sort() zu sortieren
_, schritte = zaehle_schritte(zusammenfuehren, list(range(0, 2000, 2)), list(range(1, 2000, 2)))
assert schritte >= 1000, (
    f"zusammenfuehren hat für zwei verzahnte Listen mit je 1000 Zahlen nur {schritte} Zeilen ausgeführt; "
    "wer selbst zusammenführt, braucht mindestens eine Schleifenrunde pro Element.\n"
    "Tipp: Benutzen Sie nicht liste.sort(), sondern vergleichen Sie links[i] mit rechts[j] in einer Schleife."
)

# Viele zufällige Paare sortierter Listen (nicht fest hinschreiben!)
zufall = Zufall(3005)
for runde in range(400):
    links = sorted(zufall.randint(0, 20) for _ in range(runde // 40))
    rechts = sorted(zufall.randint(0, 20) for _ in range(zufall.randint(0, 10)))
    ergebnis = zusammenfuehren(list(links), list(rechts))
    erwartet = sorted(links + rechts)
    assert ergebnis == erwartet, f"zusammenfuehren({links}, {rechts}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Viele zufällige Listen, auch mit gleichen Zeitstempeln
for runde in range(400):
    werte = [zufall.randint(0, 20) for _ in range(runde // 20)]
    ergebnis = merge_sort(list(werte))
    assert ergebnis == sorted(werte), f"merge_sort({werte}) ergibt {ergebnis!r}, erwartet war {sorted(werte)}."

# Diese Zeitstempel zählen, wie oft sie verglichen werden
class Zeitstempel:
    """Zeitstempel, der jeden Vergleich mitzählt (a > b und a >= b leitet Python auf b < a und b <= a um)."""

    vergleiche = 0

    def __init__(self, wert):
        """Merkt sich den Wert."""
        self.wert = wert

    def __lt__(self, anderer):
        """Vergleicht mit < und zählt mit."""
        Zeitstempel.vergleiche += 1
        return self.wert < anderer.wert

    def __le__(self, anderer):
        """Vergleicht mit <= und zählt mit."""
        Zeitstempel.vergleiche += 1
        return self.wert <= anderer.wert

    def __eq__(self, anderer):
        """Vergleicht mit == und zählt mit."""
        Zeitstempel.vergleiche += 1
        return self.wert == anderer.wert


# zusammenfuehren vergleicht nur die beiden vordersten Elemente, O(n) statt O(n²)
zusammenfuehren_linear = False
Zeitstempel.vergleiche = 0
zusammenfuehren([Zeitstempel(w) for w in range(0, 400, 2)], [Zeitstempel(w) for w in range(1, 400, 2)])
zusammenfuehren_linear = Zeitstempel.vergleiche <= 2000
assert zusammenfuehren_linear, (
    f"zusammenfuehren hat für zwei verzahnte Listen mit je 200 Zeitstempeln {Zeitstempel.vergleiche}-mal zwei "
    "Zeitstempel verglichen, erwartet waren höchstens 2000 (bei O(n) etwa einer pro Element).\n"
    "Tipp: Suchen Sie das kleinste Element nicht jedes Mal mit min(...) oder einer inneren Schleife unter allen "
    "übrigen; vergleichen Sie nur links[i] mit rechts[j] und rücken Sie dann weiter."
)

# Die Schritte wachsen wie n · log n, nicht wie n²
_, schritte_klein = zaehle_schritte(merge_sort, [zufall.randint(0, 2 * 10**9) for _ in range(250)])
_, schritte_gross = zaehle_schritte(merge_sort, [zufall.randint(0, 2 * 10**9) for _ in range(1000)])
assert schritte_gross <= 7 * schritte_klein, (
    f"merge_sort braucht für 250 Zeitstempel {schritte_klein} Schritte, für viermal so viele {schritte_gross}, "
    f"also {schritte_gross / schritte_klein:.1f}-mal so viele. Bei O(n log n) wären es etwa 5-mal so viele, "
    "bei O(n²) 16-mal.\n"
    "Tipp: zusammenfuehren soll jedes Element nur einmal anfassen: vergleichen, anhängen, weiterrücken. "
    "Sortieren Sie dort nicht noch einmal mit Schleifen."
)

# 50 000 zufällige Zeitstempel werden sortiert
werte = [zufall.randint(0, 2 * 10**9) for _ in range(50000)]
ZU_LANGSAM = (
    "Nicht geprüft: zusammenfuehren braucht zu viele Vergleiche (siehe den Test zu O(n) oben); mit 50 000 "
    "Zeitstempeln würde die Prüfung zu lange dauern."
)
if zusammenfuehren_linear:
    ergebnis = merge_sort(list(werte))
    meldung = "Eine Liste mit 50 000 zufälligen Zeitstempeln ist nach merge_sort nicht richtig sortiert. " + (
        erste_abweichung(ergebnis, sorted(werte))
    )
else:
    ergebnis = None
    meldung = ZU_LANGSAM
assert ergebnis == sorted(werte), meldung

# Zwei sortierte Listen mit zusammen 50 000 Zeitstempeln werden zusammengeführt
links = sorted(werte[:25000])
rechts = sorted(werte[25000:])
if zusammenfuehren_linear:
    ergebnis = zusammenfuehren(list(links), list(rechts))
    meldung = (
        "Zwei sortierte Listen mit je 25 000 zufälligen Zeitstempeln ergeben mit zusammenfuehren keine richtig "
        "sortierte Liste. " + erste_abweichung(ergebnis, sorted(werte))
    )
else:
    ergebnis = None
    meldung = ZU_LANGSAM
assert ergebnis == sorted(werte), meldung

# Die Ausgabe des Programms stimmt
assert vergleichbar(AUSGABE) == vergleichbar("[1, 3, 8, 8, 9, 12]\n[3, 3, 8, 12, 17]"), (
    f"Erwartete Ausgabe:\n[1, 3, 8, 8, 9, 12]\n[3, 3, 8, 12, 17]\nIhr Programm:\n{AUSGABE}"
)
