# Automatisch erzeugt aus lehrkraft/muster/4_021_prozesskennzahlen.py - nicht von Hand ändern.
# vorlage-hash: 728b50185d2d18d4
# text-hash: 0d96289b6f7fcfad
# thema: funktionen
# inhalt: Closures und nonlocal

def gleich(a, b):
    """Vergleicht Zahlen und Tupel aus Zahlen mit einer kleinen Toleranz für Kommazahlen."""
    if isinstance(a, tuple) and isinstance(b, tuple):
        return len(a) == len(b) and all(gleich(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= 1e-9 * max(1, abs(b))
    return False


# normierer aus dem Beispiel
auf_eins = normierer(10, 50)
ergebnis = (auf_eins(30), auf_eins(10), auf_eins(50), auf_eins(60), auf_eins(0))
assert gleich(ergebnis, (0.5, 0.0, 1.0, 1.25, -0.25)), (
    f"normierer(10, 50) rechnet 30, 10, 50, 60 und 0 um in {ergebnis!r}, erwartet war (0.5, 0.0, 1.0, 1.25, -0.25).\n"
    "Tipp: (x - kleinster) / (groesster - kleinster); Werte außerhalb des Bereichs werden nicht abgeschnitten."
)

# Zwei Normierer stören sich nicht
a = normierer(0, 10)
b = normierer(-100, 100)
ergebnis = (a(5), b(5), a(10))
assert gleich(ergebnis, (0.5, 0.525, 1.0)), (
    f"Mit a = normierer(0, 10) und b = normierer(-100, 100) ergeben a(5), b(5) und a(10) {ergebnis!r}, "
    "erwartet war (0.5, 0.525, 1.0).\nTipp: Jede zurückgegebene Funktion muss ihre eigenen Grenzen benutzen, "
    "nicht globale Variablen."
)

# Mit Kommazahlen und an den Grenzen
ergebnis = (normierer(-10**6, 10**6)(0), normierer(0.5, 1.5)(1.25), normierer(-3, -1)(-2))
assert gleich(ergebnis, (0.5, 0.75, 0.5)), (
    f"normierer(-10**6, 10**6)(0), normierer(0.5, 1.5)(1.25) und normierer(-3, -1)(-2) ergeben {ergebnis!r}, "
    "erwartet war (0.5, 0.75, 0.5)."
)

# Ungültige Grenzen lösen sofort einen ValueError aus
ungueltige_grenzen = []
for kleinster, groesster in [(5, 5), (7, 3), (0.5, -0.5)]:
    try:
        normierer(kleinster, groesster)
        meldung = None
    except ValueError as fehler:
        meldung = str(fehler)
    ungueltige_grenzen.append((kleinster, groesster, meldung))
for kleinster, groesster, meldung in ungueltige_grenzen:
    assert meldung is not None, (
        f"normierer({kleinster}, {groesster}) soll sofort einen ValueError auslösen, hat aber keinen ausgelöst.\n"
        "Tipp: Prüfen Sie in normierer selbst, nicht erst in der zurückgegebenen Funktion; dort kommt die "
        "Division durch 0 erst später."
    )

# Ungültige Grenzen lösen sofort einen ValueError mit beiden Werten aus
for kleinster, groesster, meldung in ungueltige_grenzen:
    assert meldung is not None and str(kleinster) in meldung and str(groesster) in meldung, (
        f"normierer({kleinster}, {groesster}) soll sofort einen ValueError auslösen, dessen Meldung {kleinster} und "
        f"{groesster} enthält; bekommen: {'kein ValueError' if meldung is None else repr(meldung)}.\n"
        "Tipp: Prüfen Sie in normierer selbst, nicht erst in der zurückgegebenen Funktion; dort kommt die "
        "Division durch 0 erst später."
    )

# auswertung aus dem Beispiel, eine Auswertung
verpacken = auswertung()
schritte = [verpacken(12), verpacken(20)]
assert gleich(tuple(schritte), ((1, 12.0, 12), (2, 16.0, 20))), (
    f"verpacken(12) und verpacken(20) ergeben {schritte!r}, erwartet war [(1, 12.0, 12), (2, 16.0, 20)].\n"
    "Tipp: erfasse gibt (anzahl, durchschnitt, laengste) aller bisher erfassten Werte zurück."
)

# auswertung aus dem Beispiel, mit zwei unabhängigen Auswertungen
retouren = auswertung()
schritte.append(retouren(45))
schritte.append(verpacken(4))
erwartet = [(1, 12.0, 12), (2, 16.0, 20), (1, 45.0, 45), (3, 12.0, 20)]
assert all(gleich(x, y) for x, y in zip(schritte, erwartet)) and len(schritte) == 4, (
    f"verpacken(12), verpacken(20), retouren(45), verpacken(4) ergeben {schritte!r}, erwartet war {erwartet!r}.\n"
    "Tipp: Legen Sie anzahl, summe und laengste in auswertung an, nicht global, und kündigen Sie sie in "
    "erfasse mit nonlocal an."
)

# Der Wert 0 und mehrfach derselbe Wert
null = auswertung()
ergebnis = (null(0), null(0), null(0))
assert gleich(ergebnis, ((1, 0.0, 0), (2, 0.0, 0), (3, 0.0, 0))), (
    f"Dreimal erfasse(0) ergibt {ergebnis!r}, erwartet war ((1, 0.0, 0), (2, 0.0, 0), (3, 0.0, 0)).\n"
    "Tipp: Auch der Messwert 0 zählt mit; prüfen Sie Ihre Bedingungen, ob sie 0 als „kein Wert“ behandeln."
)

# Der Durchschnitt ist eine Kommazahl, auch wenn die Division nicht aufgeht
halb = auswertung()
ergebnis = (halb(1), halb(2))
assert gleich(ergebnis, ((1, 1.0, 1), (2, 1.5, 2))), (
    f"erfasse(1) und erfasse(2) ergeben {ergebnis!r}, erwartet war ((1, 1.0, 1), (2, 1.5, 2)).\n"
    "Tipp: Teilen Sie mit /, nicht mit //; // rundet auf eine ganze Zahl ab."
)

# Der Zustand steckt in der Closure, nicht in globalen Variablen
def neue_globale_namen():
    """Benutzt eine Auswertung und gibt die dabei neu angelegten globalen Namen und die Funktion zurück."""
    vorher = set(globals())
    erfasse = auswertung()
    erfasse(3)
    erfasse(9)
    return set(globals()) - vorher, erfasse


neu, messung = neue_globale_namen()
assert neu == set() and messung.__closure__ is not None, (
    (
        f"auswertung() und erfasse legen neue globale Variablen an: {sorted(neu)!r}."
        if neu
        else "erfasse hat keine Closure, merkt sich also nichts aus auswertung (etwa wegen global statt nonlocal)."
    )
    + "\n"
    "Tipp: Alles, was erfasse sich merken soll, gehört als lokale Variable in auswertung."
)

# Viele unabhängige Auswertungen mit zufälligen Werten
zufall = Zufall(4021)
auswertungen = [auswertung() for _ in range(10)]
werte = [[] for _ in range(10)]
for _ in range(500):
    nummer = zufall.randrange(10)
    minuten = zufall.choice([0, 1, 7, 60, zufall.randint(0, 10**6)])
    werte[nummer].append(minuten)
    ergebnis = auswertungen[nummer](minuten)
    erwartet = (len(werte[nummer]), sum(werte[nummer]) / len(werte[nummer]), max(werte[nummer]))
    assert gleich(ergebnis, erwartet), (
        f"Auswertung {nummer} nach den Werten {werte[nummer][-6:]} (die letzten): erfasse liefert {ergebnis!r}, "
        f"erwartet war {erwartet!r}."
    )

# Zufällige Normierer gegen eine Nachrechnung
for _ in range(300):
    kleinster = zufall.randint(-10**6, 10**6 - 1)
    groesster = zufall.randint(kleinster + 1, 10**6)
    x = zufall.randint(-10**6, 10**6)
    ergebnis = normierer(kleinster, groesster)(x)
    erwartet = (x - kleinster) / (groesster - kleinster)
    assert gleich(ergebnis, erwartet), f"normierer({kleinster}, {groesster})({x}) ergibt {ergebnis!r}, erwartet war {erwartet!r}."

# Die Auswertung sammelt nicht alle Werte
def laengste_sammlung(funktion):
    """Gibt die größte Länge eines Werts mit len() in der Closure von funktion zurück, sonst 0."""
    groesste = 0
    for zelle in funktion.__closure__ or ():
        try:
            groesste = max(groesste, len(zelle.cell_contents))
        except (TypeError, ValueError):
            pass
    return groesste


sammler = auswertung()
for minuten in range(200):
    sammler(minuten)
laenge = laengste_sammlung(sammler)
assert laenge <= 100, (
    f"Nach 200 Werten steckt in der Closure von erfasse eine Sammlung mit {laenge} Einträgen.\n"
    "Tipp: Merken Sie sich nur Anzahl, Summe und Maximum; sum und max über alle bisherigen Werte brauchen "
    "bei jedem Aufruf O(n) Schritte."
)

# Jeder Aufruf braucht O(1) Schritte, auch nach vielen Werten
erfasse = auswertung()
for minuten in range(500):
    erfasse(minuten % 1000)
_, schritte_spaet = zaehle_schritte(erfasse, 10**6)
_, schritte_frueh = zaehle_schritte(auswertung(), 10**6)
assert schritte_spaet <= schritte_frueh + 5, (
    f"Nach 500 Werten braucht ein Aufruf von erfasse {schritte_spaet} Schritte, der erste {schritte_frueh}.\n"
    "Tipp: Merken Sie sich Anzahl, Summe und Maximum, statt alle Werte zu sammeln und jedes Mal neu auszurechnen."
)


class ZuVielGerechnet(Exception):
    """Wird ausgelöst, sobald mit Messwerten öfter gerechnet wurde als erlaubt."""


class Messwert(int):
    """Eine ganze Zahl, die mitzählt, wie oft mit ihr addiert oder verglichen wird, auch innerhalb von sum und max."""

    rechnungen = 0
    # Mehr Rechnungen lösen ZuVielGerechnet aus, damit eine O(n)-Lösung nicht erst am Zeitlimit scheitert
    hoechstens = None

    def zaehle(self):
        """Zählt eine Rechnung und bricht ab, wenn es mehr als hoechstens werden."""
        Messwert.rechnungen += 1
        if Messwert.hoechstens is not None and Messwert.rechnungen > Messwert.hoechstens:
            raise ZuVielGerechnet


def gezaehlt(name):
    """Baut eine Methode, die wie die gleichnamige Methode von int rechnet und dabei mitzählt."""
    original = getattr(int, name)

    def methode(self, anderer):
        """Rechnet wie int und zählt die Rechnung mit."""
        self.zaehle()
        return original(self, anderer)

    return methode


for name in ["__add__", "__radd__", "__lt__", "__le__", "__gt__", "__ge__"]:
    setattr(Messwert, name, gezaehlt(name))

# Jeder Aufruf rechnet O(1)-mal mit den Werten, auch nicht versteckt in sum oder max
erfasse = auswertung()
for minuten in range(300):
    erfasse(Messwert(minuten))
Messwert.rechnungen = 0
erfasse(Messwert(7))
assert Messwert.rechnungen <= 10, (
    f"Nach 300 Werten addiert oder vergleicht ein Aufruf von erfasse {Messwert.rechnungen}-mal, erwartet waren "
    "höchstens 10.\nTipp: erfasse rechnet jedes Mal mit allen bisherigen Werten (etwa mit sum, max oder einer "
    "Schleife). Merken Sie sich Summe und Maximum und rechnen Sie nur den neuen Wert dazu."
)

# An der oberen Grenze: 100 000 Werte
erfasse = auswertung()
Messwert.rechnungen = 0
Messwert.hoechstens = 10 * 100000
try:
    for minuten in range(99999):
        erfasse(Messwert(minuten % 1000))
    ergebnis = erfasse(Messwert(10**6))
except ZuVielGerechnet:
    ergebnis = f"Abgebrochen nach {minuten} Werten: Bis dahin wurde schon über {Messwert.hoechstens}-mal addiert oder verglichen."
Messwert.hoechstens = None
erwartet = (100000, (sum(m % 1000 for m in range(99999)) + 10**6) / 100000, 10**6)
assert gleich(ergebnis, erwartet), (
    ergebnis
    if isinstance(ergebnis, str)
    else f"Nach 100 000 Werten liefert erfasse {ergebnis!r}, erwartet war {erwartet!r}."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "0.5 0.0 1.25\n(2, 16.0, 20)"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
