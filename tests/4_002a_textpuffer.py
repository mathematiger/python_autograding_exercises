# Automatisch erzeugt aus lehrkraft/muster/4_002a_textpuffer.py - nicht von Hand ändern.
# vorlage-hash: 1eabadb2ff32b673
# text-hash: ae325cd61f641fb9
# thema: klassen
# inhalt: `__getitem__` und `__setitem__` mit Tupel

BEISPIEL = "CPU  23 % \nRAM  97 %!\n      Netz"


def ausnahme_bei(aktion):
    """Führt aktion() aus und gibt den Typnamen der Ausnahme zurück, oder None, wenn keine kam."""
    try:
        aktion()
    except Exception as fehler:
        return type(fehler).__name__
    return None


def inhalt(puffer):
    """Liest alle Zeichen des Puffers über puffer[z, s] als Liste von Zeilen-Texten aus."""
    zeilen = []
    for z in range(puffer.zeilen):
        zeile = ""
        for s in range(puffer.spalten):
            zeile += puffer[z, s]
        zeilen.append(zeile)
    return zeilen


def beispiel():
    """Baut den Puffer aus dem Beispiel."""
    puffer = Textpuffer(3, 10)
    puffer.schreibe(0, 0, "CPU  23 %")
    puffer.schreibe(1, 0, "RAM  97 %")
    puffer[1, 9] = "!"
    puffer.schreibe(2, 6, "Netz ok")
    return puffer


def setze(puffer, stelle, zeichen):
    """Gibt eine Funktion zurück, die puffer[stelle] = zeichen ausführt (für ausnahme_bei)."""

    def aktion():
        """Schreibt zeichen an stelle."""
        puffer[stelle] = zeichen

    return aktion


TIPP_STELLE = (
    "Tipp: Prüfen Sie in _pruefe_stelle 0 <= zeile < self.zeilen und 0 <= spalte < self.spalten und lösen Sie "
    "sonst mit raise IndexError(…) aus; rufen Sie die Prüfung zuerst auf."
)

# __init__ speichert zeilen und spalten
p = Textpuffer(3, 10)
assert (getattr(p, "zeilen", None), getattr(p, "spalten", None)) == (3, 10), (
    f"Nach Textpuffer(3, 10) erwartet zeilen=3 und spalten=10, gefunden: zeilen={getattr(p, 'zeilen', None)!r}, "
    f"spalten={getattr(p, 'spalten', None)!r}."
)

# Ein neuer Puffer enthält überall Leerzeichen
p = Textpuffer(3, 10)
werte = [p[0, 0], p[2, 9], p[1, 4]]
assert werte == [" ", " ", " "], (
    f"In einem neuen Textpuffer(3, 10) ergeben p[0, 0], p[2, 9], p[1, 4] {werte!r}, erwartet waren drei Leerzeichen.\n"
    "Tipp: puffer[z, s] ruft __getitem__(self, (z, s)) auf; packen Sie mit zeile, spalte = stelle aus."
)

# Ein geschriebenes Zeichen lässt sich wieder lesen
p = Textpuffer(3, 10)
p[1, 9] = "!"
assert p[1, 9] == "!", (
    f"Nach p[1, 9] = '!' ergibt p[1, 9] {p[1, 9]!r}, erwartet war '!'.\n"
    "Tipp: puffer[z, s] = zeichen ruft __setitem__(self, (z, s), zeichen) auf."
)

# Ein Zeichen landet nur an seiner Stelle
p = Textpuffer(3, 4)
p[0, 1] = "x"
assert inhalt(p) == [" x  ", "    ", "    "], (
    f"Nach p = Textpuffer(3, 4) und p[0, 1] = 'x' liest sich der Puffer zeilenweise als {inhalt(p)!r}, erwartet war "
    "[' x  ', '    ', '    '].\nTipp: [[' '] * spalten] * zeilen macht alle Zeilen zu derselben Liste (Aufgabe "
    "2_020a); legen Sie jede Zeile in einer Schleife neu an. Achten Sie auch auf die Reihenfolge [zeile][spalte]."
)

# Zeichen an mehreren Stellen, auch in der letzten Zeile und Spalte
p = Textpuffer(2, 3)
p[1, 2] = "z"
p[0, 0] = "a"
p[1, 0] = "y"
p[0, 0] = "b"
assert inhalt(p) == ["b  ", "y z"], (
    f"Nach p = Textpuffer(2, 3), p[1, 2] = 'z', p[0, 0] = 'a', p[1, 0] = 'y', p[0, 0] = 'b' liest sich der Puffer "
    f"als {inhalt(p)!r}, erwartet war ['b  ', 'y z']."
)

# Ein Puffer aus einem einzigen Feld
p = Textpuffer(1, 1)
p[0, 0] = "#"
assert inhalt(p) == ["#"], f"Nach p = Textpuffer(1, 1) und p[0, 0] = '#' ergibt p[0, 0] {inhalt(p)[0]!r}, erwartet war '#'."

# Zwei Puffer sind voneinander unabhängig
erster, zweiter = Textpuffer(2, 2), Textpuffer(2, 2)
zweiter[0, 0] = "x"
assert erster[0, 0] == " ", (
    f"Nach erster, zweiter = Textpuffer(2, 2), Textpuffer(2, 2) und zweiter[0, 0] = 'x' ist erster[0, 0] "
    f"{erster[0, 0]!r}, erwartet war ' '.\nTipp: Legen Sie die Felder in __init__ auf self an, nicht als Klassenattribut."
)

# Lesen: eine Zeile unterhalb des Puffers löst IndexError aus
p = Textpuffer(3, 10)
fehler = ausnahme_bei(lambda: p[3, 0])
assert fehler == "IndexError", f"Bei Textpuffer(3, 10) löst p[3, 0] {fehler or 'keine Ausnahme'} aus, erwartet war IndexError.\n" + TIPP_STELLE

# Lesen: eine Spalte rechts außerhalb löst IndexError aus
fehler = ausnahme_bei(lambda: p[0, 10])
assert fehler == "IndexError", f"Bei Textpuffer(3, 10) löst p[0, 10] {fehler or 'keine Ausnahme'} aus, erwartet war IndexError.\n" + TIPP_STELLE

# Lesen: eine negative Spalte löst IndexError aus
fehler = ausnahme_bei(lambda: p[0, -1])
assert fehler == "IndexError", (
    f"Bei Textpuffer(3, 10) löst p[0, -1] {fehler or 'keine Ausnahme'} aus, erwartet war IndexError.\n"
    "Tipp: Eine Liste nimmt bei -1 still das letzte Element; prüfen Sie auch 0 <= spalte."
)

# Lesen: eine negative Zeile löst IndexError aus
fehler = ausnahme_bei(lambda: p[-1, 0])
assert fehler == "IndexError", (
    f"Bei Textpuffer(3, 10) löst p[-1, 0] {fehler or 'keine Ausnahme'} aus, erwartet war IndexError.\n"
    "Tipp: Eine Liste nimmt bei -1 still das letzte Element; prüfen Sie auch 0 <= zeile."
)

# Lesen: Stellen weit außerhalb lösen IndexError aus
falsch = []
for stelle in [(10**6, 0), (0, 10**6), (-(10**6), -(10**6)), (3, 10)]:
    if ausnahme_bei(lambda: p[stelle]) != "IndexError":
        falsch.append(stelle)
assert not falsch, f"Bei Textpuffer(3, 10) lösen diese Stellen beim Lesen keinen IndexError aus: {falsch}.\n" + TIPP_STELLE

# Lesen: die Ecken des Puffers sind erlaubt
p = Textpuffer(3, 10)
fehler = [stelle for stelle in [(0, 0), (0, 9), (2, 0), (2, 9)] if ausnahme_bei(lambda: p[stelle]) is not None]
assert not fehler, (
    f"Bei Textpuffer(3, 10) lösen diese Stellen eine Ausnahme aus, obwohl sie im Puffer liegen: {fehler}.\n"
    "Tipp: Erlaubt ist 0 <= zeile < zeilen, also bis zeilen - 1 einschließlich."
)

# Schreiben: Stellen außerhalb lösen IndexError aus
p = Textpuffer(3, 10)
falsch = [stelle for stelle in [(3, 0), (0, 10), (0, -1), (-1, 0), (10**6, 10**6)] if ausnahme_bei(setze(p, stelle, "x")) != "IndexError"]
assert not falsch, f"Bei Textpuffer(3, 10) lösen diese Stellen beim Schreiben keinen IndexError aus: {falsch}.\n" + TIPP_STELLE

# Schreiben an einer Stelle außerhalb lässt den Puffer unverändert
p = Textpuffer(3, 10)
for stelle in [(3, 0), (0, 10), (0, -1), (-1, 0), (-1, -1)]:
    ausnahme_bei(setze(p, stelle, "x"))
assert inhalt(p) == [" " * 10] * 3, (
    f"Nach Schreibversuchen an (3, 0), (0, 10), (0, -1), (-1, 0) und (-1, -1) liest sich Textpuffer(3, 10) als "
    f"{inhalt(p)!r}, erwartet war er unverändert leer.\n"
    "Tipp: Prüfen Sie die Stelle, bevor Sie etwas schreiben; bei -1 schreibt eine Liste still ans Ende."
)

# Schreiben: ein leerer Text löst ValueError aus
p = Textpuffer(3, 10)
fehler = ausnahme_bei(setze(p, (0, 0), ""))
assert fehler == "ValueError", (
    f"p[0, 0] = '' löst {fehler or 'keine Ausnahme'} aus, erwartet war ValueError.\n"
    "Tipp: Prüfen Sie len(zeichen) != 1 und lösen Sie dann raise ValueError(…) aus."
)

# Schreiben: zwei Zeichen lösen ValueError aus
fehler = ausnahme_bei(setze(p, (0, 0), "ab"))
assert fehler == "ValueError", (
    f"p[0, 0] = 'ab' löst {fehler or 'keine Ausnahme'} aus, erwartet war ValueError.\n"
    "Tipp: Prüfen Sie len(zeichen) != 1 und lösen Sie dann raise ValueError(…) aus."
)

# Nach einem ValueError ist der Puffer unverändert
p = Textpuffer(2, 3)
p[0, 1] = "x"
for zeichen in ["", "ab", "Netz"]:
    ausnahme_bei(setze(p, (0, 1), zeichen))
assert inhalt(p) == [" x ", "   "], (
    f"Nach p[0, 1] = 'x' und den Versuchen p[0, 1] = '', 'ab', 'Netz' liest sich der Puffer als {inhalt(p)!r}, "
    "erwartet war [' x ', '   ']. Tipp: Prüfen Sie zuerst und schreiben Sie erst danach."
)

# Jedes einzelne Zeichen ist erlaubt, auch ein Leerzeichen
p = Textpuffer(1, 4)
fehler = [z for z in ["%", " ", "ä", "9"] if ausnahme_bei(setze(p, (0, 0), z)) is not None]
assert not fehler, f"p[0, 0] = … löst bei diesen Zeichen eine Ausnahme aus, obwohl sie genau ein Zeichen lang sind: {fehler!r}."

# __str__: ein leerer Puffer aus zwei Zeilen
p = Textpuffer(2, 3)
assert str(p).rstrip("\n").split("\n") == ["   ", "   "], (
    f"str(Textpuffer(2, 3)) ergibt {str(p)!r}, erwartet war '   \\n   ' (zwei Zeilen aus je drei Leerzeichen).\n"
    "Tipp: ''.join(liste) macht aus einer Liste von Zeichen einen Text, '\\n'.join(zeilen) verbindet die Zeilen."
)

# schreibe: ein Text, der ganz in die Zeile passt
p = Textpuffer(2, 6)
p.schreibe(1, 1, "ok")
assert inhalt(p) == ["      ", " ok   "], f"Nach Textpuffer(2, 6) und schreibe(1, 1, 'ok') liest sich der Puffer als {inhalt(p)!r}, erwartet war ['      ', ' ok   ']."

# schreibe: am rechten Rand wird abgeschnitten
p = Textpuffer(1, 5)
fehler = ausnahme_bei(lambda: p.schreibe(0, 2, "Netz ok"))
assert fehler is None and inhalt(p) == ["  Net"], (
    f"Nach Textpuffer(1, 5) und schreibe(0, 2, 'Netz ok') ist die Ausnahme {fehler!r} und der Puffer {inhalt(p)!r}, "
    "erwartet war keine Ausnahme und ['  Net'].\nTipp: Es passen nur self.spalten - spalte Zeichen; text[:platz] "
    "schneidet den Rest ab."
)

# schreibe: ein Text, der genau bis zum rechten Rand reicht
p = Textpuffer(1, 5)
p.schreibe(0, 1, "abcd")
assert inhalt(p) == [" abcd"], f"Nach Textpuffer(1, 5) und schreibe(0, 1, 'abcd') ist der Puffer {inhalt(p)!r}, erwartet war [' abcd']."

# schreibe: ab der letzten Spalte passt ein Zeichen
p = Textpuffer(1, 5)
p.schreibe(0, 4, "xyz")
assert inhalt(p) == ["    x"], f"Nach Textpuffer(1, 5) und schreibe(0, 4, 'xyz') ist der Puffer {inhalt(p)!r}, erwartet war ['    x']."

# schreibe: ein leerer Text ändert nichts
p = Textpuffer(1, 3)
p[0, 0] = "a"
fehler = ausnahme_bei(lambda: p.schreibe(0, 1, ""))
assert fehler is None and inhalt(p) == ["a  "], f"schreibe(0, 1, '') ergibt die Ausnahme {fehler!r} und den Puffer {inhalt(p)!r}, erwartet war keine Ausnahme und ['a  ']."

# schreibe überschreibt vorhandene Zeichen
p = Textpuffer(1, 6)
p.schreibe(0, 0, "RAM 50")
p.schreibe(0, 4, "97")
assert inhalt(p) == ["RAM 97"], f"Nach schreibe(0, 0, 'RAM 50') und schreibe(0, 4, '97') ist der Puffer {inhalt(p)!r}, erwartet war ['RAM 97']."

# schreibe: eine Startstelle außerhalb löst IndexError aus und schreibt nichts
p = Textpuffer(2, 5)
falsch = []
for zeile, spalte in [(2, 0), (0, 5), (0, -1), (-1, 0), (-1, 3)]:
    if ausnahme_bei(lambda: p.schreibe(zeile, spalte, "abc")) != "IndexError":
        falsch.append((zeile, spalte))
assert not falsch and inhalt(p) == [" " * 5] * 2, (
    f"Bei Textpuffer(2, 5) lösen schreibe an diesen Startstellen keinen IndexError aus: {falsch}; der Puffer ist "
    f"danach {inhalt(p)!r}, erwartet war er leer.\nTipp: Prüfen Sie die Startstelle mit _pruefe_stelle, auch wenn "
    "der Text links davon anfängt (Spalte -1) und rechts in den Puffer hineinreichen würde."
)

# __str__ aus dem Beispiel, ohne auf Leerzeichen am Zeilenende zu achten
ergebnis = [zeile.rstrip() for zeile in str(beispiel()).rstrip("\n").split("\n")]
assert ergebnis == ["CPU  23 %", "RAM  97 %!", "      Netz"], (
    f"str(puffer) aus dem Beispiel ergibt {str(beispiel())!r}, erwartet war {BEISPIEL!r}.\n"
    "Tipp: Von 'Netz ok' passen ab Spalte 6 nur vier Zeichen in eine Zeile mit zehn Spalten."
)

# __str__ aus dem Beispiel, genau: jede Zeile hat zehn Zeichen
assert str(beispiel()) == BEISPIEL, (
    f"str(puffer) aus dem Beispiel ergibt {str(beispiel())!r}, erwartet war genau {BEISPIEL!r}.\n"
    "Tipp: Jede Zeile hat genau spalten Zeichen, auch Leerzeichen am Ende; kein '\\n' nach der letzten Zeile."
)


BEIDE = "IndexError oder ValueError"


def stimmt(ergebnis, erwartet):
    """Prüft ein Ergebnis; sind Stelle und Zeichen beide falsch, gilt jede der beiden Ausnahmen."""
    if erwartet == BEIDE:
        return ergebnis in ("IndexError", "ValueError")
    return ergebnis == erwartet


def nachbau(zeilen, spalten, aktionen):
    """Vergleichslösung: führt die Aktionen auf einem Dictionary (zeile, spalte) → Zeichen aus."""
    felder = {}
    ergebnisse = []
    for art, zeile, spalte, wert in aktionen:
        innen = 0 <= zeile < zeilen and 0 <= spalte < spalten
        if art == "lesen":
            ergebnisse.append(felder.get((zeile, spalte), " ") if innen else "IndexError")
        elif art == "setzen":
            if not innen and len(wert) != 1:
                ergebnisse.append(BEIDE)
            elif not innen:
                ergebnisse.append("IndexError")
            elif len(wert) != 1:
                ergebnisse.append("ValueError")
            else:
                felder[(zeile, spalte)] = wert
                ergebnisse.append(None)
        else:
            if not innen:
                ergebnisse.append("IndexError")
                continue
            for versatz, zeichen in enumerate(wert):
                if spalte + versatz < spalten:
                    felder[(zeile, spalte + versatz)] = zeichen
            ergebnisse.append(None)
    text = "\n".join("".join(felder.get((z, s), " ") for s in range(spalten)) for z in range(zeilen))
    return ergebnisse, text


def ausfuehren(puffer, aktion):
    """Führt eine Aktion auf dem Puffer aus; gibt das gelesene Zeichen, den Namen der Ausnahme oder None zurück."""
    art, zeile, spalte, wert = aktion
    try:
        if art == "lesen":
            return puffer[zeile, spalte]
        if art == "setzen":
            puffer[zeile, spalte] = wert
        else:
            puffer.schreibe(zeile, spalte, wert)
    except Exception as fehler:
        return type(fehler).__name__
    return None


def zufallsaktionen(zufall, zeilen, spalten, anzahl):
    """Erzeugt anzahl zufällige Aktionen; etwa jede fünfte Stelle liegt außerhalb."""
    aktionen = []
    for _ in range(anzahl):
        zeile = zufall.randint(-2, zeilen + 1) if zufall.random() < 0.2 else zufall.randrange(zeilen)
        spalte = zufall.randint(-2, spalten + 1) if zufall.random() < 0.2 else zufall.randrange(spalten)
        art = zufall.choice(["lesen", "setzen", "setzen", "schreiben"])
        if art == "setzen":
            wert = zufall.choice(["#", "a", " ", "%", "", "ab"])
        else:
            wert = "".join(zufall.choice("abc xyz") for _ in range(zufall.randint(0, spalten + 2)))
        aktionen.append((art, zeile, spalte, wert))
    return aktionen


# 300 zufällige Abläufe aus Lesen, Setzen und schreibe, verglichen mit einem Nachbau
zufall = Zufall(40021)
fehlerfall = None
for _ in range(300):
    zeilen, spalten = zufall.randint(1, 5), zufall.randint(1, 8)
    aktionen = zufallsaktionen(zufall, zeilen, spalten, 12)
    erwartet, erwarteter_text = nachbau(zeilen, spalten, aktionen)
    p = Textpuffer(zeilen, spalten)
    for nummer, aktion in enumerate(aktionen):
        ergebnis = ausfuehren(p, aktion)
        if not stimmt(ergebnis, erwartet[nummer]):
            fehlerfall = (zeilen, spalten, aktionen[: nummer + 1], ergebnis, erwartet[nummer])
            break
    if fehlerfall is None and str(p) != erwarteter_text:
        fehlerfall = (zeilen, spalten, aktionen, str(p), erwarteter_text)
    if fehlerfall is not None:
        break
assert fehlerfall is None, (
    f"Textpuffer({fehlerfall[0]}, {fehlerfall[1]}), dann die Aktionen (Art, Zeile, Spalte, Wert) {fehlerfall[2]}: "
    f"zuletzt bekommen {fehlerfall[3]!r}, erwartet war {fehlerfall[4]!r} "
    "(ein Zeichen beim Lesen, der Name der Ausnahme oder None, am Ende der Text von str)."
)

# An der oberen Grenze: 200 × 200 Felder, 10 000 Aktionen
zufall = Zufall(400211)
aktionen = zufallsaktionen(zufall, 200, 200, 10_000)
erwartet, erwarteter_text = nachbau(200, 200, aktionen)
p = Textpuffer(200, 200)
abweichend = [nummer for nummer, aktion in enumerate(aktionen) if not stimmt(ausfuehren(p, aktion), erwartet[nummer])]
assert not abweichend and str(p) == erwarteter_text, (
    f"Bei Textpuffer(200, 200) und 10 000 zufälligen Aktionen weichen {len(abweichend)} Ergebnisse ab"
    f"{f', zuerst Aktion {abweichend[0]}: {aktionen[abweichend[0]]}' if abweichend else ''}; "
    f"str(puffer) stimmt {'' if str(p) == erwarteter_text else 'nicht '}überein."
)


def schritte_lesen_schreiben(groesse):
    """Zählt die ausgeführten Zeilen für ein Lesen und ein Setzen in einem Puffer groesse × groesse."""
    puffer = Textpuffer(groesse, groesse)

    def zugriff():
        """Liest ein Feld und setzt ein anderes."""
        puffer[groesse - 1, 0] = "x"
        return puffer[0, groesse - 1]

    return zaehle_schritte(zugriff)[1]


# Laufzeit: Lesen und Setzen werden bei einem größeren Puffer nicht langsamer
klein, gross = schritte_lesen_schreiben(10), schritte_lesen_schreiben(200)
assert gross <= klein + 5 and gross <= 40, (
    f"Ein Lesen und ein Setzen brauchen bei 10 × 10 Feldern {klein} und bei 200 × 200 Feldern {gross} ausgeführte "
    "Zeilen, erwartet war bei beiden etwa gleich viel.\nTipp: Mit einer Liste von Listen erreichen Sie jedes Feld "
    "direkt über self._felder[zeile][spalte], ohne Schleife."
)

# Laufzeit: schreibe hängt nur von der Länge des Texts ab, nicht von der Breite des Puffers
p_schmal, p_breit = Textpuffer(1, 20), Textpuffer(1, 200)
schmal = zaehle_schritte(p_schmal.schreibe, 0, 0, "x" * 5)[1]
breit = zaehle_schritte(p_breit.schreibe, 0, 0, "x" * 5)[1]
assert breit <= schmal + 5, (
    f"schreibe(0, 0, 'xxxxx') braucht bei 20 Spalten {schmal} und bei 200 Spalten {breit} ausgeführte Zeilen, "
    "erwartet war bei beiden etwa gleich viel.\nTipp: Schreiben Sie nur die Felder, auf die ein Zeichen des Texts "
    "kommt, statt die ganze Zeile neu aufzubauen."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "!\nCPU  23 %\nRAM  97 %!\n      Netz"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
