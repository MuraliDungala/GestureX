from core.mode_manager import ModeManager

def main():
    manager = ModeManager()

    print("Initial Mode:", manager.get_mode())

    while True:
        cmd = input("Press n for next mode, q to quit: ")

        if cmd == "n":
            print("Switched to:", manager.next_mode())
        elif cmd == "q":
            break

if __name__ == "__main__":
    main()
