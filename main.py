from helpers import get_table_data, format_cost, get_owned_gear
from game_data import DEFAULT_INVENTORY, DEFAULT_GEAR, RECIPES, GEAR_STATS, ENEMIES
import PySimpleGUI as sg
from systems.clock import GameClock
from resources.mining import MiningOperation
import random

def main():
    clock = GameClock()

    mines = {
        'Copper': MiningOperation('Copper', 2, clock),
        'Iron': MiningOperation('Iron', 1, clock),
        'Gold': MiningOperation('Gold', 0.5, clock)        
    }

    active_mine = None

    # initial game state
    state = {
        'player_hp': 30,
        'player_max_hp': 30,
        'enemy_name': 'Cave Slime',     # weakest/default enemy
        'enemy_hp': ENEMIES['Cave Slime']['hp'],
        'enemy_max_hp': ENEMIES['Cave Slime']['hp'],
        'in_combat': False,
        'boss_fight': False,
        'boss_defeated': False,
        'boss_previous_enemy': 'Cave Slime',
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
        [sg.Text('Click Start Battle to fight!', key='-COMBAT-LOG-', size=(30, 3), text_color='#FF9999')]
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
