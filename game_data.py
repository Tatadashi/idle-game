DEFAULT_INVENTORY = {
    'Copper': 0,
    'Iron': 0, 
    'Copper Sword': 0,
    'Iron Sword': 0,
    'Iron Helmet': 0,
}

DEFAULT_GEAR = {
    'weapon': 'Fists',
    'head': 'Hair',
    'chest': 'Cloth Shirt',
    'leg': 'Cloth Pants',
}

RECIPES = {
    'Copper Sword': {'type': 'weapon', 'bonus': 3, 'cost': {'Copper': 25}},
    'Iron Sword': {'type': 'weapon', 'bonus': 7, 'cost': {'Iron': 25, 'Copper': 10}},
    'Iron Helmet': {'type': 'head', 'bonus': 2, 'cost': {'Iron': 20}},
}

GEAR_STATS = {
    'Fists': {'type': 'weapon', 'bonus': 0},
    'Copper Sword': {'type': 'weapon', 'bonus': 3},
    'Iron Sword': {'type': 'weapon', 'bonus': 7},
    'Hair': {'type': 'head', 'bonus': 0},
    'Cloth Shirt': {'type': 'chest', 'bonus': 0},
    'Cloth Pants': {'type': 'leg', 'bonus': 0},
    'Iron Helmet': {'type': 'head', 'bonus': 2},
}

ENEMIES = {
    'Cave Slime': {'hp': 15, 'dmg': (1, 2), 'loot': ['Copper', 'Iron']},
    'Goblin': {'hp': 25, 'dmg': (2, 4), 'loot': ['Iron', 'Gold']},
    'Final Boss': {'hp': 1000, 'dmg': (80, 100)}
}
