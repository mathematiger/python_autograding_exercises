# Musterlösung, automatisch erzeugt aus lehrkraft/muster/2_026a_mactabelle.py - nicht von Hand ändern.
# Erst ansehen, wenn Ihre eigene Lösung besteht: python pruefe.py 2_026a_mactabelle

"""Aufgabe 2_026a – MAC-Tabelle                                  Stufe 2 ★★☆☆☆

Jede Netzwerkschnittstelle hat eine Hardware-Adresse, die MAC-Adresse,
etwa "3c:52:82:0a:11:f0"; meist ist sie ab Werk fest eingetragen. Ein
Switch merkt sich in seiner MAC-Tabelle, an welchem seiner Anschlüsse
(Ports, nummeriert ab 1) welches Gerät hängt, damit er Daten nur an
diesen Port schickt. Die Tabelle ist ein Dictionary von der MAC-Adresse
zur Portnummer. (Vereinfacht: Der Switch hat nur ein VLAN; echte Switches
führen die Tabelle je VLAN.) Ein Monitoring-Werkzeug fragt den Switch
regelmäßig ab, führt eine eigene Kopie dieser Tabelle und wertet sie
aus. Schreiben Sie vier Funktionen:

- `lernen(tabelle, gelernt)` übernimmt alle Einträge des Dictionarys
  gelernt (was der Switch seit der letzten Abfrage neu gelernt hat,
  ebenfalls MAC-Adresse → Port) in tabelle. Steht eine MAC-Adresse schon
  in tabelle, gilt der neue Port, denn das Gerät wurde umgesteckt.
  Benutzen Sie update.
- `macs_pro_port(tabelle)` gibt ein neues Dictionary zurück, das jedem
  Port die Liste seiner MAC-Adressen zuordnet, in der Reihenfolge, in der
  sie in tabelle stehen. Ports ohne Gerät kommen nicht vor. Benutzen Sie
  setdefault.
- `entferne_abgelaufene(tabelle, abgelaufen)` entfernt jede MAC-Adresse
  der Liste abgelaufen aus tabelle und gibt zurück, wie viele Einträge
  tatsächlich entfernt wurden. abgelaufen sind die Einträge, die der
  Switch inzwischen gelöscht hat, weil er länger als seine Aging Time
  (meist 300 Sekunden) nichts mehr von diesem Gerät empfangen hat.
  Adressen, die nicht (mehr) in tabelle stehen, werden übersprungen.
  Benutzen Sie pop mit einem Standardwert.
- `freie_ports(tabelle, anzahl_ports)` gibt die Liste der Ports von 1 bis
  anzahl_ports zurück, an denen kein Gerät hängt, aufsteigend sortiert.
  Benutzen Sie in mit tabelle.values().

lernen und entferne_abgelaufene verändern das übergebene Dictionary
tabelle selbst und lassen gelernt und abgelaufen unverändert; lernen gibt
nichts zurück. macs_pro_port und freie_ports lassen tabelle unverändert.
Im Beispiel
hängen an Port 5 zwei Geräte, etwa über einen kleinen Switch unter dem
Schreibtisch:

    tabelle = {"3c:52:82:0a:11:f0": 1, "00:1b:44:11:3a:b7": 5}
    lernen(tabelle, {"f4:8e:38:2c:90:01": 5, "3c:52:82:0a:11:f0": 2})
    tabelle   →  {"3c:52:82:0a:11:f0": 2, "00:1b:44:11:3a:b7": 5,
                  "f4:8e:38:2c:90:01": 5}
    macs_pro_port(tabelle)
              →  {2: ["3c:52:82:0a:11:f0"],
                  5: ["00:1b:44:11:3a:b7", "f4:8e:38:2c:90:01"]}
    entferne_abgelaufene(tabelle, ["00:1b:44:11:3a:b7", "aa:bb:cc:dd:ee:ff"])
              →  1
    tabelle   →  {"3c:52:82:0a:11:f0": 2, "f4:8e:38:2c:90:01": 5}
    freie_ports(tabelle, 8)  →  [1, 3, 4, 6, 7, 8]

Grenzen: tabelle und gelernt haben je 0 bis 100 000 Einträge. Eine
MAC-Adresse ist ein Text aus sechs zweistelligen Hexadezimalzahlen in
Kleinbuchstaben mit Doppelpunkten dazwischen, ein Port eine ganze Zahl
von 1 bis 48. abgelaufen ist eine Liste mit 0 bis 100 000 MAC-Adressen,
darunter auch solche, die nicht in tabelle stehen, und manche doppelt.
anzahl_ports ist eine ganze Zahl von 1 bis 48; alle Ports in tabelle
liegen zwischen 1 und anzahl_ports.
(So große Tabellen haben nur große Switches im Rechenzentrum; ein
Switch im Büro fasst meist einige Tausend Einträge.) Je nach Hersteller
sieht das Format der MAC-Adressen anders aus; hier ist es schon
vereinheitlicht.

Hintergrund: Wie get in Aufgabe 2_026 ersparen drei weitere Methoden
von Dictionaries Schleifen und das if mit in aus Aufgabe 2_025:

    d = {"a": 1}
    d.update({"a": 7, "b": 2})    # d ist {"a": 7, "b": 2}
    d.setdefault("c", [])         # legt d["c"] = [] an, liefert diese Liste
    d.setdefault("a", [])         # liefert 7, d bleibt, wie es ist
    d.pop("b")                    # liefert 2 und entfernt "b"
    d.pop("x", None)              # liefert None, kein KeyError

update übernimmt alle Einträge eines anderen Dictionarys und überschreibt
dabei vorhandene Schlüssel. Ein Dictionary behält die Reihenfolge, in
der die Schlüssel eingetragen wurden; update ändert bei einem
vorhandenen Schlüssel nur den Wert, nicht seine Stelle, und hängt neue
Schlüssel hinten an. setdefault(schluessel, standard) liefert den
Wert zum Schlüssel; fehlt er, trägt es vorher standard ein. Darum hängt
gruppen.setdefault(port, []).append(mac) die Adresse an die Liste des
Ports an und legt die Liste beim ersten Mal an. Mit get ginge das nicht:
fehlt der Port, liefert gruppen.get(port, []) eine neue leere Liste, die
nicht im Dictionary steht, und das append ginge verloren.
pop(schluessel) entfernt einen Eintrag und gibt seinen Wert zurück; ohne
zweites Argument gibt es bei einem fehlenden Schlüssel einen KeyError,
mit pop(schluessel, None) kommt stattdessen None zurück. Ob ein Wert None ist, prüft man mit
wert is None bzw. wert is not None.

Vorsicht: in prüft bei Dictionaries nur die Schlüssel, nicht die Werte.
2 in tabelle fragt, ob 2 eine MAC-Adresse ist (nein, nie); ob ein Gerät
an Port 2 hängt, fragt 2 in tabelle.values(). Für freie_ports heißt das:
Mit port not in tabelle wäre jeder Port frei. Wie bei Listen (Aufgabe
2_019) verändert eine Funktion, die tabelle mit update oder pop
verändert, das Dictionary des Aufrufers, denn beide Namen bezeichnen
dasselbe Objekt. tabelle = {…} in der Funktion dagegen legt nur ein
neues Dictionary unter dem lokalen Namen an, und der Aufrufer merkt
nichts davon.
"""


def lernen(tabelle, gelernt):
    """Übernimmt die Einträge aus gelernt in tabelle; neue Ports überschreiben alte."""
    tabelle.update(gelernt)


def macs_pro_port(tabelle):
    """Gibt ein neues Dictionary Port → Liste der MAC-Adressen an diesem Port zurück."""
    gruppen = {}
    for mac, port in tabelle.items():
        gruppen.setdefault(port, []).append(mac)
    return gruppen


def entferne_abgelaufene(tabelle, abgelaufen):
    """Entfernt die abgelaufenen MAC-Adressen aus tabelle und gibt zurück, wie viele es waren."""
    entfernt = 0
    for mac in abgelaufen:
        if tabelle.pop(mac, None) is not None:
            entfernt += 1
    return entfernt


def freie_ports(tabelle, anzahl_ports):
    """Gibt die aufsteigende Liste der Ports von 1 bis anzahl_ports ohne Gerät zurück."""
    frei = []
    for port in range(1, anzahl_ports + 1):
        if port not in tabelle.values():
            frei.append(port)
    return frei


tabelle = {"3c:52:82:0a:11:f0": 1, "00:1b:44:11:3a:b7": 5}
lernen(tabelle, {"f4:8e:38:2c:90:01": 5, "3c:52:82:0a:11:f0": 2})
print(tabelle)
print(macs_pro_port(tabelle))
print(entferne_abgelaufene(tabelle, ["00:1b:44:11:3a:b7", "aa:bb:cc:dd:ee:ff"]))
print(tabelle)
print(freie_ports(tabelle, 8))


# Idee: lernen ist ein einziger Aufruf tabelle.update(gelernt); update schreibt in das Dictionary des
# Aufrufers und überschreibt alte Ports. macs_pro_port läuft über tabelle.items() und hängt jede Adresse mit
# gruppen.setdefault(port, []).append(mac) an die Liste ihres Ports, die setdefault beim ersten Mal anlegt.
# entferne_abgelaufene ruft für jede Adresse tabelle.pop(mac, None) auf; kommt etwas anderes als None zurück,
# stand die Adresse noch in der Tabelle, und der Zähler steigt. None taugt als Marke, weil ein Port nie None
# ist; könnte None selbst ein Wert sein, prüft man vorher mit in. freie_ports geht die Ports 1 bis anzahl_ports
# durch und behält die, für die port not in tabelle.values() gilt; in tabelle allein sähe nur die MAC-Adressen.
#
# Anderer Weg: for mac, port in gelernt.items(): tabelle[mac] = port tut dasselbe wie update. Statt setdefault
# geht if port not in gruppen: gruppen[port] = [] vor dem append. Statt pop mit Standardwert geht
# if mac in tabelle: del tabelle[mac]; das sind jeweils zwei Zeilen statt einer. In freie_ports prüft
# belegt = set(tabelle.values()) einmal vorher und dann port not in belegt schneller, weil in bei einer Menge
# nicht alle Werte durchgeht (Aufgabe 2_028).
#
# Typische Fehler: tabelle = {**tabelle, **gelernt} oder tabelle = tabelle | gelernt in lernen (das ändert nur
# den lokalen Namen), gruppen.get(port, []).append(mac) (die Liste landet nie im Dictionary), pop(mac) ohne
# Standardwert (KeyError bei fehlenden Adressen) oder len(abgelaufen) zurückgeben (zählt auch fehlende und
# doppelte Adressen), in freie_ports port not in tabelle (dann ist jeder Port frei) oder range(1, anzahl_ports)
# (vergisst den letzten Port).
