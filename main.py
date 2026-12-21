import argparse
import os

import GUI.gui as gui
import TUI.TUI as tui
import os


def effacer_ecran() -> None:
    os.system("cls" if os.name == "nt" else "clear")
    # Aide de l'IA afin de savoir comment gere le faite d'utiliser clear pout MACOS et cls pour windows


def main():
    parser = argparse.ArgumentParser(description="Lancer l'application avec l'interface souhaitée (TUI ou GUI)")

    group = parser.add_mutually_exclusive_group()
    group.add_argument("-t", "--tui","--TUI", action="store_true", help="Lancer l'interface terminal (TUI)")
    group.add_argument("-g", "--gui", "--GUI", action="store_true", help="Lancer l'interface graphique (GUI)")

    args = parser.parse_args()

    if args.tui:
        effacer_ecran()
        tui.lancement()
    else:
        gui.lancement()


if __name__ == "__main__":
    main()