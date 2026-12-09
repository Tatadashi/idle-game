from helpers import get_table_data, format_cost, get_owned_gear
from game_data import (
    DEFAULT_INVENTORY,
    DEFAULT_GEAR,
    RECIPES,
    GEAR_STATS,
    ENEMIES,
)
import PySimpleGUI as sg
from systems.clock import GameClock
from resources.mining import MiningOperation
import random
from systems.combat_history import CombatHistory


def update_recent_combat(window, combat_history):
    """refreshes the 3 most recent combat events"""
    events = combat_history.get_recent_events(3)

    if events:
        history_text = "\n".join(events)
    else:
        history_text = "No combat events yet."

    window["-RECENT-COMBAT-"].update(history_text)


def show_combat_history(combat_history):
    """Separate Window for full combat history"""
    events = combat_history.get_history()

    if events:
        history_text = "\n".join(events)
    else:
        history_text = "No combat events recorded yet."

    layout = [
        [
            sg.Text(
                "Combat History",
                font=("Any", 14, "bold"),
                text_color="#FFD700",
            )
        ],
        [
            sg.Multiline(
                default_text=history_text,
                size=(55, 20),
                disabled=True,
                autoscroll=False,
                key="-FULL-HISTORY-",
            )
        ],
        [sg.Button("Close")],
    ]

    history_window = sg.Window(
        "Full Combat History",
        layout,
        modal=True,
    )

    while True:
        event, values = history_window.read()

        if event in (sg.WIN_CLOSED, "Close"):
            break

    history_window.close()


def main():
    clock = GameClock()
    combat_history = CombatHistory()

    mines = {
        "Copper": MiningOperation("Copper", 2, clock),
        "Iron": MiningOperation("Iron", 1, clock),
        "Gold": MiningOperation("Gold", 0.5, clock),
    }

    active_mine = None

    # initial game state
    state = {
        "player_hp": 30,
        "player_max_hp": 30,
        "enemy_name": "Cave Slime",  # weakest/default enemy
        "enemy_hp": ENEMIES["Cave Slime"]["hp"],
        "enemy_max_hp": ENEMIES["Cave Slime"]["hp"],
        "in_combat": False,
        "equipped_weapon": DEFAULT_GEAR["weapon"],
        "equipped_head": DEFAULT_GEAR["head"],
        "equipped_chest": DEFAULT_GEAR["chest"],
        "equipped_leg": DEFAULT_GEAR["leg"],
        "weapon_bonus": 0,
        "armor_bonus": 0,  # sum of head, chest, leg
        "inventory": DEFAULT_INVENTORY.copy(),
    }

    # frames (like mini menu, all dropdowns read only)
    inventory_frame = sg.Frame(
        "Inventory",
        [
            [
                sg.Table(
                    values=get_table_data(state["inventory"]),
                    headings=["Item", "Qty"],
                    col_widths=[18, 6],
                    auto_size_columns=False,
                    justification="left",
                    num_rows=8,  # Shows 8 rows at a time, scroll for more
                    key="-INV-TABLE-",
                )
            ]
        ],
        vertical_alignment="top",
    )

    regular_enemies = [name for name in ENEMIES if name != "Final Boss"]
    combat_frame = sg.Frame(
        "Combat",
        [
            [
                sg.Text("Target:"),
                sg.Combo(
                    values=list(regular_enemies),
                    default_value=state["enemy_name"],
                    readonly=True,
                    enable_events=True,
                    size=(14, 1),
                    key="-ENEMY-SELECT-",
                ),
                sg.Button("Start Battle", key="-COMBAT-TOGGLE-", size=(11, 1)),
            ],
            [
                sg.Text(
                    f"You: {state['player_hp']}/{state['player_max_hp']} HP",
                    key="-PLAYER-HP-",
                    size=(24, 1),
                )
            ],
            [
                sg.Text(
                    f"{state['enemy_name']}: {state['enemy_hp']}/{state['enemy_max_hp']} HP",
                    key="-ENEMY-HP-",
                    size=(26, 1),
                )
            ],
            [
                sg.Text(
                    "Click Start Battle to fight!",
                    key="-COMBAT-LOG-",
                    size=(30, 3),
                    text_color="#FF9999",
                )
            ],
        ],
        vertical_alignment="top",
        expand_x=True,
    )

    recent_combat_frame = sg.Frame(
        "Recent Combat Events",
        [
            [
                sg.Multiline(
                    default_text="No combat events yet.",
                    size=(38, 5),
                    disabled=True,
                    autoscroll=False,
                    key="-RECENT-COMBAT-",
                )
            ],
            [
                sg.Button(
                    "View Full Combat History",
                    key="-VIEW-HISTORY-",
                )
            ],
        ],
        vertical_alignment="top",
        expand_x=True,
    )

    first_recipe = list(RECIPES.keys())[0]  # default recipe shown
    crafting_frame = sg.Frame(
        "Crafting",
        [
            [
                sg.Combo(
                    values=list(RECIPES.keys()),
                    default_value=first_recipe,
                    readonly=True,
                    enable_events=True,
                    size=(15, 1),
                    key="-RECIPE-SELECT-",
                ),
                sg.Button("Craft", key="-CRAFT-", size=(8, 1)),
            ],
            [
                sg.Text(
                    format_cost(first_recipe), key="-RECIPE-COST-", size=(26, 3)
                )
            ],
        ],
        vertical_alignment="top",
    )

    equip_rows = []
    for slot, default_item in DEFAULT_GEAR.items():
        stat_label = "Dmg" if slot == "weapon" else "Def"
        equip_rows.append(
            [
                sg.Text(f"{slot.capitalize()}:", size=(7, 1)),
                sg.Combo(
                    values=get_owned_gear(state["inventory"], slot),
                    default_value=default_item,
                    readonly=True,
                    enable_events=True,
                    size=(14, 1),
                    key=f"-EQUIP-{slot.upper()}-",
                ),
                sg.Text(
                    f"+0 {stat_label}",
                    size=(7, 1),
                    key=f"-STAT-{slot.upper()}-",
                ),  # hardcoded initial 0 stats
            ]
        )
    equip_frame = sg.Frame(
        "Equipped Gear", equip_rows, vertical_alignment="top", expand_x=True
    )

    # app layout
    layout = [
        [
            sg.Text(
                "Welcome to Final Showdown!",
                font=("Any", 12, "bold"),
                text_color="#FFD700",
                justification="c",
                expand_x=True,
                pad=(0, (0, 80)),  # (horizontal, (top, bot))
                key="-STATUS-",
            ),
            sg.Button(
                "Quit",
                key="-QUIT-",  # <-- added comma here
                button_color=(
                    sg.theme_button_color()[1],
                    sg.theme_button_color()[0],
                ),
                focus=True,
                pad=(0, (0, 120)),
            ),
        ],
        [
            sg.Text("Mine"),
            sg.Combo(
                values=("Copper", "Iron", "Gold"),
                default_value="Copper",
                readonly=True,
                size=(9, 1),
                key="-ORE-",
            ),
            sg.Button("Start Mining", key="-MINING-"),
        ],
        [inventory_frame, combat_frame],
        [crafting_frame, equip_frame],
        [recent_combat_frame],
        # not added
        # [
        #     sg.Push(),
        #     sg.Button(
        #         "Final Showdown",
        #         key="-FINAL-BOSS-",
        #         font=("Any", 10, "bold"),
        #         button_color=("#FFFFFF", "#8B0000"),
        #         pad=(0, (100, 0)),
        #     ),
        #     sg.Push(),
        # ],
    ]

    # fix to rendering bug with padding i think
    window = sg.Window(
        "Final Showdown", layout, margins=(80, 50), finalize=True
    )
    window.normal()
    window.move(400, 200)
    window.bring_to_front()

    last_recovery_time = clock.now()
    last_combat_time = clock.now()

    # game running
    while True:
        event, values = window.read(timeout=100)
        if event in (sg.WIN_CLOSED, "-QUIT-"):
            break

        current_time = clock.now()

        # regen 3 hp every 5 sec
        if current_time - last_recovery_time >= 5.0:
            last_recovery_time = current_time

            # regen only out of combat
            if (
                not state["in_combat"]
                and state["player_hp"] < state["player_max_hp"]
            ):
                state["player_hp"] = min(
                    state["player_max_hp"], state["player_hp"] + 3
                )
                window["-PLAYER-HP-"].update(
                    f"You: {state['player_hp']}/{state['player_max_hp']} HP"
                )

        # combat every 1 sec
        if state["in_combat"] and (current_time - last_combat_time >= 1.0):
            last_combat_time = current_time
            enemy = state["enemy_name"]

            # dmg is base 3-6 + wep bonus
            dmg_dealt = random.randint(3, 6) + state["weapon_bonus"]
            state["enemy_hp"] = max(0, state["enemy_hp"] - dmg_dealt)

            # Record player attack in combat history
            combat_history.add_event(
                f"You dealt {dmg_dealt} damage to {enemy}."
            )
            update_recent_combat(window, combat_history)

            # loot one of drops from enemy drop table
            if state["enemy_hp"] == 0:
                loot = random.choice(ENEMIES[enemy]["loot"])
                state["inventory"][loot] = state["inventory"].get(loot, 0) + 1
                combat_history.add_event(f"Defeated {enemy}! Received {loot}!")
                update_recent_combat(window, combat_history)
                window["-INV-TABLE-"].update(
                    values=get_table_data(state["inventory"])
                )

                state["enemy_hp"] = state["enemy_max_hp"]
                window["-COMBAT-LOG-"].update(
                    f"Defeated {enemy}! Got {loot}.\nNext {enemy} appears!"
                )
                window["-STATUS-"].update(
                    f"Defeated {enemy}! (+1 {loot})", text_color="#7CFC00"
                )
            else:
                # enemy dmg range from min attack-max attack - armor bonus (min do 1 dmg)
                min_dmg, max_dmg = ENEMIES[enemy]["dmg"]
                dmg_taken = max(
                    1, random.randint(min_dmg, max_dmg) - state["armor_bonus"]
                )
                state["player_hp"] = max(0, state["player_hp"] - dmg_taken)

                # Record enemy attack
                combat_history.add_event(
                    f"{enemy} dealt {dmg_taken} damage to you."
                )
                update_recent_combat(window, combat_history)

                # stop combat when player runs out of hp
                if state["player_hp"] == 0:
                    state["in_combat"] = False
                    state["enemy_hp"] = state["enemy_max_hp"]
                    combat_history.add_event(
                        f"You fainted in battle!\nResting to recover HP..."
                    )
                    update_recent_combat(window, combat_history)
                    window["-COMBAT-TOGGLE-"].update("Start Battle")
                    window["-COMBAT-LOG-"].update(
                        "You fainted! Battle stopped.\nResting to recover HP..."
                    )
                    window["-STATUS-"].update(
                        "You fainted in battle!", text_color="#FFB86C"
                    )
                else:
                    window["-COMBAT-LOG-"].update(
                        f"You hit for {dmg_dealt} dmg!\n{enemy} hits you for {dmg_taken}."
                    )

            window["-PLAYER-HP-"].update(
                f"You: {state['player_hp']}/{state['player_max_hp']} HP"
            )
            window["-ENEMY-HP-"].update(
                f"{enemy}: {state['enemy_hp']}/{state['enemy_max_hp']} HP"
            )

        # basically updates whether player is in combat and shows status msg
        if event == "-COMBAT-TOGGLE-":
            if not state["in_combat"]:
                if state["player_hp"] > 0:
                    state["in_combat"] = True
                    last_combat_time = current_time
                    combat_history.add_event(f"Engaged {state['enemy_name']}!")
                    update_recent_combat(window, combat_history)
                    window["-COMBAT-TOGGLE-"].update("Stop Battle")
                    window["-COMBAT-LOG-"].update(
                        f"Engaged {state['enemy_name']}!"
                    )
                    window["-STATUS-"].update(
                        f"Fighting {state['enemy_name']}!", text_color="#FFD700"
                    )
                else:
                    window["-COMBAT-LOG-"].update(
                        "Recover some HP before fighting!"
                    )
                    window["-STATUS-"].update(
                        "Too weak to fight!", text_color="#FFB86C"
                    )
            else:
                state["in_combat"] = False
                combat_history.add_event("Retreated from battle.")
                update_recent_combat(window, combat_history)
                window["-COMBAT-TOGGLE-"].update("Start Battle")
                window["-COMBAT-LOG-"].update("Retreated from battle.")
                window["-STATUS-"].update(
                    "Retreated from battle.", text_color="#FFD700"
                )
        # show full combat history if chosen
        if event == "-VIEW-HISTORY-":
            show_combat_history(combat_history)

        # selecting enemy from dropdown, updates text to show correct hp
        if event == "-ENEMY-SELECT-":
            new_enemy = values["-ENEMY-SELECT-"]
            state["enemy_name"] = new_enemy
            state["enemy_max_hp"] = ENEMIES[new_enemy]["hp"]
            state["enemy_hp"] = state["enemy_max_hp"]
            window["-ENEMY-HP-"].update(
                f"{new_enemy}: {state['enemy_hp']}/{state['enemy_max_hp']} HP"
            )
            if state["in_combat"]:
                combat_history.add_event(f"Switched target to {new_enemy}!")
                update_recent_combat(window, combat_history)
                window["-COMBAT-LOG-"].update(
                    f"Switched target to {new_enemy}!"
                )
                window["-STATUS-"].update(
                    f"Fighting {new_enemy}!", text_color="#FFD700"
                )

        # mining
        if active_mine is not None:
            # stop mining manually
            if event == "-MINING-":
                active_mine.stop()

            # collect generated resources
            amount = active_mine.collect(whole=True)

            if amount > 0:
                ore = active_mine.resource_name
                state["inventory"][ore] = (
                    state["inventory"].get(ore, 0) + amount
                )

                window["-INV-TABLE-"].update(
                    values=get_table_data(state["inventory"])
                )

            if not active_mine.is_active:
                active_mine = None
                window["-MINING-"].update("Start Mining")
                window["-ORE-"].update(disabled=False)

        # start mining
        elif event == "-MINING-":
            active_mine = mines[values["-ORE-"]]
            active_mine.start()

            window["-MINING-"].update("Stop Mining")
            window["-ORE-"].update(disabled=True)

        # update recipe cost when changing dropdown
        if event == "-RECIPE-SELECT-":
            recipe = values["-RECIPE-SELECT-"]
            window["-RECIPE-COST-"].update(format_cost(recipe))

        # 7. Craft Item
        if event == "-CRAFT-":
            recipe = values["-RECIPE-SELECT-"]
            cost = RECIPES[recipe]["cost"]
            if all(
                state["inventory"].get(mat, 0) >= qty
                for mat, qty in cost.items()
            ):
                for mat, qty in cost.items():
                    state["inventory"][mat] -= qty
                state["inventory"][recipe] = (
                    state["inventory"].get(recipe, 0) + 1
                )
                window["-INV-TABLE-"].update(
                    values=get_table_data(state["inventory"])
                )

                # Refresh all gear dropdowns dynamically
                for slot in DEFAULT_GEAR:
                    window[f"-EQUIP-{slot.upper()}-"].update(
                        values=get_owned_gear(state["inventory"], slot),
                        value=state[f"equipped_{slot}"],
                    )

                window["-STATUS-"].update(
                    f"Crafted {recipe}!", text_color="#7CFC00"
                )
            else:
                window["-STATUS-"].update(
                    f"Not enough materials for {recipe}!", text_color="#FFB86C"
                )

        # updates equipment bonus when equipping (dropdown)
        if event.startswith("-EQUIP-"):
            slot = event.split("-")[2].lower()
            item = values[event]
            bonus = GEAR_STATS.get(item, {}).get("bonus", 0)
            stat_label = "Dmg" if slot == "weapon" else "Def"

            state[f"equipped_{slot}"] = item
            window[f"-STAT-{slot.upper()}-"].update(f"+{bonus} {stat_label}")

            if slot == "weapon":
                state["weapon_bonus"] = bonus
            else:
                state["armor_bonus"] = sum(
                    GEAR_STATS.get(state[f"equipped_{s}"], {}).get("bonus", 0)
                    for s in ("head", "chest", "leg")
                )

    window.close()


if __name__ == "__main__":
    sg.theme("dark red")
    main()
