from dataclasses import dataclass
from enum import Enum


@dataclass
class Geschenk:
    name: str


class Zustand(Enum):
    BEREIT = "bereit"
    AUSGABE = "Ausgabe läuft"
    LEER = "leer"


class Weihnachtsautomat:
    def __init__(self):
        self.geschenke = [Geschenk("Schokolade") for _ in range(3)]
        self.zustand = Zustand.BEREIT

    def ausgeben(self) -> Geschenk | None:
        if self.zustand == Zustand.LEER:
            return None

        self.zustand = Zustand.AUSGABE
        geschenk = self.geschenke.pop()
        if self.geschenke:
            self.zustand = Zustand.BEREIT
        else:
            self.zustand = Zustand.LEER
        return geschenk

    def nachfuellen(self) -> bool:
        if self.zustand != Zustand.LEER:
            return False

        self.geschenke = [Geschenk("Schokolade") for _ in range(3)]
        self.zustand = Zustand.BEREIT
        return True


def main():
    automat = Weihnachtsautomat()
    print("Weihnachtsautomat")
    while True:
        print(f"Status: {automat.zustand.value} | Vorrat: {len(automat.geschenke)}")
        wahl = input("[1] Geschenk holen | [2] Geschenke nachfüllen | [0] Ende > ").strip()
        if wahl == "0":
            break
        elif wahl == "1":
            geschenk = automat.ausgeben()
            if geschenk is None:
                print("Leider leer!")
            else:
                print(f"Frohe Weihnachten! Dein Geschenk: {geschenk.name}")
        elif wahl == "2":
            if automat.nachfuellen():
                print("Automat wurde nachgefüllt.")
            else:
                print("Nachfüllen nicht möglich: Der Automat ist noch nicht leer.")
        else:
            print("Ungültige Eingabe.")


if __name__ == "__main__":
    main()

# Issue 1: Wir haben eine Methode gemacht nachfuellen()
#          Wenn Atomat nicht Leer ist, dann werden wieder 3 Schokoladen in den Automaten gepackt und er bekommt den Zustand Bereit das man ihn wieder benutzen kann.