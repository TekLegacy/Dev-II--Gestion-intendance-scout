import argparse
import os

import GUI.gui as gui
import TUI.TUI as tui


def effacer_ecran() -> None:
    os.sys("cls" if os.name == "nt" else "clear")
    # Aide de l'IA afin de savoir comment gere le faite d'utiliser clear pout MACOS et cls pour windows


def main():
    parser = argparse.ArgumentParser(description="Gestionnaire de tournoi de tennis de table")

    group = parser.add_mutually_exclusive_group()
    group.add_argument("-t", "--tui", action="store_true", help="Lancer l'interface terminal (TUI)")
    group.add_argument("-g", "--gui", action="store_true", help="Lancer l'interface graphique (GUI)")

    args = parser.parse_args()

    # Default: GUI
    if args.tui:
        tui.lancement()
    else:
        gui.lancement()


def choix_interface() -> None:
    while True:
        print("Bienvenue dans le programme de gestion d'intendance pour les camps scouts !")
        print("Souhaitez-vous utiliser l'interface graphique (GUI) ou l'interface en ligne de commande (TUI) ?")
        choice = input("Entrez 'GUI' ou 'TUI' : ").strip().upper()

        if choice == "GUI":
            gui.lancement()
            break
        elif choice == "TUI":
            tui.lancement()
            break
        else:
            effacer_ecran
            print("Choix invalide. Veuillez entrer 'GUI' ou 'TUI'.")


if __name__ == "__main__":
    main()
