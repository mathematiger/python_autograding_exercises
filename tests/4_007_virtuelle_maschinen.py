# Automatisch erzeugt aus lehrkraft/muster/4_007_virtuelle_maschinen.py - nicht von Hand ändern.
# vorlage-hash: 8d45c883e939f33f
# text-hash: e092b24964efa5e0
# thema: klassen
# inhalt: `classmethod` als Konstruktor

# aus_zeile erzeugt eine VM mit den Werten aus der Zeile
vm = VM.aus_zeile("web01;4;8192")
assert isinstance(vm, VM) and (vm.name, vm.vcpus, vm.ram_mib) == ("web01", 4, 8192), (
    f'VM.aus_zeile("web01;4;8192") ergibt {vm!r}, erwartet war VM(\'web01\', 4, 8192).\n'
    "Tipp: Zerlegen Sie die Zeile mit split, wandeln Sie die Zahlen mit int um und geben Sie cls(...) zurück."
)

# Weitere Zeilen (nicht fest hinschreiben!)
for zeile, erwartet in [
    ("db02;8;32768", ("db02", 8, 32768)),
    ("mail;2;4096", ("mail", 2, 4096)),
    ("backup-03;1;1024", ("backup-03", 1, 1024)),
]:
    vm = VM.aus_zeile(zeile)
    assert isinstance(vm, VM) and (vm.name, vm.vcpus, vm.ram_mib) == erwartet, (
        f"VM.aus_zeile({zeile!r}) ergibt {vm!r}, erwartet war eine VM mit Name, vCPUs und Speicher {erwartet}."
    )

# Zahlen werden als int gespeichert, nicht als Text
try:
    vm = VM.aus_zeile("web01;4;8192")
    gespeichert = f"vcpus {vm.vcpus!r} und ram_mib {vm.ram_mib!r}"
    zahlen = type(vm.vcpus) is int and type(vm.ram_mib) is int
except TypeError as fehler:
    gespeichert = f"kam aus __init__ ein TypeError ({fehler})"
    zahlen = False
assert zahlen, (
    f"Nach VM.aus_zeile('web01;4;8192') {gespeichert}; erwartet waren Zahlen.\n"
    "Tipp: Wandeln Sie die Felder mit int(...) um."
)

# Leerzeichen um die Felder werden ignoriert
vm = VM.aus_zeile(" db02 ; 8 ; 32768")
assert (vm.name, vm.vcpus, vm.ram_mib) == ("db02", 8, 32768), (
    f'VM.aus_zeile(" db02 ; 8 ; 32768") ergibt {vm!r}, erwartet war VM(\'db02\', 8, 32768).\n'
    "Tipp: Entfernen Sie beim Namen die Leerzeichen mit strip()."
)

def ausgang(aufruf):
    """Ruft aufruf() auf und beschreibt das Ergebnis: (Ausnahme oder None, Text für die Meldung)."""
    try:
        vm = aufruf()
    except (ValueError, KeyError, IndexError) as ausnahme:
        return ausnahme, f"es kam {type(ausnahme).__name__}({ausnahme})"
    return None, f"es kam keine Ausnahme, sondern {vm!r}"


# Zu wenige Felder lösen ValueError aus
for zeile in ["web01;4", "web01"]:
    fehler, beschreibung = ausgang(lambda: VM.aus_zeile(zeile))
    assert isinstance(fehler, ValueError), (
        f"VM.aus_zeile({zeile!r}) muss einen ValueError auslösen; {beschreibung}.\n"
        "Tipp: Prüfen Sie mit len(...), ob split genau drei Felder geliefert hat."
    )

# Zu viele Felder lösen ValueError aus
fehler, beschreibung = ausgang(lambda: VM.aus_zeile("web01;4;8192;ssd"))
assert isinstance(fehler, ValueError), (
    f"VM.aus_zeile('web01;4;8192;ssd') muss einen ValueError auslösen; {beschreibung}.\n"
    "Tipp: Prüfen Sie mit len(...), ob split genau drei Felder geliefert hat, nicht nur mindestens drei."
)

# Die Prüfungen aus __init__ gelten auch für aus_zeile
try:
    vm = VM.aus_zeile("web01;0;8192")
    fehler = None
except ValueError as ausnahme:
    fehler = ausnahme
assert fehler is not None, (
    f"VM.aus_zeile('web01;0;8192') muss einen ValueError auslösen (0 vCPUs), ergab aber {vm!r}.\n"
    "Tipp: Erzeugen Sie das Objekt mit cls(...), dann prüft __init__ die Werte."
)

# aus_katalog nimmt die Werte aus dem KATALOG
for name, groesse, erwartet in [
    ("test07", "M", ("test07", 2, 4096)),
    ("klein", "S", ("klein", 1, 2048)),
    ("gross", "XL", ("gross", 8, 16384)),
]:
    vm = VM.aus_katalog(name, groesse)
    assert isinstance(vm, VM) and (vm.name, vm.vcpus, vm.ram_mib) == erwartet, (
        f"VM.aus_katalog({name!r}, {groesse!r}) ergibt {vm!r}, erwartet war eine VM mit {erwartet}.\n"
        "Tipp: cls.KATALOG[groesse] liefert das Paar (vcpus, ram_mib)."
    )

# Eine unbekannte Größe löst ValueError aus
fehler, beschreibung = ausgang(lambda: VM.aus_katalog("test07", "XXL"))
assert isinstance(fehler, ValueError), (
    f"VM.aus_katalog('test07', 'XXL') muss einen ValueError auslösen; {beschreibung}.\n"
    + (
        "Tipp: Ein unbekannter Schlüssel im Dictionary löst einen KeyError aus. Prüfen Sie vorher mit in."
        if isinstance(fehler, KeyError)
        else "Tipp: Prüfen Sie mit groesse in cls.KATALOG und lösen Sie sonst mit raise einen ValueError aus."
    )
)

# Auf einer Unterklasse entsteht ein Objekt der Unterklasse
vm = GpuVM.aus_zeile("ki01;16;65536")
assert type(vm) is GpuVM and (vm.name, vm.vcpus, vm.ram_mib) == ("ki01", 16, 65536), (
    f'GpuVM.aus_zeile("ki01;16;65536") ergibt {vm!r}, erwartet war GpuVM(\'ki01\', 16, 65536).\n'
    "Tipp: Schreiben Sie cls(...) statt VM(...)."
)

# Die Unterklasse benutzt ihren eigenen KATALOG
vm = GpuVM.aus_katalog("ki02", "M")
assert type(vm) is GpuVM and (vm.vcpus, vm.ram_mib) == (4, 16384), (
    f'GpuVM.aus_katalog("ki02", "M") ergibt {vm!r}, erwartet war GpuVM(\'ki02\', 4, 16384).\n'
    "Tipp: Schreiben Sie cls.KATALOG statt VM.KATALOG und cls(...) statt VM(...)."
)

# Größen, die es nur im Katalog der Oberklasse gibt, sind für die Unterklasse unbekannt
fehler, beschreibung = ausgang(lambda: GpuVM.aus_katalog("ki03", "S"))
assert isinstance(fehler, ValueError), (
    f"GpuVM.aus_katalog('ki03', 'S') muss einen ValueError auslösen, denn GpuVM.KATALOG kennt kein S; {beschreibung}.\n"
    + (
        "Tipp: Ein unbekannter Schlüssel im Dictionary löst einen KeyError aus. Prüfen Sie vorher mit in."
        if isinstance(fehler, KeyError)
        else "Tipp: Prüfen Sie die Größe in cls.KATALOG, nicht in VM.KATALOG."
    )
)

# Größte erlaubte Werte
vm = VM.aus_zeile("riesig;1024;4194304")
assert (vm.name, vm.vcpus, vm.ram_mib) == ("riesig", 1024, 4194304), (
    f'VM.aus_zeile("riesig;1024;4194304") ergibt {vm!r}, erwartet war VM(\'riesig\', 1024, 4194304).'
)

def zufaellige_zeilen():
    """Liefert 500 zufällige Tupel (klasse, name, werte, anzahl, zeile), bei jedem Aufruf dieselben."""
    zufall = Zufall(4006)
    faelle = []
    for versuch in range(500):
        klasse = zufall.choice([VM, GpuVM])
        name = "".join(zufall.choice("abcxyz019-") for _ in range(zufall.randint(1, 6)))
        werte = [name, str(zufall.randint(1, 1024)), str(zufall.randint(1, 4194304))]
        anzahl = zufall.choice([1, 2, 3, 3, 3, 4, 5])
        felder = (werte + ["ssd", "x"])[:anzahl]
        zeile = ";".join(" " * zufall.randint(0, 2) + feld + " " * zufall.randint(0, 2) for feld in felder)
        faelle.append((klasse, name, werte, anzahl, zeile))
    return faelle


def aus_zeile_ergebnis(klasse, zeile):
    """Ruft klasse.aus_zeile(zeile) auf und beschreibt das Ergebnis als (Klasse, Name, vCPUs, Speicher) oder Ausnahme."""
    try:
        vm = klasse.aus_zeile(zeile)
        return (type(vm).__name__, vm.name, vm.vcpus, vm.ram_mib)
    except ValueError:
        return "ValueError"
    except IndexError:
        return "IndexError"


# Viele zufällige Zeilen für VM, mit Leerzeichen und falscher Feldzahl
fehlerfall = None
for klasse, name, werte, anzahl, zeile in zufaellige_zeilen():
    if klasse is not VM:
        continue
    bekommen = aus_zeile_ergebnis(klasse, zeile)
    erwartet = (klasse.__name__, name, int(werte[1]), int(werte[2])) if anzahl == 3 else "ValueError"
    if bekommen != erwartet:
        fehlerfall = f"{klasse.__name__}.aus_zeile({zeile!r}) ergibt {bekommen!r}, erwartet war {erwartet!r} (Klasse, Name, vCPUs, Speicher)."
        break
assert fehlerfall is None, fehlerfall

# Viele zufällige Zeilen für VM und GpuVM, mit Leerzeichen und falscher Feldzahl
fehlerfall = None
for klasse, name, werte, anzahl, zeile in zufaellige_zeilen():
    bekommen = aus_zeile_ergebnis(klasse, zeile)
    erwartet = (klasse.__name__, name, int(werte[1]), int(werte[2])) if anzahl == 3 else "ValueError"
    if bekommen != erwartet:
        fehlerfall = f"{klasse.__name__}.aus_zeile({zeile!r}) ergibt {bekommen!r}, erwartet war {erwartet!r} (Klasse, Name, vCPUs, Speicher)."
        break
assert fehlerfall is None, fehlerfall

def zufaellige_bestellungen():
    """Liefert 300 zufällige Paare (klasse, groesse), bei jedem Aufruf dieselben."""
    zufall = Zufall(40062)
    bestellungen = []
    for versuch in range(300):
        klasse = zufall.choice([VM, GpuVM])
        bestellungen.append((klasse, zufall.choice(["S", "M", "L", "XL", "XXL", "m", ""])))
    return bestellungen


# Viele zufällige Katalog-Bestellungen für VM, auch mit unbekannten Größen
fehlerfall = None
for klasse, groesse in zufaellige_bestellungen():
    if klasse is not VM:
        continue
    try:
        vm = klasse.aus_katalog("vm", groesse)
        bekommen = (type(vm).__name__, vm.vcpus, vm.ram_mib)
    except ValueError:
        bekommen = "ValueError"
    except KeyError:
        bekommen = "KeyError"
    erwartet = (klasse.__name__, *klasse.KATALOG[groesse]) if groesse in klasse.KATALOG else "ValueError"
    if bekommen != erwartet:
        fehlerfall = f"{klasse.__name__}.aus_katalog('vm', {groesse!r}) ergibt {bekommen!r}, erwartet war {erwartet!r} (Klasse, vCPUs, Speicher)."
        break
assert fehlerfall is None, fehlerfall

# Viele zufällige Katalog-Bestellungen für VM und GpuVM, auch mit unbekannten Größen
fehlerfall = None
for klasse, groesse in zufaellige_bestellungen():
    try:
        vm = klasse.aus_katalog("vm", groesse)
        bekommen = (type(vm).__name__, vm.vcpus, vm.ram_mib)
    except ValueError:
        bekommen = "ValueError"
    except KeyError:
        bekommen = "KeyError"
    erwartet = (klasse.__name__, *klasse.KATALOG[groesse]) if groesse in klasse.KATALOG else "ValueError"
    if bekommen != erwartet:
        fehlerfall = f"{klasse.__name__}.aus_katalog('vm', {groesse!r}) ergibt {bekommen!r}, erwartet war {erwartet!r} (Klasse, vCPUs, Speicher)."
        break
assert fehlerfall is None, fehlerfall

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "VM('web01', 4, 8192)\nVM('test07', 2, 4096)\nGpuVM('ki01', 16, 65536)"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
