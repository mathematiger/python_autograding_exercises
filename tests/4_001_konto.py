# Automatisch erzeugt aus lehrkraft/muster/4_001_konto.py - nicht von Hand ändern.
# vorlage-hash: 7e40a7711a406eee
# text-hash: e0294574cd6c9aa6
# thema: klassen
# inhalt: Klassen und Invarianten

# Attribute werden in __init__ gesetzt
k = Konto("Bo", 10)
assert (k.inhaber, k.stand) == ("Bo", 10), (
    f"Nach Konto('Bo', 10) erwartet inhaber='Bo' und stand=10, "
    f"gefunden: inhaber={getattr(k, 'inhaber', None)!r}, stand={getattr(k, 'stand', None)!r}."
)

# Ohne Anfangsstand ist der Stand 0
assert Konto("Cem").stand == 0, f"Konto('Cem').stand ergibt {Konto('Cem').stand!r}, erwartet war 0 (Standardwert)."

# einzahlen erhöht den Stand
k = Konto("Bo", 10)
k.einzahlen(25)
assert k.stand == 35, f"Nach Konto('Bo', 10), einzahlen(25) ist stand {k.stand!r}, erwartet war 35."

# abheben verringert den Stand
k = Konto("Bo", 10)
k.abheben(5)
assert k.stand == 5, f"Nach Konto('Bo', 10), abheben(5) ist stand {k.stand!r}, erwartet war 5."

# einzahlen und abheben verändern den Stand
k = Konto("Bo", 10)
k.einzahlen(25)
k.abheben(5)
assert k.stand == 30, f"Nach Konto('Bo', 10), einzahlen(25), abheben(5) ist stand {k.stand!r}, erwartet war 30."

# Abheben über dem Stand löst ValueError aus und ändert nichts
k = Konto("Bo", 10)
try:
    k.abheben(50)
    fehler = None
except ValueError as ausnahme:
    fehler = ausnahme
assert fehler is not None and k.stand == 10, (
    "abheben(50) bei Stand 10 muss einen ValueError auslösen und den Stand bei 10 lassen; "
    f"Ausnahme: {fehler!r}, Stand danach: {k.stand!r}.\n"
    "Tipp: Prüfen Sie zuerst und ändern Sie den Stand erst danach."
)

# Den ganzen Stand abheben ist erlaubt
k = Konto("Bo", 10)
try:
    k.abheben(10)
    fehler = None
except ValueError as ausnahme:
    fehler = ausnahme
assert fehler is None and k.stand == 0, (
    f"abheben(10) bei Stand 10 muss klappen und den Stand auf 0 setzen; Ausnahme: {fehler!r}, Stand danach: {k.stand!r}.\n"
    "Tipp: Verboten ist nur ein Betrag über dem Stand, also betrag > self.stand."
)

# Der kleinste positive Betrag 1 ist erlaubt
k = Konto("Bo", 10)
try:
    k.einzahlen(1)
    k.abheben(1)
    fehler = None
except ValueError as ausnahme:
    fehler = ausnahme
assert fehler is None and k.stand == 10, (
    "einzahlen(1) und danach abheben(1) bei Stand 10 müssen klappen, Stand danach 10; "
    f"Ausnahme: {fehler!r}, Stand danach: {k.stand!r}.\n"
    "Tipp: Verboten sind nur Beträge <= 0."
)

# einzahlen(0) löst ValueError aus
k = Konto("Bo", 10)
try:
    k.einzahlen(0)
    geklappt = True
except ValueError:
    geklappt = False
assert not geklappt and k.stand == 10, (
    "Konto mit Stand 10: einzahlen(0) muss einen ValueError auslösen und den Stand bei 10 lassen; "
    f"{'es kam kein ValueError' if geklappt else 'der ValueError kam'}, der Stand ist danach {k.stand!r}.\n"
    "Tipp: Verboten sind Beträge <= 0, also auch 0. Prüfen Sie den Betrag, bevor Sie den Stand ändern."
)

# einzahlen mit negativem Betrag löst ValueError aus
k = Konto("Bo", 10)
try:
    k.einzahlen(-5)
    geklappt = True
except ValueError:
    geklappt = False
assert not geklappt and k.stand == 10, (
    "Konto mit Stand 10: einzahlen(-5) muss einen ValueError auslösen und den Stand bei 10 lassen; "
    f"{'es kam kein ValueError' if geklappt else 'der ValueError kam'}, der Stand ist danach {k.stand!r}.\n"
    "Tipp: Prüfen Sie den Betrag, bevor Sie den Stand ändern."
)

# abheben(0) löst ValueError aus
k = Konto("Bo", 10)
try:
    k.abheben(0)
    geklappt = True
except ValueError:
    geklappt = False
assert not geklappt and k.stand == 10, (
    "Konto mit Stand 10: abheben(0) muss einen ValueError auslösen und den Stand bei 10 lassen; "
    f"{'es kam kein ValueError' if geklappt else 'der ValueError kam'}, der Stand ist danach {k.stand!r}.\n"
    "Tipp: Verboten sind Beträge <= 0, also auch 0. Prüfen Sie den Betrag, bevor Sie den Stand ändern."
)

# abheben mit negativem Betrag löst ValueError aus
k = Konto("Bo", 10)
try:
    k.abheben(-5)
    geklappt = True
except ValueError:
    geklappt = False
assert not geklappt and k.stand == 10, (
    "Konto mit Stand 10: abheben(-5) muss einen ValueError auslösen und den Stand bei 10 lassen; "
    f"{'es kam kein ValueError' if geklappt else 'der ValueError kam'}, der Stand ist danach {k.stand!r}.\n"
    "Tipp: Ein negativer Betrag würde den Stand erhöhen. Prüfen Sie den Betrag, bevor Sie den Stand ändern."
)

# Große Beträge an der oberen Grenze
k = Konto("Bo", 10**9)
try:
    k.abheben(10**9)
    k.einzahlen(10**9)
    k.einzahlen(10**9)
    fehler = None
except ValueError as ausnahme:
    fehler = ausnahme
assert fehler is None and k.stand == 2 * 10**9, (
    "Konto('Bo', 10**9), abheben(10**9), einzahlen(10**9), einzahlen(10**9): "
    f"erwartet stand {2 * 10**9} ohne Ausnahme, bekommen stand {k.stand!r}, Ausnahme: {fehler!r}.\n"
    "Tipp: Den ganzen Stand abzuheben ist erlaubt (betrag > self.stand ist verboten, nicht betrag >= self.stand)."
)

# Viele zufällige Buchungen: Stand und ValueError stimmen mit einer Nachrechnung überein
zufall = Zufall(4001)
fehlerfall = None
for versuch in range(300):
    start = zufall.randint(0, 200)
    k = Konto("Zufall", start)
    erwartet = start
    buchungen = []
    for schritt in range(15):
        methode = zufall.choice(["einzahlen", "abheben"])
        betrag = zufall.randint(-20, 150)
        buchungen.append(f"{methode}({betrag})")
        erlaubt = betrag > 0 and (methode == "einzahlen" or betrag <= erwartet)
        try:
            getattr(k, methode)(betrag)
            ausgeloest = False
        except ValueError:
            ausgeloest = True
        if erlaubt:
            erwartet = erwartet + betrag if methode == "einzahlen" else erwartet - betrag
        if ausgeloest == erlaubt or k.stand != erwartet:
            fehlerfall = (start, buchungen, erlaubt, ausgeloest, erwartet, k.stand)
            break
    if fehlerfall is not None:
        break
assert fehlerfall is None, (
    f"Konto('Zufall', {fehlerfall[0]}), dann {', '.join(fehlerfall[1])}: "
    f"bei der letzten Buchung erwartet {'kein' if fehlerfall[2] else 'ein'} ValueError und stand {fehlerfall[4]}, "
    f"bekommen {'ein' if fehlerfall[3] else 'kein'} ValueError und stand {fehlerfall[5]!r}."
)

# __str__ liefert den beschriebenen Text
k = Konto("Anna", 120)
assert vergleichbar(str(k)) == vergleichbar("Konto von Anna: 120 Euro"), f'str(Konto("Anna", 120)) ergibt {str(k)!r}, erwartet war "Konto von Anna: 120 Euro".'

# __str__ setzt Inhaber und Stand des jeweiligen Kontos ein
k = Konto("Bo", 7)
assert vergleichbar(str(k)) == vergleichbar("Konto von Bo: 7 Euro"), (
    f'str(Konto("Bo", 7)) ergibt {str(k)!r}, erwartet war "Konto von Bo: 7 Euro".\n'
    "Tipp: Setzen Sie self.inhaber und self.stand in den Text ein, statt ihn fest hinzuschreiben."
)

# Die Ausgabe des Programms stimmt
assert vergleichbar(AUSGABE) == vergleichbar("Konto von Anna: 120 Euro"), f'Erwartete Ausgabe: "Konto von Anna: 120 Euro" – Ihr Programm: "{AUSGABE}"'
