import random

champs = [
    "Aatrox", "Ahri", "Akali", "Akshan", "Alistar",
    "Amumu", "Anivia", "Annie", "Aphelios", "Ashe",
    "Aurelion Sol", "Azir", "Bard", "Bel'Veth", "Blitzcrank",
    "Brand", "Braum", "Caitlyn", "Camille", "Cassiopeia",
    "Cho'Gath", "Corki", "Darius", "Diana", "Dr. Mundo",
    "Draven", "Ekko", "Elise", "Evelynn", "Ezreal",
    "Fiddlesticks", "Fiora", "Fizz", "Galio", "Gangplank",
    "Garen", "Gnar", "Gragas", "Graves", "Gwen",
    "Hecarim", "Heimerdinger", "Hwei", "Illaoi", "Irelia",
    "Ivern", "Janna", "Jarvan IV", "Jax", "Jayce",
    "Jhin", "Jinx", "K'Sante", "Kai'Sa", "Kalista",
    "Karma", "Karthus", "Kassadin", "Katarina", "Kayle",
    "Kayn", "Kennen", "Kha'Zix", "Kindred", "Kled",
    "Kog'Maw", "LeBlanc", "Lee Sin", "Leona", "Lillia",
    "Lissandra", "Lucian", "Lulu", "Lux", "Malphite",
    "Malzahar", "Maokai", "Master Yi", "Milio", "Miss Fortune",
    "Mordekaiser", "Morgana", "Naafiri", "Nami", "Nasus",
    "Nautilus", "Neeko", "Nidalee", "Nilah", "Nocturne",
    "Nunu & Willump", "Olaf", "Orianna", "Ornn", "Pantheon",
    "Poppy", "Pyke", "Qiyana", "Quinn", "Rakan",
    "Rammus", "Rek'Sai", "Rell", "Renata Glasc", "Renekton",
    "Rengar", "Riven", "Rumble", "Ryze", "Samira",
    "Sejuani", "Senna", "Seraphine", "Sett", "Shaco",
    "Shen", "Shyvana", "Singed", "Sion", "Sivir",
    "Skarner", "Smolder", "Sona", "Soraka", "Swain",
    "Sylas", "Syndra", "Tahm Kench", "Taliyah", "Talon",
    "Taric", "Teemo", "Thresh", "Tristana", "Trundle",
    "Tryndamere", "Twisted Fate", "Twitch", "Udyr", "Urgot",
    "Varus", "Vayne", "Veigar", "Vel'Koz", "Vex",
    "Vi", "Viego", "Viktor", "Vladimir", "Volibear",
    "Warwick", "Wukong", "Xayah", "Xerath", "Xin Zhao",
    "Yasuo", "Yone", "Yorick", "Yuumi", "Zac",
    "Zed", "Zeri", "Ziggs", "Zilean", "Zoe", "Zyra"
]

runes = {
    "Precision": {
        "keystones": {
            "Press the Attack": "3 consecutive attacks deal bonus damage and increase damage dealt.",
            "Lethal Tempo": "Attacks grant attack speed and bonus damage at max stacks.",
            "Fleet Footwork": "Moving and attacking charges energy; the next attack heals and grants movement speed.",
            "Conqueror": "Attacks and abilities grant adaptive force stacks; max stacks grant healing."
        },
        "row_1": {
            "Absorb Life": "Killing units restores health.",
            "Triumph": "Takedowns restore health and grant 20 gold.",
            "Presence of Mind": "Damaging champions restores mana or energy."
        },
        "row_2": {
            "Legend: Alacrity": "Gain attack speed from Legend stacks.",
            "Legend: Haste": "Gain basic ability haste from Legend stacks.",
            "Legend: Bloodline": "Gain lifesteal and bonus health."
        },
        "row_3": {
            "Coup de Grace": "Deal 8% more damage to champions below 40% health.",
            "Cut Down": "Deal 8% more damage to champions above 60% health.",
            "Last Stand": "Deal increased damage while below 60% health."
        }
    },

    "Domination": {
        "keystones": {
            "Electrocute": "3 separate hits deal bonus adaptive damage.",
            "Dark Harvest": "Damage low-health champions to deal bonus damage and collect souls.",
            "Hail of Blades": "Gain massive attack speed for your first 3 attacks."
        },
        "row_1": {
            "Cheap Shot": "Deal bonus true damage to impaired enemies.",
            "Taste of Blood": "Heal when damaging enemy champions.",
            "Sudden Impact": "Deal bonus true damage after dashing, blinking or leaving stealth."
        },
        "row_2": {
            "Sixth Sense": "Automatically detects nearby unseen enemy wards.",
            "Grisly Mementos": "Takedowns grant trinket haste.",
            "Deep Ward": "Wards placed in enemy territory last longer and gain health."
        },
        "row_3": {
            "Treasure Hunter": "Gain bonus gold from bounty hunter stacks.",
            "Relentless Hunter": "Gain movement speed outside combat.",
            "Ultimate Hunter": "Gain ultimate ability haste."
        }
    },

    "Sorcery": {
        "keystones": {
            "Summon Aery": "Attacks damage enemies; abilities shield allies.",
            "Arcane Comet": "Abilities launch a damaging comet at enemies.",
            "Stormraider's Surge": "Dealing heavy damage grants movement speed and slow resistance.",
            "Deathfire Touch": "Abilities burn enemy champions over time."
        },
        "row_1": {
            "Axiom Arcanist": "Increases ultimate damage, healing and shielding.",
            "Manaflow Band": "Hitting champions with abilities grants permanent maximum mana.",
            "Nimbus Cloak": "Casting a summoner spell grants movement speed."
        },
        "row_2": {
            "Transcendence": "Gain ability haste and reduce basic ability cooldowns on takedowns.",
            "Celerity": "Increases the effectiveness of movement speed bonuses.",
            "Absolute Focus": "Gain adaptive force while above 70% health."
        },
        "row_3": {
            "Scorch": "Damaging abilities burn enemy champions.",
            "Waterwalking": "Gain movement speed and adaptive force in the river.",
            "Gathering Storm": "Gain increasing AD or AP as the game progresses."
        }
    },

    "Resolve": {
        "keystones": {
            "Grasp of the Undying": "Attacks in combat deal bonus magic damage, heal and grant permanent health.",
            "Aftershock": "Immobilizing enemies grants armor and magic resistance, followed by an explosion.",
            "Guardian": "Protect nearby allies with a shield when they take enough damage."
        },
        "row_1": {
            "Demolish": "Deal bonus damage to towers with charged attacks.",
            "Font of Life": "Impairing enemy movement heals you and a nearby ally.",
            "Shield Bash": "Gain bonus adaptive damage on your next attack after receiving a shield."
        },
        "row_2": {
            "Conditioning": "Gain bonus armor and magic resistance after 12 minutes.",
            "Second Wind": "Restore health after taking damage from enemy champions.",
            "Bone Plating": "Reduce damage from the next 3 attacks or abilities after being hit."
        },
        "row_3": {
            "Overgrowth": "Gain permanent maximum health from nearby dying units.",
            "Revitalize": "Increase healing and shielding effectiveness.",
            "Unflinching": "Gain armor and magic resistance when crowd controlled."
        }
    },

    "Inspiration": {
        "keystones": {
            "Glacial Augment": "Immobilizing enemies creates icy zones that slow and weaken them.",
            "Unsealed Spellbook": "Swap your summoner spells during the game.",
            "First Strike": "Hitting an enemy first grants bonus damage and gold."
        },
        "row_1": {
            "Hextech Flashtraption": "Use Hexflash while Flash is on cooldown.",
            "Magical Footwear": "Receive free upgraded boots.",
            "Cash Back": "Get 7.5% gold back when buying legendary items."
        },
        "row_2": {
            "Triple Tonic": "Receive different elixirs at levels 3, 6 and 9.",
            "Time Warp Tonic": "Instantly receive part of potion healing.",
            "Biscuit Delivery": "Receive biscuits that restore health and increase maximum health."
        },
        "row_3": {
            "Cosmic Insight": "Gain summoner spell and item haste.",
            "Approach Velocity": "Gain movement speed toward impaired enemies.",
            "Jack Of All Trades": "Gain ability haste and adaptive force from different item stats."
        }
    },

    "Stat Shards": {
        "Offense": {
            "Adaptive Force": "+9 adaptive force",
            "Attack Speed": "+10% attack speed",
            "Ability Haste": "+8 ability haste"
        },
        "Flex": {
            "Adaptive Force": "+9 adaptive force",
            "Movement Speed": "+2.5% movement speed",
            "Health": "+10 to 180 health based on level"
        },
        "Defense": {
            "Health": "+65 health",
            "Tenacity": "+15% tenacity and slow resistance",
            "Scaling Health": "+10 to 180 health based on level"
        }
    }
}

difficulty = 0

def leagOfRand(difficulty):
    
    build = {}
    MainRuneTree = ""
    PrimaryRunes = []
    seconderyRuneTree = ""
    seconderyRunes = []
    StatShards = []
    
    random.shuffle(champs)
    
    MainRuneTree = random.choice(list(key for key in runes.keys() if key != "Stat Shards"))
    
    Keystone = random.choice(list(runes[MainRuneTree]["keystones"]))
    
    for row in ["row_1","row_2","row_3"]:
        PrimaryRunes.append(random.choice(list(runes[MainRuneTree][row].keys())))
    
    seconderyRuneTree = random.choice(
        list(key for key in runes.keys() if key != "Stat Shards" and key != MainRuneTree))
    
    for row in random.sample(["row_1","row_2","row_3"],2) :
        seconderyRunes.append(random.choice(list(runes[seconderyRuneTree][row].keys())))
    
    for Slot in list(runes["Stat Shards"].keys()):
        StatShards.append(random.choice(list(runes["Stat Shards"][Slot].keys())))

 

    if difficulty == 0 : 
        return "dude why use this app?"

    elif difficulty == 1:
        build["Champion"] = random.choice(champs)
        
    elif difficulty == 2:
        build["Champion"] = random.choice(champs)
        build["Rune Tree"] = MainRuneTree
        
    elif difficulty == 3:
        build["Champion"] = random.choice(champs)
        build["Rune Tree"] = MainRuneTree
        build["Secondery Rune Tree"] = seconderyRuneTree
        
    elif difficulty == 4:
        build["Champion"] = random.choice(champs)
        build["Rune Tree"] = MainRuneTree
        build["Secondery Rune Tree"] = seconderyRuneTree
        build["Secondery Runes"] = seconderyRunes
    
    elif difficulty == 5:
        build["Champion"] = random.choice(champs)
        build["Rune Tree"] = MainRuneTree
        build["Secondery Rune Tree"] = seconderyRuneTree
        build["Secondery Runes"] = seconderyRunes
        build["Stat Shard"] = StatShards
        
    elif difficulty == 6:
        build["Champion"] = random.choice(champs)
        build["Rune Tree"] = MainRuneTree
        build["Primary Runes"] = PrimaryRunes
        build["Secondery Rune Tree"] = seconderyRuneTree
        build["Secondery Runes"] = seconderyRunes
        build["Stat Shard"] = StatShards
        
    elif difficulty == 7:
        build["Champion"] = random.choice(champs)
        build["Rune Tree"] = MainRuneTree
        build["Keystone"] = Keystone
        build["Primary Runes"] = PrimaryRunes
        build["Secondery Rune Tree"] = seconderyRuneTree
        build["Secondery Runes"] = seconderyRunes
        build["Stat Shard"] = StatShards
        
        
    
        
        
    return build




   
print("""\n
        Wellcome to League Of Randomizer
        Chose a Difficulty and get the Randomized Build
            1. Champ only
            2. Champ and Main Rune Tree
            3. Champ Main Rune Tree And Secondery Rune Tree
            4. Champ Main Rune Tree And Secondery Runes
            5. Champ Main Runes And Tree And Secondery Runes
            6. Champ Main Runes And Tree Secondery Runes And Stat Shards
            7. Champ Main Keystone And Runes Secondery Runes And Stat Shards
            8. About The App
            9. Exit""")
difficulty = int(input(">>>"))
if difficulty >= 0 and difficulty <= 7: 
        print(leagOfRand(difficulty))
elif difficulty == 8:
    print("""\nI Mpmt2007 Built This to Make a suffering game more Sufferable 
some of this builds even faker cant play with them cause they just dont work
but its fun atleast
2026/12/27""")
elif difficulty == 9:
    On = False

else : 
    print("\nwrong input") 

if __name__ == "__main__":
    print(leagOfRand(7))
