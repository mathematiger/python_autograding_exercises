# Automatisch erzeugt aus lehrkraft/muster/4_005_sprint.py - nicht von Hand ändern.
# vorlage-hash: 195a1f6faed492c8
# text-hash: e3266750603114a3
# thema: klassen
# inhalt: `property` mit Setter

# kapazitaet ist mit @property angelegt
assert isinstance(Sprint.__dict__.get("kapazitaet"), property), (
    "In der Klasse Sprint ist kapazitaet keine Property.\n"
    "Tipp: Schreiben Sie @property in die Zeile über die Methode kapazitaet."
)

# geplant ist mit @property angelegt
assert isinstance(Sprint.__dict__.get("geplant"), property), (
    "In der Klasse Sprint ist geplant keine Property.\n"
    "Tipp: Schreiben Sie @property in die Zeile über die Methode geplant."
)

# auslastung ist mit @property angelegt
assert isinstance(Sprint.__dict__.get("auslastung"), property), (
    "In der Klasse Sprint ist auslastung keine Property.\n"
    "Tipp: Schreiben Sie @property in die Zeile über die Methode auslastung."
)

def ungefaehr(wert, erwartet):
    """Prüft, ob wert eine Zahl ist, die bis auf Rundungsfehler gleich erwartet ist."""
    return isinstance(wert, (int, float)) and abs(wert - erwartet) < 1e-9


# Ein neuer Sprint hat die angegebene Kapazität und nichts geplant
try:
    sprint = Sprint(40)
    werte = (sprint.kapazitaet, sprint.geplant, sprint.auslastung)
    fehler = None
except Exception as ausnahme:
    werte = None
    fehler = ausnahme
assert fehler is None and werte == (40, 0, 0), (
    f"Für Sprint(40) ergeben kapazitaet, geplant, auslastung {werte!r} bzw. lösen {fehler!r} aus, "
    "erwartet war (40, 0, 0.0)."
    + (
        "\nTipp: Der Setter von kapazitaet speichert den Wert in self._kapazitaet; der Getter liest ihn dort."
        if fehler is not None or werte[0] != 40
        else ""
    )
)

# geplant summiert die Story Points der eingeplanten Aufgaben
sprint = Sprint(40)
sprint.einplanen("Anmeldung per E-Mail", 13)
sprint.einplanen("Passwort zurücksetzen", 8)
assert sprint.geplant == 21, (
    f"Nach dem Einplanen von 13 und 8 Story Points ergibt geplant {sprint.geplant!r}, erwartet war 21."
)

# auslastung ist der verplante Anteil in Prozent
assert ungefaehr(sprint.auslastung, 52.5), (
    f"Bei 21 von 40 Story Points ergibt auslastung {sprint.auslastung!r}, erwartet war 52.5.\n"
    + (
        "Tipp: Geben Sie den Wert mit return zurück, statt ihn mit print auszugeben."
        if sprint.auslastung is None
        else "Tipp: Rechnen Sie self.geplant / self.kapazitaet * 100."
    )
)

# geplant und auslastung sind nach jedem Einplanen aktuell (nicht nur in __init__ ausrechnen!)
sprint = Sprint(20)
werte = []
for titel, punkte in [("Logo austauschen", 2), ("Export als CSV", 5), ("Suche beschleunigen", 8)]:
    sprint.einplanen(titel, punkte)
    werte.append((sprint.geplant, sprint.auslastung))
assert [geplant for geplant, _ in werte] == [2, 7, 15] and all(
    ungefaehr(auslastung, erwartet) for (_, auslastung), erwartet in zip(werte, [10, 35, 75])
), (
    f"Bei Kapazität 20 und Aufgaben mit 2, 5 und 8 Punkten ergeben (geplant, auslastung) nacheinander {werte}, "
    "erwartet war [(2, 10.0), (7, 35.0), (15, 75.0)]."
    + (
        "\nTipp: Rechnen Sie bei jedem Lesen neu aus den Aufgaben in self.aufgaben, statt einen Wert zu speichern."
        if len(set(werte)) < 3
        else ""
    )
)

# Die Kapazität lässt sich ändern, die Auslastung passt sich an
sprint = Sprint(40)
sprint.einplanen("Anmeldung per E-Mail", 13)
sprint.einplanen("Passwort zurücksetzen", 8)
sprint.kapazitaet = 30
assert sprint.kapazitaet == 30 and ungefaehr(sprint.auslastung, 70), (
    f"Nach sprint.kapazitaet = 30 (21 Punkte geplant) ist kapazitaet {sprint.kapazitaet!r} und auslastung "
    f"{sprint.auslastung!r}, erwartet war 30 und 70.0."
)

# Genau so viel Kapazität wie geplant ist erlaubt
try:
    sprint.kapazitaet = 21
    fehler = None
except ValueError as ausnahme:
    fehler = ausnahme
assert fehler is None and sprint.kapazitaet == 21 and ungefaehr(sprint.auslastung, 100), (
    f"sprint.kapazitaet = 21 (21 Punkte geplant) ergibt die Ausnahme {fehler!r}; danach ist kapazitaet {sprint.kapazitaet!r} und auslastung "
    f"{sprint.auslastung!r}, erwartet war 21 und 100.0."
    + ("\nTipp: Nur eine Kapazität, die echt kleiner als geplant ist, löst einen ValueError aus." if fehler is not None else "")
)

# Eine negative Kapazität löst ValueError aus und ändert nichts
sprint = Sprint(40)
try:
    sprint.kapazitaet = -5
    fehler = "kein Fehler"
except ValueError:
    fehler = "ValueError"
assert fehler == "ValueError" and sprint.kapazitaet == 40, (
    f"sprint.kapazitaet = -5 bei Kapazität 40 ergibt {fehler}, danach ist kapazitaet {sprint.kapazitaet!r}; "
    "erwartet war ValueError und weiterhin 40.\n"
    "Tipp: Prüfen Sie im Setter zuerst und speichern Sie den Wert erst, wenn er gültig ist."
)

# Eine Kapazität von 0 löst ValueError aus und ändert nichts
sprint = Sprint(40)
try:
    sprint.kapazitaet = 0
    fehler = "kein Fehler"
except ValueError:
    fehler = "ValueError"
assert fehler == "ValueError" and sprint.kapazitaet == 40, (
    f"sprint.kapazitaet = 0 bei Kapazität 40 ergibt {fehler}, danach ist kapazitaet {sprint.kapazitaet!r}; "
    "erwartet war ValueError und weiterhin 40.\n"
    + (
        "Tipp: Auch 0 ist ungültig, prüfen Sie also wert <= 0, nicht wert < 0."
        if fehler == "kein Fehler"
        else "Tipp: Prüfen Sie im Setter zuerst und speichern Sie den Wert erst, wenn er gültig ist."
    )
)

# Die kleinste erlaubte Kapazität ist 1
try:
    kapazitaet = Sprint(1).kapazitaet
    fehler = None
except ValueError as ausnahme:
    kapazitaet = None
    fehler = ausnahme
assert fehler is None and kapazitaet == 1, (
    f"Sprint(1) ergibt die Kapazität {kapazitaet!r} bzw. löst {fehler!r} aus, erwartet war Kapazität 1.\n"
    "Tipp: Nur 0 oder weniger löst einen ValueError aus, also wert <= 0."
)

# Eine Kapazität unter den geplanten Punkten löst ValueError aus und ändert nichts
sprint = Sprint(40)
sprint.einplanen("Anmeldung per E-Mail", 13)
sprint.einplanen("Passwort zurücksetzen", 8)
try:
    sprint.kapazitaet = 20
    fehler = "kein Fehler"
except ValueError:
    fehler = "ValueError"
assert fehler == "ValueError" and sprint.kapazitaet == 40, (
    f"sprint.kapazitaet = 20 bei 21 geplanten Punkten ergibt {fehler}, danach ist kapazitaet {sprint.kapazitaet!r}; "
    "erwartet war ValueError und weiterhin 40.\n"
    "Tipp: Vergleichen Sie im Setter den neuen Wert mit self.geplant."
)

# Schon beim Anlegen wird die Kapazität geprüft
ergebnisse = []
for wert in [0, -3]:
    try:
        Sprint(wert)
        ergebnisse.append("kein Fehler")
    except ValueError:
        ergebnisse.append("ValueError")
assert ergebnisse == ["ValueError", "ValueError"], (
    f"Sprint(0) und Sprint(-3) ergeben {ergebnisse}, erwartet war beide Male ValueError.\n"
    "Tipp: __init__ schreibt self.kapazitaet = kapazitaet und geht damit über Ihren Setter."
)

# geplant und auslastung lassen sich nicht zuweisen
sprint = Sprint(40)
ergebnisse = []
for name in ["geplant", "auslastung"]:
    try:
        setattr(sprint, name, 5)
        ergebnisse.append("kein Fehler")
    except AttributeError:
        ergebnisse.append("AttributeError")
assert ergebnisse == ["AttributeError", "AttributeError"], (
    f"sprint.geplant = 5 und sprint.auslastung = 5 ergeben {ergebnisse}, erwartet war beide Male AttributeError.\n"
    "Tipp: Schreiben Sie für geplant und auslastung nur @property, keinen Setter."
)

# einplanen nutzt die Properties: zu große Aufgaben passen nicht
sprint = Sprint(10)
sprint.einplanen("Logo austauschen", 8)
try:
    sprint.einplanen("Export als CSV", 5)
    fehler = "kein Fehler"
except ValueError:
    fehler = "ValueError"
assert fehler == "ValueError" and sprint.geplant == 8, (
    f"Bei Kapazität 10 und 8 geplanten Punkten ergibt einplanen mit 5 Punkten {fehler}, geplant ist danach "
    f"{sprint.geplant!r}; erwartet war ValueError und weiterhin 8."
)

# Obere Grenze: 1000 Aufgaben mit je 100 Punkten bei Kapazität 10**6
sprint = Sprint(10**6)
for nummer in range(1000):
    sprint.einplanen(f"Aufgabe {nummer}", 100)
sprint.kapazitaet = 100000
try:
    sprint.kapazitaet = 99999
    fehler = "kein Fehler"
except ValueError:
    fehler = "ValueError"
assert (sprint.geplant, sprint.kapazitaet, fehler) == (100000, 100000, "ValueError") and ungefaehr(sprint.auslastung, 100), (
    "Sprint(10**6) mit 1000 Aufgaben zu je 100 Punkten, dann kapazitaet = 100000 und = 99999: "
    "erwartet geplant 100000, kapazitaet 100000, auslastung 100.0 und ValueError beim zweiten Zuweisen, "
    f"bekommen {sprint.geplant!r}, {sprint.kapazitaet!r}, {sprint.auslastung!r} und {fehler}."
)

# Viele zufällige Abläufe: Properties und ValueError stimmen mit einer Nachrechnung überein
zufall = Zufall(4005)
fehlerfall = None
for versuch in range(300):
    start = zufall.randint(-3, 40)
    schritte = [f"Sprint({start})"]
    try:
        sprint = Sprint(start)
        ausgeloest = False
    except ValueError:
        ausgeloest = True
    if ausgeloest != (start <= 0):
        fehlerfall = (schritte, start <= 0, ausgeloest, None, None)
        break
    if ausgeloest:
        continue
    kapazitaet, geplant = start, 0
    for schritt in range(10):
        if zufall.random() < 0.6:
            punkte = zufall.randint(1, 15)
            schritte.append(f"einplanen('A', {punkte})")
            erlaubt = geplant + punkte <= kapazitaet
            try:
                sprint.einplanen("A", punkte)
                ausgeloest = False
            except ValueError:
                ausgeloest = True
            if erlaubt:
                geplant += punkte
        else:
            wert = zufall.randint(-3, 60)
            schritte.append(f"kapazitaet = {wert}")
            erlaubt = wert > 0 and wert >= geplant
            try:
                sprint.kapazitaet = wert
                ausgeloest = False
            except ValueError:
                ausgeloest = True
            if erlaubt:
                kapazitaet = wert
        bekommen = (sprint.kapazitaet, sprint.geplant, sprint.auslastung)
        stimmt = bekommen[:2] == (kapazitaet, geplant) and ungefaehr(bekommen[2], 100 * geplant / kapazitaet)
        if ausgeloest == erlaubt or not stimmt:
            fehlerfall = (schritte, not erlaubt, ausgeloest, (kapazitaet, geplant, 100 * geplant / kapazitaet), bekommen)
            break
    if fehlerfall is not None:
        break
assert fehlerfall is None, (
    f"Nach {', '.join(fehlerfall[0])}: beim letzten Schritt erwartet {'ein' if fehlerfall[1] else 'kein'} ValueError, "
    f"bekommen {'ein' if fehlerfall[2] else 'kein'} ValueError; "
    f"(kapazitaet, geplant, auslastung) erwartet {fehlerfall[3]}, bekommen {fehlerfall[4]}."
)

# Die Ausgabe des Programms stimmt
assert vergleichbar(AUSGABE) == vergleichbar("21 52.5\n30 70.0"), f"Erwartete Ausgabe:\n21 52.5\n30 70.0\nIhr Programm:\n{AUSGABE}"
