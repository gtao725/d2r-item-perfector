# D2R Perfect Drops

Makes all Diablo 2 Resurrected item drops have perfect stats (maximum possible rolls).

## What This Does

Modifies D2R data files so that when items drop, they always have:
- **Maximum base defense** on all armor
- **Maximum property values** on all Unique, Set, Magic, Rare items
- **Maximum affix values** on all prefixes and suffixes
- **Maximum runeword stats** on all runewords

Plus **custom cube recipes** for:
- Max sockets (respects item level rules)
- Make items ethereal
- Upgrade item tiers (Normal → Exceptional → Elite)
- Upgrade to Superior quality

## Quick Start

1. Copy `data-perfect/modinfo.json` to:
   ```
   mods/perfect/perfect.mpq/modinfo.json
   ```

2. Copy the 9 `.txt` files from `data-perfect/` to:
   ```
   mods/perfect/perfect.mpq/data/global/excel/
   ```

3. Launch D2R with mod parameters:
   ```
   D2R.exe -mod perfect -txt
   ```

The TXT files must use CRLF line endings and keep the original quoting (e.g. `"tors,nor,nos"`). Edit them with a plain text editor that preserves both.

## Custom Cube Recipes

| Recipe | Input | Result |
|--------|-------|--------|
| **Max Sockets** | Armor or weapon (no sockets) + 1 TP Scroll | Max sockets for item's ilvl |
| **Make Ethereal** | Armor + 1 ID Scroll | Ethereal armor (+50% defense) |
| **Make Ethereal** | Weapon + 1 ID Scroll | Ethereal weapon (+50% damage) |
| **Normal → Exceptional** | Normal-tier armor/weapon + 2 TP Scrolls | Exceptional tier |
| **Exceptional → Elite** | Exceptional armor/weapon + 3 TP Scrolls | Elite tier |
| **Normal → Superior** | Normal armor/weapon + 2 ID Scrolls | Superior quality* |
| **Low → Superior** | Low quality armor/weapon + 2 ID Scrolls | Superior quality* |

*Confirmed working in-game.

Use loose scrolls, not tomes. The different scroll counts keep each recipe distinct, and no vanilla recipe uses only an item plus TP or ID scrolls, so none of these conflict with vanilla recipes.

## Files Modified

| File | What Changed |
|------|--------------|
| `armor.txt` | `minac` set to `maxac` (base defense) |
| `uniqueitems.txt` | `min1-12` set to `max1-12` (unique stats) |
| `setitems.txt` | `min1-9` set to `max1-9` (set item stats) |
| `magicprefix.txt` | `mod1-3min` set to `mod1-3max` (prefix values) |
| `magicsuffix.txt` | `mod1-3min` set to `mod1-3max` (suffix values) |
| `automagic.txt` | `mod1-3min` set to `mod1-3max` (automatic item mods) |
| `qualityitems.txt` | `mod1-2min` set to `mod1-2max` (superior bonuses) |
| `runes.txt` | `T1Min1-7` set to `T1Max1-7` (runeword stats) |
| `cubemain.txt` | Added custom recipes + perfected cube outputs |

## Files NOT Modified

| File | Reason |
|------|--------|
| `weapons.txt` | `mindam`/`maxdam` is displayed damage RANGE, not rolled |
| `skills.txt` | Skill damage is a displayed range |
| `itemtypes.txt` | Socket rules preserved (ilvl-based limits) |
| `gems.txt` | Already has fixed values (min=max) |

## Properties Left Unchanged

In the modified files, min/max is only equalized for properties whose value is rolled. These are skipped because their min/max columns mean something else:

| Property | What min/max means |
|----------|--------------------|
| `dmg-fire`, `dmg-cold`, `dmg-ltng`, `dmg-mag`, `dmg-pois`, `dmg-norm`, `dmg-elem` | Damage range per hit (e.g. "Adds 1-74 lightning damage") |
| `hit-skill`, `gethit-skill`, `att-skill`, `kill-skill`, `death-skill`, `levelup-skill` | Proc chance % and skill level |
| `charged` | Number of charges and skill level |
| `skill-rand`, `randclassskill` | Range of skills/classes to pick from |
| `ac/time` | Value over the time of day |

## Limitations

These cannot be changed via TXT files:

- **Magic affix count**: Still randomly 1-2 affixes
- **Rare affix count**: Still randomly 2-6 affixes  
- **Socket count**: Still random 1-N (use cube recipe for max)
- **Remove ethereal**: Not possible (one-way flag)

The mod ensures **values are perfect** - but the **number of affixes** on magic/rare items is still random.

## Item Coverage

- ✅ Normal/Superior armor - max defense
- ✅ Superior bonuses - max values (all armor, weapons, shields, boots, gloves, belts)
- ✅ Unique items - max stats
- ✅ Set items - max stats
- ✅ Magic items - max affix values
- ✅ Rare items - max affix values
- ✅ Crafted items - max affix values
- ✅ Charms - max values
- ✅ Jewels - max values (including Rainbow Facets)
- ✅ Runewords - max variable stats
- ✅ Gems - already fixed values
- ✅ Ethereal - automatic +50% bonus preserved

## Verification

After installing, test with known items:

1. **Shako (Harlequin Crest)** - Should always have 141 defense
2. **Magic amulet** - All affixes at max values
3. **Enigma runeword** - Variable stats at maximum

## Single Player Only

This mod is for **single-player use only**. Modified items may be flagged as invalid on Battle.net.

## Structure

```
d2r-item-perfector/
├── data/               # Original D2R TXT files (reference)
├── data-perfect/       # 9 modified TXT files + modinfo.json
└── README.md
```
