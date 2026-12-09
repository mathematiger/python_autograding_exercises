# Musterlösung, automatisch erzeugt aus lehrkraft/muster/1_030a_hostliste.py - nicht von Hand ändern.
# Erst ansehen, wenn Ihre eigene Lösung besteht: python pruefe.py 1_030a_hostliste

"""Aufgabe 1_030a – Hostliste                                    Stufe 1 ★☆☆☆☆

Ein Monitoring-Server schickt der Reihe nach jedem Gerät mit IP-Adresse
(Host) im Firmennetz einen Ping und prüft, ob es antwortet. Welche Hosts
er prüft, steht in einer Liste. Am Morgen ändert die
Netzwerkadministratorin die Liste in drei Schritten: Ein Host ist
ausgefallen und wird zur Reparatur abgebaut; damit er bis dahin keine
Fehlalarme auslöst, nimmt sie ihn vorübergehend aus der Liste und meldet
die Störung an den Support. Dann kommen einige neue Hosts hinten dazu.
Zum Schluss setzt sie einen Host, der dringend geprüft werden muss, ganz
an den Anfang. Das Programm fragt nach der Liste der Hosts (durch Kommas
getrennt), nach der Nummer des ausgefallenen Hosts (gezählt ab 1), nach
den neuen Hosts (durch Kommas getrennt) und nach dem dringenden Host.
Ergänzen Sie drei Zeilen, in dieser Reihenfolge:

1. Nehmen Sie den ausgefallenen Host mit pop aus der Liste hosts und
   speichern Sie ihn in der Variablen ausgefallen. Die Nummer bezieht
   sich auf die Liste, wie sie eingegeben wurde: Host Nummer 1 steht an
   der Stelle 0 (wie in Aufgabe 1_027).
2. Hängen Sie alle neuen Hosts aus der Liste neue mit extend hinten an.
3. Fügen Sie den dringenden Host mit insert ganz vorn ein.

Mit diesen Eingaben

    Hosts:    srv-web01,srv-db01,sw-etage2,ap-foyer
    Nummer:   2
    Neue:     nas-backup,drucker-3og
    Dringend: fw-zentrale

gibt das Programm aus:

    Störung gemeldet: srv-db01
    Überwacht werden 6 Hosts:
    - fw-zentrale
    - srv-web01
    - sw-etage2
    - ap-foyer
    - nas-backup
    - drucker-3og

Grenzen: Die Liste hat 1 bis 20 Hosts, es gibt 1 bis 10 neue Hosts.
Alle Namen (auch der des dringenden Hosts) sind verschieden, nicht leer
und ohne Komma. Die Nummer ist eine ganze Zahl von 1 bis zur Anzahl der
Hosts in der Liste.

Hintergrund: Wie append (Aufgabe 1_029) und remove (Aufgabe 1_030)
verändern drei weitere Methoden die Liste selbst:

    zahlen = [1, 2]
    zahlen.extend([3, 4])     # zahlen ist [1, 2, 3, 4]
    zahlen.insert(0, 9)       # zahlen ist [9, 1, 2, 3, 4]
    x = zahlen.pop(1)         # x ist 1, zahlen ist [9, 2, 3, 4]

extend hängt alle Elemente einer anderen Liste einzeln hinten an;
append hinge die ganze Liste als ein einziges Element an. insert(index,
wert) fügt wert an der Stelle index ein, alles dahinter rutscht eine
Stelle nach hinten. pop(index) nimmt das Element an der Stelle index
heraus und gibt es zurück, sodass man es speichern kann; pop() ohne
Index nimmt das letzte.
"""

hosts = input("Überwachte Hosts, durch Kommas getrennt: ").split(",")
nummer = int(input("Nummer des ausgefallenen Hosts: "))
neue = input("Neue Hosts, durch Kommas getrennt: ").split(",")
dringend = input("Dringend zu prüfender Host: ")

ausgefallen = hosts.pop(nummer - 1)
hosts.extend(neue)
hosts.insert(0, dringend)

print(f"Störung gemeldet: {ausgefallen}")
print(f"Überwacht werden {len(hosts)} Hosts:")
for host in hosts:
    print(f"- {host}")


# Idee: hosts.pop(nummer - 1) nimmt den Host an der Stelle nummer - 1 heraus (die Nummer zählt ab 1, die
# Liste ab 0) und gibt ihn zurück; ausgefallen = … merkt ihn sich für die Störungsmeldung. Danach hängt
# hosts.extend(neue) die neuen Hosts einzeln hinten an, und hosts.insert(0, dringend) setzt den dringenden
# Host an die Stelle 0, alle anderen rutschen nach hinten.
# Anderer Weg: Mit Slices und + geht es auch: hosts = [dringend] + hosts[:nummer - 1] + hosts[nummer:] + neue,
# vorher ausgefallen = hosts[nummer - 1]. Das baut aber jedes Mal eine neue Liste, statt die vorhandene zu
# ändern, und ist schwerer zu lesen. extend darf auch vor pop stehen, insert muss nach pop kommen.
# Typische Fehler: hosts.append(neue) statt extend (dann steht die ganze Liste als ein Element darin),
# hosts.pop(nummer) (der Host dahinter fällt heraus; fällt der letzte aus, gibt es einen IndexError), insert vor pop (dann zeigt
# die Nummer auf den Host davor), insert(dringend, 0) (zuerst kommt die Stelle) oder
# ausgefallen = hosts[nummer - 1] ohne pop (dann bleibt der Host in der Liste).
