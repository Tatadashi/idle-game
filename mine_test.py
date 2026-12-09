from systems.clock import GameClock
from resources.mining import MiningOperation


def display_status(mine):
    status = mine.get_status()

    print("\n========== MINING STATUS ==========")
    print(f"Resource:         {status['resource']}")
    print(f"Active:           {status['active']}")
    print(f"Generation Rate:  {status['generation_rate']} units/sec")
    print(f"Accumulated:      {status['accumulated']:.2f}")
    print("===================================")


def main():
    # isntantiate a GameClock and MiningOperations instances
    clock = GameClock()

    copper_mine = MiningOperation("copper", 2, clock)
    iron_mine = MiningOperation("Iron", 1, clock)
    gold_mine = MiningOperation("Gold", 0.5, clock)

    copper_mine.start()
    iron_mine.start()
    gold_mine.start()

    # advance the clock by ten seconds and print out the status of the mines
    clock.advance(10)

    print("Mines after 10 seconds:")
    print(copper_mine.get_status())
    print(iron_mine.get_status())
    print(gold_mine.get_status())

    # advance the clock by ten minutes and print out the status of the mines
    clock.advance(60 * 10)

    print("\nMines after ten minutes:")
    print(copper_mine.get_status())
    print(iron_mine.get_status())
    print(gold_mine.get_status())

    # advance the clock by an hour and print out the status of the mines
    clock.advance(60 * 60)

    print("\nMines after an hour:")
    print(copper_mine.get_status())
    print(iron_mine.get_status())
    print(gold_mine.get_status())

    # print current in game time lapsed
    print("\nTime lapse so far:", clock.now())

    # print the current speed for the clock
    print("Clock Speed: ", clock.get_speed())

    # Initialize game clock
    clock2 = GameClock()

    # Initialize mining operations
    copper_mine2 = MiningOperation("Copper", 2, clock2)
    iron_mine2 = MiningOperation("Iron", 1, clock2)
    gold_mine2 = MiningOperation("Gold", 0.5, clock2)

    # Store mines for easier selection
    mines = {"1": copper_mine2, "2": iron_mine2, "3": gold_mine2}

    selected_mine = copper_mine2

    while True:

        print("\n   THE FINAL SHOWDOWN   ")
        print("Selected Mine:", selected_mine.resource_name)
        print("Clock Speed:", clock2.get_speed(), "x")
        print("--------------------------------------")
        print("1. Select Mining Operation")
        print("2. Start Mining")
        print("3. Stop Mining")
        print("4. Advance Time")
        print("5. Change Clock Speed")
        print("6. Pause Clock")
        print("7. Resume Clock")
        print("8. Display Mining Status")
        print("9. Collect Resources")
        print("0. Exit")

        choice = input("Select an option: ")

        # Select mining operation
        if choice == "1":

            print("\n1. Copper")
            print("2. Iron")
            print("3. Gold")

            selection = input("Select mine: ")

            if selection in mines:
                selected_mine = mines[selection]
            else:
                print("Invalid selection.")

        # Start mining
        elif choice == "2":
            selected_mine.start()
            print("Mining started!")

        # Stop mining
        elif choice == "3":
            selected_mine.stop()
            print("Mining stopped!")

        # Advance simulated time
        elif choice == "4":

            print("\n1. 10 Seconds")
            print("2. 1 Minute")
            print("3. 5 Minutes")
            print("4. 1 Hour")
            print("5. 8 Hours")
            print("6. 24 Hours")
            print("7. Custom")

            interval = input("Select time interval: ")

            intervals = {
                "1": 10,
                "2": 60,
                "3": 300,
                "4": 3600,
                "5": 28800,
                "6": 86400,
            }

            if interval in intervals:
                seconds = intervals[interval]

            elif interval == "7":
                try:
                    seconds = float(input("Enter seconds to advance: "))
                except ValueError:
                    print("Invalid time.")
                    continue

            else:
                print("Invalid selection.")
                continue

            clock2.advance(seconds)
            print(f"Advanced {seconds} game seconds.")

        # Change clock2 speed
        elif choice == "5":

            try:
                speed = float(input("Enter clock multiplier (e.g. 60): "))

                clock2.set_speed(speed)
                print(f"Clock speed set to {speed}x.")

            except ValueError:
                print("Invalid speed.")

        # Pause clock2
        elif choice == "6":
            clock2.pause()
            print("Clock paused.")

        # Resume clock2
        elif choice == "7":
            clock2.resume()
            print("Clock resumed.")

        # Display mining status
        elif choice == "8":
            display_status(selected_mine)

        # Collect resources
        elif choice == "9":
            amount = selected_mine.collect()
            print(f"Collected {amount:.2f} {selected_mine.resource_name}.")

        # Exit
        elif choice == "0":
            print("Exiting game tester...")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
