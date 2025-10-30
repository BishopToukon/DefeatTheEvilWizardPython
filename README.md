# Defeat the Evil Wizard

A turn-based combat RPG game built in Python where you choose a character class and battle against an evil wizard!

## Overview

This is a text-based role-playing game where players can select from multiple character classes, each with unique abilities and stats, to battle against "The Dark Wizard." The game features turn-based combat with special abilities, healing, and strategic gameplay.

## Features

- **5 Playable Character Classes** with unique stats and abilities
- **Turn-based Combat System**
- **Special Abilities** for each character class
- **Healing Mechanics**
- **Enemy AI** with regeneration and special attacks
- **Dynamic Health and Attack Systems**

## Character Classes

### 🗡️ Warrior

- **Health:** 140
- **Attack Power:** 25
- **Special Abilities:**
  - **Berserk:** Deal 1.5x damage
  - **Shield Block:** Gain 10 temporary health

### 🔮 Mage

- **Health:** 100
- **Attack Power:** 35
- **Special Abilities:**
  - **Fireball:** Deal 1.5x damage
  - **Ice Shield:** Gain 15 temporary health

### 🏹 Archer

- **Health:** 120
- **Attack Power:** 30
- **Special Abilities:**
  - **Quick Shot:** Deal 0.75x damage (double arrows)
  - **Evade:** Avoid the next attack

### ⚔️ Paladin

- **Health:** 160
- **Attack Power:** 20
- **Special Abilities:**
  - **Holy Strike:** Deal 1.5x damage
  - **Divine Shield:** Block the next incoming attack

### 🐉 Wyvern Rider

- **Health:** 130
- **Attack Power:** 38
- **Special Abilities:**
  - **Dragon Breath:** Deal 1.4x damage
  - **Wing Buffet:** Reduce enemy attack power by 5

## Evil Wizard Boss

**The Dark Wizard** is your formidable opponent with:

- **Health:** 150
- **Attack Power:** 15
- **Special Abilities:**
  - **Curse:** Deal 1.2x damage
  - **Regenerate:** Heal 5 HP each turn
  - **Summon Minion:** Deal 10 damage

## How to Play

### Installation & Setup

1. Ensure you have Python 3.x installed
2. Download or clone this repository
3. Navigate to the game directory

### Running the Game

```bash
python DefeatTheWizard.py
```

### Gameplay

1. **Choose Your Class:** Select from 5 available character classes
2. **Enter Your Name:** Give your character a unique name
3. **Battle Phase:** Take turns choosing actions:
   - **Attack:** Deal random damage based on your attack power
   - **Special Ability:** Use your class-specific special moves
   - **Heal:** Restore 20% of your maximum health
   - **View Stats:** Check current health and attack power

### Combat Mechanics

- Damage is randomized (0 to your attack power)
- The wizard regenerates 5 HP each turn
- Special abilities have enhanced damage multipliers
- Some abilities provide defensive bonuses
- Battle continues until either you or the wizard reaches 0 HP

## Game Structure

The game is built using object-oriented programming principles:

- **Base Character Class:** Provides core functionality for all characters
- **Inheritance:** Each class inherits from Character and adds unique abilities
- **Polymorphism:** Different character types implement special abilities differently
- **Encapsulation:** Character stats and methods are contained within classes

## Requirements

- Python 3.x
- No external dependencies (uses only built-in `random` module)

## Future Enhancements

Potential improvements could include:

- Multiple wizard types or boss battles
- Equipment and inventory system
- Experience points and leveling
- Save/load game functionality
- Graphical user interface
- Multiplayer support

## License

This project is open source and available under the MIT License.

---

_Defeat the evil wizard and save the realm! Good luck, brave adventurer!_ ⚔️✨
