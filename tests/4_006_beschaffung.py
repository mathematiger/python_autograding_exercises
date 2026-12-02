# Automatisch erzeugt aus lehrkraft/muster/4_006_beschaffung.py - nicht von Hand ändern.
# vorlage-hash: d6e9fcb2f040ec41
# text-hash: 365723b39a9adc39
# thema: klassen
# inhalt: Vererbung, `super()` und Polymorphie

# Ein Kauf speichert seine Angaben, Bezeichnung und Laufzeit über die Basisklasse
k = Kauf("Monitor", 24, 300, 60)
angaben = tuple(getattr(k, name, None) for name in ["bezeichnung", "laufzeit_monate", "kaufpreis", "wartung_pro_jahr"])
assert angaben == ("Monitor", 24, 300, 60), (
    f'Kauf("Monitor", 24, 300, 60) hat bezeichnung, laufzeit_monate, kaufpreis, wartung_pro_jahr = {angaben!r}, '
    'erwartet waren ("Monitor", 24, 300, 60).'
)

# Gesamtkosten eines Kaufs mit glatten Beträgen
for argumente, erwartet in [
    (("Laptop A", 36, 1200, 100), 1500.0),
    (("Monitor", 24, 300, 60), 420.0),
    (("Server", 12, 5000, 0), 5000.0),
]:
    ergebnis = Kauf(*argumente).gesamtkosten()
    assert ergebnis == erwartet, (
        f"Kauf{argumente}.gesamtkosten() ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: Kaufpreis + wartung_pro_jahr * laufzeit_monate / 12, auf zwei Nachkommastellen gerundet."
    )

# Gesamtkosten eines Kaufs (nicht fest hinschreiben!), auf zwei Nachkommastellen gerundet
for argumente, erwartet in [
    (("Laptop A", 36, 1200, 100), 1500.0),
    (("Monitor", 24, 300, 60), 420.0),
    (("Drucker", 7, 1000, 100), 1058.33),
    (("Server", 12, 5000, 0), 5000.0),
]:
    ergebnis = Kauf(*argumente).gesamtkosten()
    assert ergebnis == erwartet, (
        f"Kauf{argumente}.gesamtkosten() ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: Kaufpreis + wartung_pro_jahr * laufzeit_monate / 12, auf zwei Nachkommastellen gerundet."
    )

# Ein Leasing speichert seine Angaben; die Abschlusszahlung ist ohne Angabe 0
angebot = Leasing("Laptop B", 36, 38)
angaben = tuple(getattr(angebot, name, None) for name in ["bezeichnung", "laufzeit_monate", "rate", "abschlusszahlung"])
assert angaben == ("Laptop B", 36, 38, 0), (
    f'Leasing("Laptop B", 36, 38) hat bezeichnung, laufzeit_monate, rate, abschlusszahlung = {angaben!r}, '
    'erwartet waren ("Laptop B", 36, 38, 0).'
)

# Gesamtkosten eines Leasings mit ganzzahligen Beträgen
for argumente, erwartet in [
    (("Laptop B", 36, 38, 50), 1418),
    (("Laptop B", 36, 38), 1368),
    (("Kopierer", 60, 85, 250), 5350),
]:
    ergebnis = Leasing(*argumente).gesamtkosten()
    assert ergebnis == erwartet, (
        f"Leasing{argumente}.gesamtkosten() ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: rate * laufzeit_monate + abschlusszahlung, auf zwei Nachkommastellen gerundet."
    )

# Gesamtkosten eines Leasings, auch mit Kommazahlen auf zwei Nachkommastellen gerundet
for argumente, erwartet in [
    (("Laptop B", 36, 38, 50), 1418),
    (("Laptop B", 36, 38), 1368),
    (("Tablet", 24, 19.99, 10), 489.76),
    (("Kopierer", 60, 85, 250), 5350),
    (("Software", 3, 33.333), 100.0),
]:
    ergebnis = Leasing(*argumente).gesamtkosten()
    assert ergebnis == erwartet, (
        f"Leasing{argumente}.gesamtkosten() ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: rate * laufzeit_monate + abschlusszahlung, auf zwei Nachkommastellen gerundet."
    )

# Kauf lässt die Basisklasse die Laufzeit prüfen, also wird sie über super() aufgerufen
for klasse, argumente in [(Kauf, ("x", 0, 100, 10))]:
    try:
        klasse(*argumente)
        fehler = None
    except ValueError as ausnahme:
        fehler = ausnahme
    assert fehler is not None, (
        f"{klasse.__name__}{argumente} muss einen ValueError auslösen, weil die Laufzeit nicht positiv ist.\n"
        "Tipp: Rufen Sie in __init__ mit super().__init__(bezeichnung, laufzeit_monate) die Basisklasse auf; "
        "sie prüft die Laufzeit."
    )

# Leasing lässt die Basisklasse die Laufzeit prüfen, also wird sie über super() aufgerufen
for klasse, argumente in [(Leasing, ("x", -3, 20))]:
    try:
        klasse(*argumente)
        fehler = None
    except ValueError as ausnahme:
        fehler = ausnahme
    assert fehler is not None, (
        f"{klasse.__name__}{argumente} muss einen ValueError auslösen, weil die Laufzeit nicht positiv ist.\n"
        "Tipp: Rufen Sie in __init__ mit super().__init__(bezeichnung, laufzeit_monate) die Basisklasse auf; "
        "sie prüft die Laufzeit."
    )

# super() wird benutzt
assert verwendet("super"), "Rufen Sie den Konstruktor der Basisklasse mit super().__init__(...) auf."

# monatlich und __str__ der Basisklasse funktionieren mit Kauf
for angebot, erwartet in [(Kauf("Laptop A", 36, 1200, 100), "Laptop A (Kauf): 1500.00 Euro, 41.67 Euro im Monat")]:
    assert str(angebot) == erwartet, f"str(...) ergibt {str(angebot)!r}, erwartet war {erwartet!r}."

# monatlich und __str__ der Basisklasse funktionieren mit Leasing
for angebot, erwartet in [(Leasing("Laptop B", 36, 38, 50), "Laptop B (Leasing): 1418.00 Euro, 39.39 Euro im Monat")]:
    assert str(angebot) == erwartet, f"str(...) ergibt {str(angebot)!r}, erwartet war {erwartet!r}."

# guenstigste wählt das Angebot mit den kleinsten Gesamtkosten
a = Kauf("A", 36, 1200, 100)
b = Leasing("B", 36, 38, 50)
c = Leasing("C", 36, 45)
d = Kauf("D", 36, 1300, 20)
for angebote, erwartet in [([a, b], b), ([b, a], b), ([a, c, d], d), ([c], c), ([a, b, c, d], d)]:
    ergebnis = guenstigste(angebote)
    namen = [angebot.bezeichnung for angebot in angebote]
    assert ergebnis is erwartet, (
        f"guenstigste(...) für die Angebote {namen} ergibt {getattr(ergebnis, 'bezeichnung', ergebnis)!r}, "
        f"erwartet war {erwartet.bezeichnung!r} mit {erwartet.gesamtkosten()} Euro."
    )

# Bei Gleichstand gewinnt das erste Angebot
e = Kauf("E", 12, 1000, 200)
f = Leasing("F", 12, 100)
ergebnis = guenstigste([e, f])
assert ergebnis is e, (
    f"Bei gleichen Gesamtkosten ergibt guenstigste([E, F]) {getattr(ergebnis, 'bezeichnung', ergebnis)!r}, "
    "erwartet war das erste Angebot 'E'.\nTipp: Ersetzen Sie das bisher beste nur bei echt kleineren Kosten."
)

# Auch in umgekehrter Reihenfolge gewinnt bei Gleichstand das erste Angebot
ergebnis = guenstigste([f, e])
assert ergebnis is f, (
    f"Bei gleichen Gesamtkosten ergibt guenstigste([F, E]) {getattr(ergebnis, 'bezeichnung', ergebnis)!r}, "
    "erwartet war das erste Angebot 'F'."
)


class Miete(Beschaffung):
    """Ein Mietangebot, das in der Aufgabe nicht vorkommt: fester Preis pro Monat."""

    def __init__(self, bezeichnung, laufzeit_monate, miete):
        """Speichert alle Angaben; Bezeichnung und Laufzeit über die Basisklasse."""
        super().__init__(bezeichnung, laufzeit_monate)
        self.miete = miete

    def gesamtkosten(self):
        """Gibt die Miete über die ganze Laufzeit zurück."""
        return self.miete * self.laufzeit_monate


# guenstigste funktioniert auch mit einer neuen Unterklasse
m = Miete("M", 36, 30)
try:
    ergebnis = guenstigste([a, m, b])
except AttributeError as ausnahme:
    ergebnis = ausnahme
assert ergebnis is m, (
    f"guenstigste([A, M, B]) mit einem Mietangebot M für 1080 Euro ergibt {getattr(ergebnis, 'bezeichnung', ergebnis)!r}, "
    "erwartet war 'M'.\nTipp: Benutzen Sie nur gesamtkosten(), nicht isinstance oder Attribute einzelner Unterklassen."
)

# Obere Grenze: größte Werte und 1000 Angebote
riesig = Kauf("Rechenzentrum", 600, 10**6, 10**6)
angebote = [Leasing(f"L{nummer}", 600, 85000 - nummer, 10**6) for nummer in range(999)] + [riesig]
ergebnis = guenstigste(angebote)
assert (riesig.gesamtkosten(), ergebnis.bezeichnung) == (51000000, "Rechenzentrum"), (
    "Kauf('Rechenzentrum', 600, 10**6, 10**6).gesamtkosten() und das günstigste von 1000 Angeboten: "
    f"erwartet 51000000 und das letzte, 'Rechenzentrum', bekommen {riesig.gesamtkosten()!r} und {getattr(ergebnis, 'bezeichnung', ergebnis)!r}."
)

def zufaellige_angebote():
    """Liefert 1000 zufällige Tupel (ist_kauf, monate, betrag, zusatz), bei jedem Aufruf dieselben."""
    zufall = Zufall(4009)
    angebote = []
    for versuch in range(1000):
        monate = zufall.randint(1, 600)
        betrag, zusatz = zufall.randint(0, 10**6) / 100, zufall.randint(0, 10**6) / 100
        angebote.append((zufall.random() < 0.5, monate, betrag, zusatz))
    return angebote


def angebot_und_genau(ist_kauf, monate, betrag, zusatz):
    """Erzeugt das Angebot und berechnet seine Gesamtkosten ohne Rundung."""
    if ist_kauf:
        return Kauf("K", monate, betrag, zusatz), betrag + zusatz * monate / 12
    return Leasing("L", monate, betrag, zusatz), betrag * monate + zusatz


# Viele zufällige Käufe: Gesamtkosten stimmen auf den Cent und sind auf zwei Stellen gerundet
fehlerfall = None
for ist_kauf, monate, betrag, zusatz in zufaellige_angebote():
    if not ist_kauf:
        continue
    angebot, genau = angebot_und_genau(ist_kauf, monate, betrag, zusatz)
    ergebnis = angebot.gesamtkosten()
    if abs(ergebnis - genau) > 0.005 + 1e-6 or ergebnis != round(ergebnis, 2):
        fehlerfall = (
            f"{type(angebot).__name__}('{angebot.bezeichnung}', {monate}, {betrag}, {zusatz}).gesamtkosten() ergibt {ergebnis!r}, "
            f"erwartet war {round(genau, 2)} (genau {genau}, auf zwei Nachkommastellen gerundet)."
        )
        break
assert fehlerfall is None, fehlerfall

# Viele zufällige Angebote: Gesamtkosten stimmen auf den Cent und sind auf zwei Stellen gerundet
fehlerfall = None
for ist_kauf, monate, betrag, zusatz in zufaellige_angebote():
    angebot, genau = angebot_und_genau(ist_kauf, monate, betrag, zusatz)
    ergebnis = angebot.gesamtkosten()
    if abs(ergebnis - genau) > 0.005 + 1e-6 or ergebnis != round(ergebnis, 2):
        fehlerfall = (
            f"{type(angebot).__name__}('{angebot.bezeichnung}', {monate}, {betrag}, {zusatz}).gesamtkosten() ergibt {ergebnis!r}, "
            f"erwartet war {round(genau, 2)} (genau {genau}, auf zwei Nachkommastellen gerundet)."
        )
        break
assert fehlerfall is None, fehlerfall

# Viele zufällige Listen aus Kauf, Leasing und Miete: guenstigste liefert das erste mit den kleinsten Kosten
zufall = Zufall(40092)
fehlerfall = None
for versuch in range(300):
    angebote = []
    for nummer in range(1, versuch // 20 + 2):  # erst kurze Listen, damit die Meldung klein bleibt
        art = zufall.choice(["Kauf", "Leasing", "Miete"])
        if art == "Kauf":
            angebote.append(Kauf(f"{art}{nummer}", 12, zufall.choice([600, 1200]), zufall.choice([0, 600])))
        elif art == "Leasing":
            angebote.append(Leasing(f"{art}{nummer}", 12, zufall.choice([50, 100]), zufall.choice([0, 600])))
        else:
            angebote.append(Miete(f"{art}{nummer}", 12, zufall.choice([50, 100, 150])))
    kosten = [angebot.gesamtkosten() for angebot in angebote]
    erwartet = angebote[kosten.index(min(kosten))]
    try:
        ergebnis = guenstigste(angebote)
    except AttributeError as ausnahme:
        fehlerfall = (
            f"guenstigste(...) für {[a.bezeichnung for a in angebote]} löst {ausnahme!r} aus.\n"
            "Tipp: Benutzen Sie nur gesamtkosten(), nicht isinstance oder Attribute einzelner Unterklassen."
        )
        break
    if ergebnis is not erwartet:
        fehlerfall = (
            f"guenstigste(...) für {[(a.bezeichnung, k) for a, k in zip(angebote, kosten)]} (Name, Gesamtkosten) ergibt "
            f"{getattr(ergebnis, 'bezeichnung', ergebnis)!r}, erwartet war {erwartet.bezeichnung!r}, das erste mit den kleinsten Kosten."
        )
        break
assert fehlerfall is None, fehlerfall

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "Laptop A (Kauf): 1500.00 Euro, 41.67 Euro im Monat\n"
    "Laptop B (Leasing): 1418.00 Euro, 39.39 Euro im Monat\n"
    "Günstigstes Angebot: Laptop B"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
