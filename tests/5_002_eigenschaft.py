# Automatisch erzeugt aus lehrkraft/muster/5_002_eigenschaft.py - nicht von Hand ändern.
# vorlage-hash: e7c7b158449f76cf
# text-hash: b4f73c259ce84a8a
# thema: klassen
# inhalt: `property` nachbauen

# fget und fset werden gespeichert
def lesen(objekt):
    """Funktion zum Lesen für die Tests."""
    return 1


def schreiben(objekt, wert):
    """Funktion zum Schreiben für die Tests; tut nichts."""


e = Eigenschaft(lesen, schreiben)
assert getattr(e, "fget", None) is lesen and getattr(e, "fset", None) is schreiben, (
    "Eigenschaft(lesen, schreiben) muss die Funktionen in den Attributen fget und fset speichern; "
    f"gefunden: fget={getattr(e, 'fget', None)!r}, fset={getattr(e, 'fset', None)!r}."
)

# Ohne zweites Argument ist fset None
e = Eigenschaft(lesen)
assert getattr(e, "fset", "fehlt") is None, (
    f"Eigenschaft(lesen) muss fset auf None setzen; gefunden: {getattr(e, 'fset', 'fehlt')!r}."
)

# Lesen ruft fget auf, Schreiben ruft fset auf
try:
    regel = Alarmregel("CPU", 90)
    ergebnis = (regel.schwellwert, getattr(regel, "_schwellwert", None))
except Exception as fehler:
    ergebnis = f"{type(fehler).__name__}: {fehler}"
assert ergebnis == (90, 90), (
    f"Nach Alarmregel('CPU', 90) sind schwellwert und _schwellwert {ergebnis!r}, erwartet waren 90 und 90.\n"
    "Tipp: __set__ muss self.fset(objekt, wert) aufrufen (fset legt _schwellwert an), __get__ muss "
    "self.fget(objekt) zurückgeben."
)

# Ein neuer Wert geht durch den Setter
regel = Alarmregel("RAM", 80)
regel.schwellwert = 65
assert (regel.schwellwert, regel.beschreibung) == (65, "Alarm, wenn RAM über 65 %"), (
    f"Nach regel.schwellwert = 65 ergeben schwellwert und beschreibung {regel.schwellwert!r} und "
    f"{regel.beschreibung!r}, erwartet waren 65 und 'Alarm, wenn RAM über 65 %'."
)

# Die Prüfung im Setter greift, der alte Wert bleibt
regel = Alarmregel("CPU", 90)
for wert in [120, -5, 100.5]:
    try:
        regel.schwellwert = wert
        fehler = None
    except ValueError as ausnahme:
        fehler = ausnahme
    assert fehler is not None and regel.schwellwert == 90, (
        f"regel.schwellwert = {wert!r} muss einen ValueError auslösen und den Wert bei 90 lassen; "
        f"Ausnahme: {fehler!r}, schwellwert danach: {regel.schwellwert!r}."
    )

# Auch der Konstruktor geht durch den Setter
try:
    Alarmregel("CPU", 150)
    fehler = None
except ValueError as ausnahme:
    fehler = ausnahme
assert fehler is not None, "Alarmregel('CPU', 150) muss einen ValueError auslösen, weil __init__ über den Setter geht."

# Ein Attribut ohne Setter lässt sich nicht zuweisen
regel = Alarmregel("CPU", 90)
try:
    regel.beschreibung = "x"
    fehler = None
except AttributeError as ausnahme:
    fehler = ausnahme
assert fehler is not None and regel.beschreibung == "Alarm, wenn CPU über 90 %", (
    "regel.beschreibung = 'x' muss einen AttributeError auslösen, und beschreibung bleibt berechnet; "
    f"Ausnahme: {fehler!r}, beschreibung danach: {regel.beschreibung!r}."
)

# Ein Eintrag im __dict__ der Instanz verdeckt die Eigenschaft nicht
regel = Alarmregel("Festplatte", 70)
regel.__dict__["beschreibung"] = "verdeckt"
assert regel.beschreibung == "Alarm, wenn Festplatte über 70 %", (
    f"Mit einem Eintrag 'beschreibung' im __dict__ liefert regel.beschreibung {regel.beschreibung!r}, "
    "erwartet war der berechnete Text.\n"
    "Tipp: Ein Daten-Deskriptor braucht __set__, auch wenn es keinen Setter gibt."
)

# Zugriff über die Klasse liefert die Eigenschaft selbst
try:
    ueber_klasse = (Alarmregel.schwellwert, Alarmregel.beschreibung)
except AttributeError as fehler:
    ueber_klasse = (fehler, fehler)
assert isinstance(ueber_klasse[0], Eigenschaft) and isinstance(ueber_klasse[1], Eigenschaft), (
    f"Alarmregel.schwellwert und Alarmregel.beschreibung sollen das Eigenschaft-Objekt liefern; gefunden: {ueber_klasse!r}.\n"
    "Tipp: Ist objekt None, gibt __get__ self zurück."
)

# setter liefert eine neue Eigenschaft, die alte bleibt unverändert
alt = Eigenschaft(lesen)
neu = alt.setter(schreiben)
assert isinstance(neu, Eigenschaft) and neu is not alt, (
    f"alt.setter(schreiben) muss eine neue Eigenschaft zurückgeben; gefunden: {neu!r}.\n"
    "Tipp: Geben Sie nicht self zurück, sondern erzeugen Sie mit type(self)(…) ein neues Objekt."
)

# Die neue Eigenschaft hat beide Funktionen, die alte weiterhin keinen Setter
assert neu.fget is lesen and neu.fset is schreiben and alt.fset is None, (
    "Nach neu = alt.setter(schreiben) muss neu.fget das alte fget und neu.fset schreiben sein, "
    f"alt.fset muss None bleiben; gefunden: neu.fget={neu.fget!r}, neu.fset={neu.fset!r}, alt.fset={alt.fset!r}."
)

# schwellwert bleibt nach setter eine Eigenschaft, und pruefe vergleicht richtig
regel = Alarmregel("CPU", 90)
assert isinstance(Alarmregel.__dict__.get("schwellwert"), Eigenschaft) and (
    regel.pruefe(95),
    regel.pruefe(90),
    regel.pruefe(40),
) == (True, False, False), (
    f"regel.pruefe(95), pruefe(90), pruefe(40) ergeben {(regel.pruefe(95), regel.pruefe(90), regel.pruefe(40))!r}, "
    "erwartet war (True, False, False), und Alarmregel.__dict__['schwellwert'] muss eine Eigenschaft sein "
    f"(gefunden: {type(Alarmregel.__dict__.get('schwellwert')).__name__}).\n"
    "Tipp: Gibt setter nichts zurück, steht unter schwellwert None statt einer Eigenschaft."
)

# Viele zufällige Zuweisungen an mehrere Regeln: Wert, Beschreibung und pruefe stimmen mit einer Nachrechnung überein
zufall = Zufall(5002)
regeln = [Alarmregel("CPU", 50), Alarmregel("RAM", 50), Alarmregel("Disk", 50)]
untergrenzen = [0, 0, 0]
erwartet = [50, 50, 50]
fehlerfall = None
for versuch in range(1000):
    nummer = zufall.randrange(3)
    wert = zufall.choice([zufall.randint(-20, 120), 0, 50, 100, 49, 101])
    gueltig = untergrenzen[nummer] <= wert <= 100
    try:
        regeln[nummer].schwellwert = wert
        ausgeloest = False
    except ValueError:
        ausgeloest = True
    if gueltig:
        erwartet[nummer] = wert
    messwert = zufall.randint(0, 100)
    bekommen = (regeln[nummer].schwellwert, regeln[nummer].beschreibung, regeln[nummer].pruefe(messwert))
    soll = (erwartet[nummer], f"Alarm, wenn {regeln[nummer].metrik} über {erwartet[nummer]} %", messwert > erwartet[nummer])
    if ausgeloest == gueltig or bekommen != soll:
        fehlerfall = (
            f"Bei einer {type(regeln[nummer]).__name__} für {regeln[nummer].metrik}: schwellwert = {wert}: "
            f"erwartet {'kein' if gueltig else 'ein'} ValueError, bekommen {'ein' if ausgeloest else 'kein'} ValueError; "
            f"(schwellwert, beschreibung, pruefe({messwert})) erwartet {soll!r}, bekommen {bekommen!r}."
        )
        break
assert fehlerfall is None, fehlerfall


# Eine Unterklasse bekommt einen eigenen Setter, ohne die Oberklasse zu ändern
class StrengeRegel(Alarmregel):
    """Alarmregel, deren Schwellwert mindestens 50 % sein muss."""

    @Alarmregel.schwellwert.setter
    def schwellwert(self, wert):
        """Setzt den Schwellwert; nur 50 bis 100 Prozent sind erlaubt."""
        if not 50 <= wert <= 100:
            raise ValueError("Strenge Regeln brauchen mindestens 50 %.")
        self._schwellwert = wert


try:
    Alarmregel("CPU", 30)
    locker = None
except ValueError as ausnahme:
    locker = ausnahme
try:
    StrengeRegel("CPU", 30)
    streng = None
except ValueError as ausnahme:
    streng = ausnahme
assert locker is None and streng is not None and StrengeRegel("CPU", 60).schwellwert == 60, (
    "Mit @Alarmregel.schwellwert.setter in einer Unterklasse darf sich der Setter von Alarmregel nicht ändern: "
    f"Alarmregel('CPU', 30) löst {'keine Ausnahme' if locker is None else repr(locker)} aus, "
    f"StrengeRegel('CPU', 30) löst {'keine Ausnahme' if streng is None else repr(streng)} aus.\n"
    "Tipp: setter darf self.fset nicht überschreiben, sondern muss eine neue Eigenschaft zurückgeben."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "Alarm, wenn CPU über 90 %\nAlarm, wenn CPU über 75 % True"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
