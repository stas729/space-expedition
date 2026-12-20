from expedition import Expedition
from ships import create_ship


def main() -> None:
    name = input("Enter spaceship name: ").strip() or "Enterprise"
    print("Select spaceship:\n1. Scout\n2. CargoShip\n3. ResearchShip")
    ship_choice = input("Choice: ").strip()
    ship = create_ship(ship_choice, name)
    print(f"{ship.__class__.__name__} {ship.name} created!")
    print(ship)

    expedition = Expedition(ship)

    while True:
        print("\n===================================")
        print("         SPACE EXPEDITION")
        print("===================================")
        print("1. Travel to a new planet")
        print("2. Explore current planet")
        print("3. Show spaceship status")
        print("4. Show cargo hold")
        print("5. Use resource")
        print("6. Use special ability")
        print("7. Show expedition statistics")
        print("0. Finish expedition")
        action = input("Select action: ").strip()

        if action == "1":
            expedition.travel()
        elif action == "2":
            expedition.explore_planet()
            if not ship.is_operational():
                print("Ship HP reached 0. Expedition ended automatically.")
                break
        elif action == "3":
            print(ship)
        elif action == "4":
            ship.cargo_hold.show_resources()
        elif action == "5":
            expedition.use_resource()
        elif action == "6":
            expedition.use_special()
        elif action == "7":
            expedition.show_statistics()
        elif action == "0":
            break
        else:
            print("Invalid menu option.")
            continue

    expedition.show_statistics()


if __name__ == "__main__":
    main()