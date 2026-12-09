DEFAULT_INVENTORY = {
    "Copper": 0,
    "Iron": 0,
    "Copper Sword": 0,
    "Iron Sword": 0,
    "Iron Helmet": 0,
}

DEFAULT_GEAR = {
    "weapon": "Fists",
    "head": "Hair",
    "chest": "Cloth Shirt",
    "leg": "Cloth Pants",
}

RECIPES = {
    "Copper Sword": {"type": "weapon", "bonus": 3, "cost": {"Copper": 25}},
    "Iron Sword": {
        "type": "weapon",
        "bonus": 7,
        "cost": {"Iron": 25, "Copper": 10},
    },
    "Duality Sword": {
        "type": "weapon",
        "bonus": 10,
        "cost": {"Iron": 50, "Copper": 25},
    },
    "Trinity Sword": {
        "type": "weapon",
        "bonus": 15,
        "cost": {"Iron": 50, "Copper": 50, "Gold": 50},
    },
    "Iron Greaves": {
        "type": "leg",
        "bonus": 2,
        "cost": {"Iron": 30, "Copper": 10},
    },
    "Reinforced Gold Greaves": {
        "type": "leg",
        "bonus": 5,
        "cost": {"Iron": 50, "Gold": 50},
    },
    "Iron Helmet": {"type": "head", "bonus": 2, "cost": {"Iron": 20}},
    "Gold Helmet": {"type": "head", "bonus": 3, "cost": {"Gold": 20}},
    "Reinforced Gold Helmet": {
        "type": "head",
        "bonus": 5,
        "cost": {"Iron": 30, "Gold": 20},
    },
}

GEAR_STATS = {
    "Fists": {"type": "weapon", "bonus": 0},
    "Copper Sword": {"type": "weapon", "bonus": 3},
    "Iron Sword": {"type": "weapon", "bonus": 7},
    "Duality Sword": {"type": "weapon", "bonus": 10},
    "Trinity Sword": {"type": "weapon", "bonus": 15},
    "Hair": {"type": "head", "bonus": 0},
    "Cloth Shirt": {"type": "chest", "bonus": 0},
    "Cloth Pants": {"type": "leg", "bonus": 0},
    "Iron Greaves": {"type": "leg", "bonus": 2},
    "Reinforced Gold Greaves": {"type": "leg", "bonus": 5},
    "Iron Helmet": {"type": "head", "bonus": 2},
    "Gold Helmet": {"type": "head", "bonus": 3},
    "Reinforced Gold Helmet": {"type": "head", "bonus": 5},
}

ENEMIES = {
    "Cave Slime": {"hp": 15, "dmg": (1, 2), "loot": ["Copper", "Iron"]},
    "Goblin": {"hp": 25, "dmg": (2, 4), "loot": ["Iron", "Gold"]},
    "Troll": {"hp": 100, "dmg": (10, 15), "loot": ["Gold"]},
    "Draconian Hatchling": {"hp": 150, "dmg": (10, 50), "loot": ["Gold"]},
    "Final Boss": {"hp": 1000, "dmg": (80, 100)},
}
