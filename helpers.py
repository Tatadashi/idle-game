from game_data import DEFAULT_GEAR, RECIPES, GEAR_STATS

def get_table_data(inv):    # get data for table if item count in inventory is not 0
    return [[item, count] for item, count in inv.items() if count > 0]

def format_cost(recipe):   # format text to have quantity and material cost from RECIPES
    cost_dict = RECIPES[recipe]['cost']
    return 'Cost: ' + ', '.join(f'{qty} {mat}' for mat, qty in cost_dict.items())

def get_owned_gear(inv, gear_type):   # show owned gear in equip frame (dropdowns)
    # get default gear
    default = DEFAULT_GEAR.get(gear_type, 'None')
    owned = [default]

    # get other gear from inventory into respective slots (if own at least 1 piece) 
    for item, info in GEAR_STATS.items():
        if item != default and info['type'] == gear_type and inv.get(item, 0) > 0:
            owned.append(item)
    return [default] + owned
