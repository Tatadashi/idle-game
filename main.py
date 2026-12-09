from helpers import get_table_data, format_cost, get_owned_gear
from game_data import DEFAULT_INVENTORY, DEFAULT_GEAR, RECIPES, GEAR_STATS, ENEMIES
import PySimpleGUI as sg
import time

def main():
    # initial game state
    state = {
        'energy': 10,
        'max_energy': 10,
        'player_hp': 30,
        'player_max_hp': 30,
        'enemy_name': 'Cave Slime',     # weakest/default enemy
        'enemy_hp': ENEMIES['Cave Slime']['hp'],
        'enemy_max_hp': ENEMIES['Cave Slime']['hp'],
        'in_combat': False,
        'equipped_weapon': DEFAULT_GEAR['weapon'],
        'equipped_head': DEFAULT_GEAR['head'],
        'equipped_chest': DEFAULT_GEAR['chest'],
        'equipped_leg': DEFAULT_GEAR['leg'],
        'weapon_bonus': 0,
        'armor_bonus': 0,   # sum of head, chest, leg
        'inventory': DEFAULT_INVENTORY.copy()
    }

    # frames (like mini menu, all dropdowns read only)
    inventory_frame = sg.Frame('Inventory', [
        [sg.Table(
            values=get_table_data(state['inventory']),
            headings=['Item', 'Qty'],
            col_widths=[18, 6],
            auto_size_columns=False,
            justification='left',
            num_rows=8,                 # Shows 8 rows at a time, scroll for more
            key='-INV-TABLE-',
        )]
    ], vertical_alignment='top')

    regular_enemies = [name for name in ENEMIES if name != 'Final Boss']
    combat_frame = sg.Frame('Combat', [
        [
            sg.Text('Target:'),
            sg.Combo(
                values=list(regular_enemies), 
                default_value=state['enemy_name'], 
                readonly=True, 
                enable_events=True, 
                size=(14, 1), 
                key='-ENEMY-SELECT-'
            ),
            sg.Button('Start Battle', key='-COMBAT-TOGGLE-', size=(11, 1))
        ],
        [sg.Text(f"You: {state['player_hp']}/{state['player_max_hp']} HP", key='-PLAYER-HP-', size=(24, 1))],
        [sg.Text(
            f"{state['enemy_name']}: {state['enemy_hp']}/{state['enemy_max_hp']} HP", 
            key='-ENEMY-HP-', 
            size=(26, 1)
        )],
        [sg.Text('Click Start Battle to fight!', key='-COMBAT-LOG-', size=(30, 3))]
    ], vertical_alignment='top', expand_x=True)

    first_recipe = list(RECIPES.keys())[0]      # default recipe shown
    crafting_frame = sg.Frame('Crafting', [
        [
            sg.Combo(
                values=list(RECIPES.keys()), 
                default_value=first_recipe, 
                readonly=True, 
                enable_events=True, 
                size=(15, 1), 
                key='-RECIPE-SELECT-'
            ),
            sg.Button('Craft', key='-CRAFT-', size=(8, 1))
        ],
        [sg.Text(format_cost(first_recipe), key='-RECIPE-COST-', size=(26, 3))]
    ], vertical_alignment='top')

    equip_rows = []
    for slot, default_item in DEFAULT_GEAR.items():
        stat_label = 'Dmg' if slot == 'weapon' else 'Def'
        equip_rows.append([
            sg.Text(f'{slot.capitalize()}:', size=(7, 1)),
            sg.Combo(
                values=get_owned_gear(state['inventory'], slot),
                default_value=default_item,
                readonly=True,
                enable_events=True,
                size=(14, 1),
                key=f'-EQUIP-{slot.upper()}'
            ),
            sg.Text(f'+0 {stat_label}', size=(7, 1), key=f'-STAT-{slot.upper()}')    # hardcoded initial 0 stats
        ])
    equip_frame = sg.Frame('Equipped Gear', equip_rows, vertical_alignment='top', expand_x=True)
    
    # app layout
    layout = [
        [sg.Text(
            'Welcome to Final Showdown!',
            font=('Any', 12, 'bold'),
            text_color='#FFD700',
            justification='c',
            expand_x=True,
            pad=(0, (0, 80)),       # (horizontal, (top, bot))
            key='-STATUS-'
        ),
        sg.Quit(
            button_color=(sg.theme_button_color()[1], sg.theme_button_color()[0]),
            focus=True,
            pad=(0, (0, 120))
        )],
        [
            sg.Text('Mine'),
            sg.Combo(values=('Copper', 'Iron', 'Gold'), default_value='Copper', readonly=True, size=(9, 1), key='-ORE-'),
            sg.Button('Confirm (-1 Energy)', key='-MINING-'),
            sg.Push(),
            sg.Text(f"Energy: {state['energy']}/{state['max_energy']}", key='-ENERGY-', font=('Any', 9, 'bold'))
        ],
        [inventory_frame, combat_frame],
        [crafting_frame, equip_frame],
        [
            sg.Push(),
            sg.Button(
                'Final Showdown',
                key='-FINAL-BOSS-',
                font=('Any', 10, 'bold'),
                button_color=('#FFFFFF', '#8B0000'),
                pad=(0, (100, 0))
            ),
            sg.Push()
        ]
    ]

    window = sg.Window('Final Showdown', layout, margins=(100, 50))

    # last_recovery_time = time.time()

    # game running
    while True:
        # This is the code that reads and updates your window
        event, values = window.read(timeout=100)

        if event in (sg.WIN_CLOSED, 'Quit'):
            break

        # # energy regen
        # current_time = time.time()
        # if current_time- last_recovery_time >= 5.0: # regen every 5 sec
        #     last_recovery_time = current_time 

        #     if energy < max_energy:
        #         energy += 1
        #         window['-ENERGY-'].update(f'Energy: {energy}/{max_energy}')
        #         window['-MINING-'].update(disabled=False)
        #         window['-STATUS-'].update('')

        # # mining
        # if event == '-MINING-':
        #     if energy > 0:
        #         energy -= 1
        #         chosen_ore = values['-ORE-']          
        #         inventory[chosen_ore] += 1

        #         window['-INV-TABLE-'].update(values=get_table_data(inventory))
        #         window['-ENERGY-'].update(f'Energy: {energy}/{max_energy}')
        #         window['-STATUS-'].update(f'Mined {chosen_ore}!')

        #     if energy == 0:
        #         window['-MINING-'].update(disabled=True)
        #         window['-STATUS-'].update('Out of Energy')
    
    window.close()

if __name__ == '__main__':
    sg.theme('dark red')
    main()