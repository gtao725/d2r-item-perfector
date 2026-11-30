# D2RLoader Cheat Command Reference

Every console cheat built into D2RLoader, with arguments and descriptions taken from the help table in `D2RCore.dll`. The Usage and Description columns are copied as written there. The Notes column is my explanation and examples, and hasn't been tested in-game.

## Setup

1. Make sure `enable_console = true` is set in `d2rloader/config/d2rloader.toml`, under `[d2rloader.developer]`.
2. In game, press **Ctrl + `** to open the console.
3. Type `debug_mode` to enable cheats, or launch with `-debug_mode`.
4. Run a game cheat with `cheat <cheatname> [arguments]`. D2RLoader's own commands (next section) can be typed directly.

Type `help cheats` in the console for the in-game list. Other help pages:

| Command | Shows |
|---|---|
| `help` | Top-level D2RLoader commands |
| `help <command>` | Details for one command |
| `help cheats [page]` | The cheat list, one page at a time |
| `help cheat <cheatname>` | Details for one cheat |
| `help cheats imgui` | Cheats that have a debug panel equivalent |
| `help cheats legacy` | Old developer cheats |
| `help cvars [page]` | Console variables |

## Reading the usage column

| Notation | Meaning |
|---|---|
| `<value>` | Required argument |
| `[value]` | Optional argument |
| `a\|b` | Pick one of these |
| `,` | Separates fields with no spaces, e.g. `fallen1,5` |
| `@ <x>,<y>` | Optional position to spawn at, instead of the spawn location |

Spawn commands use the **spawn location**. By default that's your character; change it with `spawnloc`.

## D2RLoader commands

These are added by D2RLoader and run without the `cheat` prefix.

| Command | Aliases | Usage | Description |
|---|---|---|---|
| `cheat` |  | `<cheatname> [arguments]` | Run a cheat. Use help cheats for the full cheat list. |
| `class` | playerclass, charclass | `<1-8\|a\|b\|d\|i\|n\|p\|s\|w\|ama\|bar\|dru\|ass\|nec\|pal\|sor\|war\|class-name>` | Set the player's class. |
| `clearcorpses` | corpseclear |  | Remove nearby corpses and dead-unit test data. |
| `goto` |  | `<level>[,<x>[,<y>]]` | Warps the player to a level id/name, optionally with coordinates. |
| `spawnloc` | loc | `[<x>,<y>\|player\|reset]` | Set the spawn-cheat location. |
| `clearitems` | groundclear, itemgroundclear |  | Remove nearby ground items. |
| `cubeinputs` | recipeitems, cubestuff | `<recipe> [@ <x>,<y>]` | Spawn Horadric Cube recipe input items. |
| `god` |  | `[0\|1]` | Toggle invincibility, stamina, and mana cheats, then apply speedup 500 and easykill 1. |
| `heal` |  |  | Restore current health to max health. |
| `op` |  |  | Grant cheat operator permission to an in-game player. |
| `deop` |  |  | Revoke cheat operator permission from an in-game player. |

`cubeinputs` takes a row number from `cubemain.txt`. It has to run in a game you're hosting, and it also puts a Horadric Cube in your inventory. `op` and `deop` take a player name; the exact format isn't in the help text.

## Debug panels

D2RLoader has a set of in-game debug windows (built with ImGui) with buttons and toggles for many cheats. To open them:

1. Open the console with **Ctrl + `**.
2. Type `debug tools` (or `debug tool`). This turns on debug mode and opens the windows. Typing `debug tool` again closes them.

Other `debug` commands:

| Command | Does |
|---|---|
| `debug mode` (or `debug_mode`) | Toggle debug mode without opening the windows |
| `debug info [0\|1]` | Show target/monster, item-level, unit, quest and advanced-stat info in tooltips |
| `debug keybinds` | List the debug hotkeys |
| `debug reset` | Reset debug settings to defaults |
| `revealmap` | Reveal the current map |

Debug hotkeys listed by the loader (run `debug keybinds` to see which key does what): PageUp, Pause, Insert, Home (autoreveal map), End (reveal units on the map), and Ctrl + mouse wheel (camera zoom). Other debug keys cover freecam, level info, path info, time of day, room info and tile coordinates.

Cheat settings you change in the panels are saved to `d2rloader/config/cheatsettings.json`. They only apply while debug mode is on, and turning debug mode off clears them.

### Cheats that have a panel

For these cheats, D2RLoader suggests using its panel instead of the raw command. The raw command still works.

| Cheat | Use instead |
|---|---|
| `invincible` | Cheat Settings: God toggle |
| `easykill` | Cheat Settings: kill cheat control |
| `debugdamage` | Cheat Settings: debug damage controls |
| `stamina` | Cheat Settings: stamina control or God toggle |
| `monsterinfo` | Cheat Settings: monster info tooltip toggle |
| `normalitemsonly, lowqualityitemsonly, hiqualityitemsonly` | Cheat Settings: item quality override controls |
| `mongod` | Monster Settings: Apply No Damage |
| `monfreeze` | Monster Settings: monster freeze |
| `mspawnwithstats` | Target Dummies panel |
| `attackinfo` | Combat Log (open it to enable logging) |
| `fakehostile` | Debug Settings |
| `widgetdebug` | Debug Settings |
| `mapdebug` | Automap Settings |
| `inifussanimreplay` | Quest Debug |
| `clearspritecache` | Renderer Settings |
| `advancedstatsdebug` | Character Panel / Advanced Stats |
| `useoscursor` | Cursor Settings |

## Game cheats

Run these as `cheat <name> <arguments>`.

### Item spawning

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `spawn` | `<code>[,<option>...]` | Spawns items by Inventory.txt code; supports num, qty, lvl, nid, typ, pre/suf, seeds, inv, and spc. | Example: `spawn uap` spawns a Shako base. Item codes are the `code` column in armor.txt, weapons.txt and misc.txt (e.g. `r33` = Zod rune). The `name=value` option format isn't confirmed. |
| `spawnrand` | `<a\|h\|l\|m\|r\|s\|u>` | Spawns a random item category: any, high, low, magic, rare, set, or unique. | Letters: a = any, h = high (superior), l = low, m = magic, r = rare, s = set, u = unique. Example: `spawnrand u`. |
| `uniques` | `[destroy,][start][,end]` | Spawns forced unique items over an optional UniqueItems range; end is an exclusive upper bound. | Numbers are row ids from uniqueitems.txt (`*ID` column). Example: `uniques 5,6` spawns only row 5, since the end number is excluded. |
| `sets` | `[!setIndex\|destroy,][start][,end]` | Spawns forced set items over an optional SetItems range; ! limits generation to one set. | Numbers are row ids from setitems.txt. `!` plus a set index limits it to one set. |
| `itemspawnlevel` | `<level>` | Sets the global default item-spawn level; accepts 1 through 120. | Item level for spawned items, which caps affix tiers and sockets. `isl 99` gives the best tiers. |
| `isl` | `<level>` | Alias for itemspawnlevel. |  |
| `spawnmode` |  | Sets the native spawn-mode flag so subsequent cheat input is parsed directly as item spawn arguments. |  |
| `spawnallweapons` |  | Spawns every weapon item at the default item-spawn level; D2RLoader supplies the native required arg. |  |
| `spawnallarmor` |  | Spawns every armor item at the default item-spawn level; D2RLoader supplies the native required arg. |  |
| `spawnallmisc` |  | Spawns every misc item at the default item-spawn level; D2RLoader supplies the native required arg. |  |
| `testmagicprefixes` | `<start>[,<end>]` | Creates magic test items using prefix indexes start+1 through exclusive end. |  |
| `testmagicsuffixes` | `<start>[,<end>]` | Creates magic test items using suffix indexes start+1 through exclusive end. |  |
| `findaffixes` | `<name>` | Finds exact case-insensitive magic affix name matches and reports their ids/levels. |  |
| `cubemake` | `<recipe>[,<count>]` | Creates Horadric Cube recipe output items directly; refuses recipes that manipulate inputs. |  |
| `cubestuff` | `<recipe> [@ <x>,<y>]` | Legacy raw recipe-input spawner at the selected location; prefer cubeinputs to ensure a cube. |  |
| `stashfill` | `[count]` | Asynchronously fills stash space with random valid stashable weapon/armor items. |  |
| `spawngoldpiles` | `<count>` | Spawns count gold piles with hard-coded amount 100; count must be at least 1. |  |
| `ear` |  | Spawns a PvP ear item for the player near their position. |  |
| `item` | `<miscId>` | Looks up a decimal misc.txt row id and prints ITEM id = formatted item code/name. |  |

### Item generation overrides (affect new drops and spawns)

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `sockets` | `<0-6>` | Sets the forced socket count for newly generated eligible items; handler expects one digit. | Forced socket count for newly generated items. Use `sockets 0` to turn it off. |
| `ethereal` | `<0\|1>` | Toggles the forced ethereal override for newly generated eligible items; only literal 0 or 1 succeeds. | `ethereal 1` makes new items ethereal; `ethereal 0` turns it off. |
| `normalitemsonly` | `<0\|1>` | Toggles the normal-quality-only item generation override; prefer the ImGui quality controls. |  |
| `lowqualityitemsonly` | `<0\|1>` | Toggles the low-quality-only item generation override; prefer the ImGui quality controls. |  |
| `hiqualityitemsonly` | `<0\|1>` | Toggles the superior/high-quality-only item generation override; prefer the ImGui quality controls. |  |
| `mio` | `<0\|1>` | Toggles the magic-only item generation override; prefer the ImGui forced-quality controls. | Magic-only items. `mio 1` on, `mio 0` off. `rio`, `sio` and `uio` work the same for rare, set and unique. |
| `rio` | `<0\|1>` | Toggles the rare-only item generation override; prefer the ImGui forced-quality controls. |  |
| `sio` | `<0\|1>` | Toggles the set-only item generation override; prefer the ImGui forced-quality controls. |  |
| `uio` | `<0\|1>` | Toggles the unique-only item generation override; prefer the ImGui forced-quality controls. |  |
| `multiunique` | `<count>` | Stores the duplicate-unique allowance used by item uniqueness tests. |  |
| `maxvar` | `<amount>` | Stores the item-roll test maximum variance value. |  |
| `savecheatitems` | `<0\|1>` | Sets whether cheat-spawned items remain saveable; prefer the ImGui Cheat Settings toggle. | Set to `1` before spawning items you want to keep, or they may vanish when you leave the game. |

### Inventory and item editing

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `idall` |  | Identifies carried inventory items in native inventory modes 1 or 3. |  |
| `nameit` |  | Marks matching inventory items personalized and copies the player's name onto them. |  |
| `durability` | `<amount>` | Sets carried inventory-grid item durability to amount clamped by max durability; negative input fails. | Tested in-game: it only changes **equipped** items, not the inventory grid, despite its help text. `cheat durability 1` damages your gear and `cheat durability 9999` repairs it. To repair the inventory grid, use the `inventory-repair` plugin's `repairinv` command. |
| `quantity` | `<amount>` | Sets carried stack quantity to amount clamped by max stack size and sends a quantity update. |  |
| `clearinventory` |  | Removes carried/equipped items through native item-location validation and destruction. |  |
| `cli` |  | Alias for clearinventory. |  |
| `itemgridclear` | `[bodyLocation]` | Removes inventory-mode 0 items, optionally filtered by body location, using native location validation. |  |
| `itemgroundclear` |  | Legacy raw handler that removes nearby ground items; prefer the top-level itemgroundclear command. |  |
| `pickup` |  | Attempts native pickup for nearby room item units. |  |
| `stashwipe` | `[stashIndex]` | Clears body-location 4 items, then wipes all or one 1-based advanced stash proxy. |  |
| `setdupeall` |  | Walks duplicate-eligible inventory items and marks/fixes them as duplicated. |  |
| `verifyitems` |  | Logs all known item units with code/name, ids, mode, owner, NPC owner, and hand/owner state. |  |

### Monster spawning and control

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `mspawn` | `<MonStats.Id\|row>[,<count>[,<ai>]] [@ <x>,<y>]` | Spawns monsters at the selected location using an exact MonStats.Id such as fallen1, or a numeric row id. | Example: `mspawn fallen1,5` spawns 5 Fallen. Ids are the `Id` column in monstats.txt. For a numeric id use the `*hcIdx` column, not the row number; see Boss spawn ids. |
| `monster` | `[player] [dead] <monster\|!id\|unique:id\|super:id\|form:id> [@ <x>,<y>]` | Spawns monsters at the selected location, with player/dead and unique/super/form test branches. | Extra forms: `!<id>` (monstats `*hcIdx`), `super:<id>` (superuniques `hcIdx`), `unique:<id>`, `form:<id>`. `player` and `dead` are test branches. Confirmed: `!156` Andariel, `!544` Baal, `super:6` Countess. See Boss spawn ids. |
| `mspawnwithstats` | `<monster>[;option...][;stat=value...] [@ <x>,<y>]` | Spawns custom-stat monster/dummy tests at the selected location; used by Target Dummies, prefer the ImGui panel. |  |
| `heraldspawn` | `<monsterId>` | Validates level/monster state, activates the level event if needed, then spawns a Herald monster at the player. | Spawns a Herald (Reign of the Warlock content) at you. |
| `heraldsettokens` | `<tokens>` | Sets Herald tokens, clamped to the current cap, using the native token refresh path when needed. |  |
| `setheraldtier` | `<tier>` | Clamps tier to 1..current Herald tier cap and writes it to the game Herald tier field. |  |
| `desecrate` | `<level>[,<param1>...[,<flag>]]` | Builds debug level/encounter settings when needed, then starts a Desecrate encounter. |  |
| `champions` |  | Toggles forced champion modifiers for eligible monsters, bypassing the normal random-chance gate. |  |
| `nominions` | `<count>` | Sets the no-minions override and records only whether the previous override was nonzero. |  |
| `resetnominions` |  | Sets the no-minions override to that saved 0-or-1 state; it does not restore the previous count. |  |
| `mongod` | `<0\|1>` | Sets the monster receive-no-damage flag; prefer the ImGui Apply No Damage control. |  |
| `monfreeze` | `<0\|1>` | Sets the monster freeze flag; prefer the ImGui monster freeze control. |  |
| `monai` | `[0-3]` | Sets AI debug mode to 0..3, or toggles between 0 and 1 with no argument. |  |
| `killmonster` |  | Finds a nearby monster at the player's current position and kills it. |  |
| `deadfill` |  | Spawns dead-unit test data in a 20x20 square around the player. |  |
| `corpseclear` |  | Legacy raw handler that removes nearby corpses/dead-unit test data; prefer the top-level corpseclear command. |  |
| `setbinddemonchance` | `<chance>` | Stores the raw Bind Demon chance override value. |  |

### Objects and shrines

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `ospawn` | `<Objects.txt row\|name>[,<count>] [@ <x>,<y>]` | Spawns a valid Objects.txt row at the selected location; names are resolved to rows and count defaults to 1. | Example: `ospawn 1` or an exact object name. Ids come from objects.txt. |
| `object` | `<objectId> [@ <x>,<y>]` | Clamps the selected spawn location to a valid nearby room and spawns one object by id. |  |
| `shrine` | `<id> [@ <x>,<y>]` | Spawns object id 86 at the selected spawn location, maps/clamps shrine type, and attaches Shrines.txt data. | Shrine type ids come from shrines.txt. |
| `townshrine` |  | Toggles a debug flag that forces subsequently initialized shrines to type 17; it does not activate one immediately. |  |
| `objectpopulate` | `<count>` | Populates nearby room objects when count is in the valid object-row range. |  |
| `objectdensity` | `<density>` | Sets object population density; accepts byte values 31 through 127. |  |
| `objectgroup` | `<group>` | Sets/populates the current room's object group when group is positive. |  |
| `objectstats` |  | Reports per-group object placement attempts plus room failure and no-object totals. |  |
| `plants` | `<0\|1>` | Calls the plant/object decoration helper; any first char other than 0 enables it. |  |

### Player character

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `Player` | `<a\|b\|d\|i\|n\|p\|s\|w>` | Legacy player class/test helper; prefer the top-level class command for names, ids, and confirmation. | Legacy version of the top-level `class` command. |
| `playerspawn` | `<a\|b\|d\|i\|n\|p\|s\|w>` | Runs the native player-spawn test near player x+5/y using the selected class mode letter. | Blizzard developer test: spawns a second player-character unit about 5 tiles to your right, using the class letter (a Amazon, b Barbarian, d Druid, i Assassin, n Necromancer, p Paladin, s Sorceress, w Warlock). It isn't a playable character or a mercenary. Mostly for testing animations; save before using it. |
| `level` | `<level>` | Raises the player up to the class-clamped level by stepping Experience/LastExp through level-up side effects. |  |
| `experience` | `<amount>` | Adds the signed amount to the player's Experience stat. |  |
| `stat` | `<statName>,<amount>` | Sets an ItemStatCost stat from two comma-separated fields, always with layer/parameter 0; HP/mana stats 6..9 are shifted by 8. | Stat names are the `Stat` column in itemstatcost.txt, e.g. `stat strength,50`. |
| `statsup` |  | Runs the stat-up helper for stats 0..3 using 25 percent of stat 4's current value. |  |
| `resetstats` |  | Calls the native player stat reset helper. |  |
| `gold` | `<amount>` | Adds signed gold, normalizing through native cap/validity checks when needed. |  |
| `skillpoints` | `<amount>` | Grants unspent skill points when amount is positive. |  |
| `allskills` | `<count>` | Repeats the all-skills grant helper count times; count must be positive. |  |
| `skillbonus` | `<amount>` | Applies an item-style all-skills stat bonus to the player and sends a stat update. |  |
| `sklvl` | `<skillName>,<level>` | Looks up a skill by name and sets/adds it at the requested level. |  |
| `skadd` | `<skillName>[,<level>]` | Looks up a skill by name, adds it, and optionally sets its level. |  |
| `skdel` | `<skillName>` | Looks up a skill by name and sends the native level-0 delete update. |  |
| `resetskills` |  | Calls the native player skill reset helper. |  |
| `skillmax` | `<skillId> <maxLevel>` | Writes a new Skills.txt max level when skill id is valid and maxLevel is greater than 20. |  |
| `setmaxmana` | `<amount>` | Sets MaxMana to amount << 8, then fills current Mana to the new max. |  |
| `setmana` | `<amount>` | Alias for depletemana. |  |
| `depletemana` | `<amount>` | Sets current Mana to amount << 8, clamped between 0 and max mana. |  |
| `sethealth` | `<amount>` | Alias for depletehealth. |  |
| `depletehealth` | `<amount>` | Sets current HitPoints to amount << 8, clamped between 0 and max HitPoints. |  |
| `heal` |  | Legacy raw heal helper: sets current HitPoints to max HitPoints; prefer the top-level heal command. |  |
| `killme` |  | Kills the player unit through the native unit death helper. |  |
| `invincible` | `<0\|1>` | Sets the raw player no-damage/invincibility helper; prefer the top-level god command or ImGui toggle. |  |
| `god` | `[0\|1]` | Sets player no-damage, stamina cheat, and mana cheat; no argument toggles from the no-damage state. |  |
| `stamina` |  | Sets the infinite stamina cheat flag; prefer the ImGui stamina control or top-level god command. |  |
| `easykill` | `<0\|1>` | Toggles the native kill-cheat flag; prefer the ImGui kill cheat control. |  |
| `speedup` | `<amount>` | Sets VelocityPercent, AttackRate, and FasterCastRate to amount and sends stat updates. |  |
| `nokillbydamage` | `<0\|1>` | Toggles the raw no-kill-by-damage debug flag. |  |
| `nogethit` | `<0\|1>` | Toggles the raw no-get-hit reaction debug flag. |  |
| `expansion` | `<0\|1\|2>` | WARNING: appears to persistently change character version on save; 0=Classic, 1=LoD, 2=RotW. | Can permanently change the character's game version when you save. Avoid unless you're sure. |
| `save` | `<anything>` | Saves all players when any non-empty argument is supplied. | Needs any non-empty argument, e.g. `save 1`. |

### Mercenary

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `hireup` | `<xp>` | Adds parsed experience to the player's mercenary, or prints an error if xp is 0/no mercenary exists. |  |
| `hirelevel` | `<level>` | Sets/raises the player's mercenary level; valid range is 1 through 98. |  |
| `killhirable` |  | Finds the player's mercenary and kills it through the native unit death helper. |  |

### World, quests and travel

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `goto` | `<level>[,<x>[,<y>]]` | Warps to a level by name/id, optionally resolving the room from supplied x/y coordinates. | Example: `goto 1` warps to the Rogue Encampment. Level ids are rows in levels.txt. |
| `waypoints` |  | Unlocks every valid waypoint row for the current game version/difficulty. |  |
| `quests` |  | Completes quest progress through Act 5 Quest 6 for the player's current difficulty. |  |
| `questcontrol` | `<command>` | Runs the raw quest debug/control parser; examples: a5q6/e4 completes through Act 5 Quest 6, xN resets quest N. | Examples from the help text: `a5q6` or `e4` completes quests through Act 5 Quest 6; `xN` resets quest N. |
| `questdebug` | `<0\|1>` | Legacy raw quest debug toggle; prefer debug info [0\|1]. Only literal 0 or 1 is accepted. |  |
| `questfx` | `<0-19>` | Legacy quest effect tester; plays effect ids 0 through 19 and errors outside that range. |  |
| `questalert` |  | Legacy quest alert test that schedules a delayed SCMD_QUESTALERT notification payload. |  |
| `diabloclone` |  | Reads Diablo Clone/world-event state and forwards it to the event update helper. |  |
| `rain` | `<0\|1>` | Sends the client weather/debug packet; only first char 1 enables rain. |  |
| `freeze` | `<0\|1\|2>` | Sets the global freeze mode to 0, 1, or 2 based on the first argument character. |  |
| `video` | `<id>` | Sends a video/cinematic id to the player's client helper. |  |
| `seed` | `<seed>` | Sets game initSeed to atoi(arg), then writes the player save to a local buffer. | Changes the game seed. Avoid on a character you care about. |
| `inifussanimreplay` |  | Sets the Scroll of Inifuss animation replay flag; prefer the ImGui Quest Debug control. |  |

### Chronicle (collection log)

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `chronicleFill` | `[percent]` | Runs the unique, runeword, and set Chronicle discovery fillers with optional percent chance. |  |
| `chronicleFillUniques` | `[percent]` | Marks unique Chronicle entries discovered, with optional percent chance and client notifications. |  |
| `chronicleFillSets` | `[percent]` | Marks set Chronicle entries discovered with optional percent chance, skipping owned/stateful entries. |  |
| `chronicleFillRunewords` | `[percent]` | Marks runeword/rune Chronicle entries discovered with optional percent chance. |  |
| `chronicleWipe` |  | Calls the client Chronicle wipe/reset helper. |  |
| `chronicleRemoveUnique` | `<uniqueId>` | Sends a Chronicle remove request for unique discovery type 1. |  |
| `chronicleRemoveSet` | `<setId>` | Sends a Chronicle remove request for set discovery type 0. |  |
| `chronicleRemoveRune` | `<runeId>` | Sends a Chronicle remove request for rune/runeword discovery type 2. |  |

### Combat and damage testing

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `debugdamage` | `<damage>[,<type>[,<flags>]]` | Applies parsed debug damage/type/flags to the player/current unit; prefer the ImGui damage controls. |  |
| `debugdamageunit` | `<unitType>,<unitId>[,<damage>[,<type>[,<flags>]]]` | Finds a server unit by type/id and applies debug damage; missing damage defaults to 13. |  |
| `attackinfo` | `<level>` | Sets the Combat Log attack-info debug level. |  |
| `maxMissileDamage` | `<0\|1>` | Clears min-missile override and sets max-missile damage rolls from atoi(arg) != 0. |  |
| `minMissileDamage` | `<0\|1>` | Clears max-missile override and sets min-missile damage rolls from atoi(arg) != 0. |  |
| `fstorm` |  | Creates 25 hard-coded Firestorm-style missile/effect units in a 5x5 pattern around the player. |  |
| `pcloud` |  | Creates 49 hard-coded poison-cloud missile/effect units in a 7x7 pattern around the player. |  |
| `skillTestCleanup` |  | Removes current-room units/items matched by the skill-test cleanup filter. |  |
| `testtreasure` | `mon=<id>,num=<count>[,...]` | Runs treasure-drop tests, optionally dumps treasure records, and writes tab-separated results to a file. |  |
| `treasureroller` | `mon=<id>,rol=<rolls>,ech=<echo>[,...]` | Runs controlled treasure-roll tests and stores per-client roller results; mon, rol, and ech are required. |  |
| `treasureinfo` | `[level]` | Stores treasure-drop info level when supplied, or clears the treasure-info override with no argument. |  |

### Developer and debug tools

| Cheat | Usage | Description | Notes |
|---|---|---|---|
| `serverstate` |  | Broadcasts raw cheat state lines: cheats enabled, spawn mode, and save-cheat-items. |  |
| `debugpanel` |  | Toggles Blizzard's debug registry, initializing its mode-specific entries when enabled and clearing them when disabled. |  |
| `log` |  | Toggles Blizzard's AllLog window/open flag. |  |
| `bug` | `<summary>` | Legacy bug-report helper: captures a JPEG screenshot and bundles it with the supplied summary. |  |
| `monsterinfo` | `<0\|1>` | Sets target/monster debug tooltip output; prefer debug info [0\|1] or the ImGui toggle. |  |
| `pathcorrections` | `<0\|1>` | Sets the raw path-correction debug output flag. |  |
| `fakehostile` | `<0\|1>` | Sets the fake-hostile warning flag; prefer the ImGui Debug Settings toggle. |  |
| `widgetdebug` | `<0\|1>` | Sets the widget placement helper flag; prefer the ImGui Debug Settings toggle. |  |
| `mapdebug` | `<0\|1>` | Sets the automap tile highlight/debug flag; prefer the ImGui Automap Settings toggle. |  |
| `advancedstatsdebug` |  | Toggles advanced-stat tooltip debug lines; prefer debug info [0\|1] or the Advanced Stats UI. |  |
| `useoscursor` | `<0\|1>` | Sets the OS cursor fallback flag; prefer the ImGui Cursor Settings toggle. |  |
| `clearspritecache` | `<0\|1>` | Sets the clear-sprite-cache flag; prefer the ImGui Renderer Settings control. |  |
| `vfxlabels` | `<0\|1>` | Passes the parsed value to the VFX label toggle/helper. |  |
| `vfxslowmissile` | `<0\|1>` | Sets the raw slow-missile VFX debug flag. |  |
| `camerashakestart` | `<0\|1>` | Sets the raw camera-shake debug flag. |  |
| `texttest` |  | Sends a fixed test server-system-message packet to the player's client. |  |
| `endinteraction` |  | Calls the native end-interaction helper with zeroed interaction arguments. |  |
| `perfteststart` | `<type>` | Legacy performance-test helper: starts capture and passes the raw argument pointer. |  |
| `perfteststop` |  | Legacy performance-test helper: stops/finalizes capture. |  |
| `debugbreak` |  | Legacy debugger trap: immediately executes an int3 breakpoint. | Triggers a debugger breakpoint; without a debugger attached the game will likely crash. |
| `crash` |  | Calls the native intentional crash helper. | Crashes the game on purpose. |

## Where to find ids

| You need | File | Column |
|---|---|---|
| Item codes | armor.txt, weapons.txt, misc.txt | code |
| Unique item ids | uniqueitems.txt | *ID |
| Set item ids | setitems.txt | row |
| Monster ids | monstats.txt | `Id` (text code) or `*hcIdx` (number) |
| Super unique ids | superuniques.txt | `hcIdx` |
| Object ids | objects.txt | row or Name |
| Shrine ids | shrines.txt | row |
| Level ids | levels.txt | Id |
| Stat names | itemstatcost.txt | Stat |
| Skill names | skills.txt | skill |
| Cube recipe rows | cubemain.txt | row |

The original files are in `data/` in this repo.

## Boss spawn ids

Use these with `cheat monster`. Ids come from the game's `*hcIdx` column, **not** the row number in `monstats.txt`. The two match up to row 409, but a divider row ("Expansion") sits before the Lord of Destruction monsters, so every monster after it has an id one lower than its row. That's why Baal is **544**, not the row 545 you'd count in the file.

| Format | Use for |
|---|---|
| `cheat monster !<id>` | Act bosses and other regular monsters, by monstats id |
| `cheat monster super:<id>` | Super uniques, by superuniques id |
| `cheat mspawn <code>` | Any monster by its text code, e.g. `cheat mspawn baalcrab` |

Super uniques spawn once per game. Act bosses use their quest drop table the first time you kill them while the quest is unfinished.

### Act bosses

| Boss | Command | Code | Level (Normal / Nightmare / Hell) | Normal location (`cheat goto <id>`) |
|---|---|---|---|---|
| Andariel | `cheat monster !156` | andariel | 12 / 49 / 75 | Catacombs Level 4 (37) |
| Duriel | `cheat monster !211` | duriel | 22 / 55 / 88 | Duriel's Lair (73) |
| Mephisto | `cheat monster !242` | mephisto | 26 / 59 / 87 | Durance of Hate Level 3 (102) |
| Diablo | `cheat monster !243` | diablo | 40 / 62 / 94 | Chaos Sanctuary (108) |
| **Baal** | `cheat monster !544` | baalcrab | 60 / 75 / 99 | Worldstone Chamber (132) |

Don't use **543** (`baalthrone`). That's the Baal sitting on his throne during the wave event: it isn't killable and has no drop table.

### Endgame bosses

All are level 110.

| Boss | Command | Code | Drops |
|---|---|---|---|
| Uber Andariel (Lilith) | `cheat monster !707` | uberandariel | Key-portal boss (Matron's Den) |
| Uber Duriel | `cheat monster !708` | uberduriel | Key-portal boss (Forgotten Sands) |
| Uber Izual | `cheat monster !706` | uberizual | Key-portal boss (Furnace of Pain) |
| Uber Mephisto | `cheat monster !704` | ubermephisto | Uber Tristram |
| Uber Diablo | `cheat monster !705` | uberdiablo | Uber Tristram |
| Uber Baal | `cheat monster !709` | uberbaal | Uber Tristram |
| Diablo Clone | `cheat monster !333` | diabloclone | **Annihilus** |
| Colossal Ancient 1 (Talic) | `cheat monster !745` | colossal1 | Uber Ancients |
| Colossal Ancient 2 (Madawc) | `cheat monster !746` | colossal2 | Uber Ancients |
| Colossal Ancient 3 (Korlic) | `cheat monster !747` | colossal3 | Uber Ancients |

The **Hellfire Torch** drops from the Uber Tristram encounter as a whole, so spawning the three bosses separately may not give it. Uber Diablo in Hell is fire immune (110% fire res).

### Endgame materials: where to farm them

All odds below are per Hell kill, at `/players 1`, worked out from treasureclassex.txt. Raising the player count makes drops more likely to be an item rather than nothing, so these odds get better at higher player counts. "Terror zone" means the boss is killed while its area is terrorized (the game then uses its Desecrated drop table).

#### Pandemonium keys

Cube one of each key for a random portal to Matron's Den, Forgotten Sands or Furnace of Pain.

| Key | Item code | Farm | Spawn command | Per kill |
|---|---|---|---|---|
| Key of Terror | `pk1` | **The Countess** (Tower Cellar Level 5, Act 1) | `cheat monster super:6` | 1 in 14 |
| Key of Hate | `pk2` | **The Summoner** (Arcane Sanctuary, Act 2) | `cheat monster super:18` | 1 in 12 |
| Key of Destruction | `pk3` | **Nihlathak** (Halls of Vaught, Act 5) | `cheat monster super:60` | 1 in 13 |

Only Hell versions drop keys, and terror zones don't change the odds. Each boss drops its own key only.

#### Organs (body parts)

Each mini-Uber always drops its organ. Cube the three organs for the Uber Tristram portal (Uber Mephisto, Uber Diablo, Uber Baal, and the Hellfire Torch).

| Organ | Item code | Boss | Portal | Spawn command | Per kill |
|---|---|---|---|---|---|
| Diablo's Horn | `dhn` | Uber Andariel (Lilith) | Matron's Den | `cheat monster !707` | always |
| Baal's Eye | `bey` | Uber Duriel | Forgotten Sands | `cheat monster !708` | always |
| Mephisto's Brain | `mbr` | Uber Izual | Furnace of Pain | `cheat monster !706` | always |

#### Essences (Token of Absolution)

Cube one of each essence for a Token of Absolution (a full stat and skill respec).

| Essence | Item code | Farm | Spawn command | Per kill |
|---|---|---|---|---|
| Twisted Essence of Suffering | `tes` | **Duriel** (best) or Andariel | `cheat monster !211` / `!156` | Duriel about 60% (1 in 1.7), Andariel 1 in 6 |
| Charged Essence of Hatred | `ceh` | Mephisto | `cheat monster !242` | 1 in 9 |
| Burning Essence of Terror | `bet` | Diablo | `cheat monster !243` | 1 in 9 |
| Festering Essence of Destruction | `fed` | Baal | `cheat monster !544` | 1 in 9 |

Only the Hell act bosses drop essences.

#### Ancient statues (Colossal Ancients summon materials)

These are the "Uber Ancient Summon Material Act 1-5" items. Cube all five for the red portal to the Colossal Summit (the Colossal Ancients). Each statue drop is mostly its own act (18 in 20), with a small chance of a neighbouring act's statue.

| Statue | Item code | Boss | Spawn command | Normal | Terror zone |
|---|---|---|---|---|---|
| Act 1 | `ua1` | Andariel | `cheat monster !156` | 1 in 23 | 1 in 15 |
| Act 2 | `ua2` | **Duriel** | `cheat monster !211` | 1 in 9 | **1 in 5** |
| Act 3 | `ua3` | Mephisto | `cheat monster !242` | 1 in 28 | 1 in 14 |
| Act 4 | `ua4` | Diablo | `cheat monster !243` | 1 in 28 | 1 in 14 |
| Act 5 | `ua5` | Baal | `cheat monster !544` | 1 in 28 | 1 in 14 |

Statues only drop from the Hell act bosses. A terror zone roughly **doubles** the odds, so farm each boss while its act is terrorized. Andariel's statue drops even after her quest is done in Hell. Statues have no other use: the sunder charm upgrade recipes say "Summon Material" in their description, but their actual input is a Worldstone Shard.

#### Worldstone shards

Ingredient for the Reign of the Warlock sunder recipes: upgrading a Latent sunder charm, and making Virulent, Gelid, Magnetic, Incendiary, Breaching or Mystical magic items and charms.

| Shard | Item code | Used for |
|---|---|---|
| Western Worldstone Shard | `xa1` | Virulent (poison), incl. Virulent Rotting Fissure |
| Eastern Worldstone Shard | `xa2` | Gelid (cold), incl. Gelid Cold Rupture |
| Southern Worldstone Shard | `xa3` | Magnetic (lightning), incl. Magnetic Crack of the Heavens |
| Deep Worldstone Shard | `xa4` | Incendiary (fire), incl. Incendiary Flame Rift |
| Northern Worldstone Shard | `xa5` | Breaching (physical) and Mystical (magic) items and charms, Breaching Bone Break |
| Southern + Deep + Northern | `xa3` `xa4` `xa5` | Mystical Black Cleft (needs all three) |

Normal monsters never drop shards. In Hell:

| Source | Per kill | Which shard |
|---|---|---|
| **Heralds** (any act) | **about 1 in 5** | Any of the five, equally likely |
| Super uniques (for example Pindleskin) | about 1 in 10 | Weighted by act, see below |
| Unique (gold) monsters | about 1 in 21 | Weighted by act |
| Champions | about 1 in 22 | Weighted by act |

**Which shard each act favours** (champions, uniques and super uniques):

| Act | Most likely shard |
|---|---|
| Act 1 | Southern (29%) |
| Act 2 | Deep (29%) |
| Act 3 | Northern (31%) |
| Act 4 | Eastern (29%) |
| Act 5 | Western (29%) |

So for the **Deep Worldstone Shard** (Incendiary Flame Rift), farm **Act 2 Hell** champions and uniques, or Heralds. Terror zones don't change the shard odds for champions and uniques, but they're where Heralds spawn.

### Quest and other bosses

| Boss | Command | Code | Level (N / NM / H) |
|---|---|---|---|
| Blood Raven | `cheat monster !267` | bloodraven | 10 / 43 / 88 |
| Radament | `cheat monster !229` | radament | 16 / 49 / 83 |
| The Summoner | `cheat monster !250` | summoner | 18 / 55 / 80 |
| Izual | `cheat monster !256` | izual | 29 / 60 / 86 |
| Nihlathak | `cheat monster !526` | nihlathakboss | 65 / 70 / 92 |
| Griswold | `cheat monster !365` | griswold | 5 / 39 / 84 |
| The Smith | `cheat monster !402` | smith | 10 / 42 / 79 |
| Hephasto the Armorer | `cheat monster !409` | hephasto | 25 / 60 / 88 |
| Ancient Barbarian 1-3 (Arreat Summit) | `cheat monster !540` / `!541` / `!542` | ancientbarb1-3 | 37 / 68 / 87 |

### Super uniques

| Command | Super unique | Base monster | Act | Hell drop table |
|---|---|---|---:|---|
| `cheat monster super:0` | Bishibosh | fallenshaman1 | 1 | Act 1 (H) Super A |
| `cheat monster super:1` | Bonebreak | skeleton1 | 1 | Act 1 (H) Super A |
| `cheat monster super:2` | Coldcrow | cr_archer1 | 1 | Act 1 (H) Super A |
| `cheat monster super:3` | Rakanishu | fallen2 | 1 | Act 1 (H) Super B |
| `cheat monster super:4` | Treehead WoodFist | brute2 | 1 | Act 1 (H) Super B |
| `cheat monster super:5` | Griswold | griswold | 1 | Griswold (H) |
| `cheat monster super:6` | **The Countess** | corruptrogue3 | 1 | Countess (H) |
| `cheat monster super:7` | Pitspawn Fouldog | bighead2 | 1 | Act 1 (H) Super B |
| `cheat monster super:8` | Flamespike the Crawler | quillrat4 | 1 | Act 1 (H) Unique C |
| `cheat monster super:9` | Boneash | skmage_pois3 | 1 | Act 1 (H) Super C |
| `cheat monster super:10` | Radament | radament | 2 | Radament (H) |
| `cheat monster super:11` | Bloodwitch the Wild | pantherwoman1 | 2 | Act 2 (H) Super A |
| `cheat monster super:12` | Fangskin | clawviper3 | 2 | Act 2 (H) Super B |
| `cheat monster super:13` | Beetleburst | scarab2 | 2 | Act 2 (H) Super B |
| `cheat monster super:14` | Leatherarm | mummy2 | 2 | Act 2 (H) Super A |
| `cheat monster super:15` | Coldworm the Burrower | maggotqueen1 | 2 | Act 2 (H) Super B |
| `cheat monster super:16` | Fire Eye | sandraider3 | 2 | Act 2 (H) Super B |
| `cheat monster super:17` | Dark Elder | darkelder | 2 | Act 2 (H) Super B |
| `cheat monster super:18` | The Summoner | summoner | 2 | Summoner (H) |
| `cheat monster super:19` | Ancient Kaa the Soulless | unraveler3 | 2 | Act 2 (H) Super C |
| `cheat monster super:20` | The Smith | smith | 1 | Smith (H) |
| `cheat monster super:21` | Web Mage the Burning | arach4 | 3 | Act 3 (H) Super A |
| `cheat monster super:22` | Witch Doctor Endugu | fetishshaman4 | 3 | Act 3 (H) Super B |
| `cheat monster super:23` | Stormtree | thornhulk3 | 3 | Act 3 (H) Super B |
| `cheat monster super:24` | Sarina the Battlemaid | corruptrogue5 | 3 | Act 3 (H) Super B |
| `cheat monster super:25` | Icehawk Riftwing | batdemon3 | 3 | Act 3 (H) Super A |
| `cheat monster super:26` | Ismail Vilehand | councilmember1 | 3 | Council (H) |
| `cheat monster super:27` | Geleb Flamefinger | councilmember2 | 3 | Council (H) |
| `cheat monster super:28` | Bremm Sparkfist | councilmember3 | 3 | Council (H) |
| `cheat monster super:29` | Toorc Icefist | councilmember1 | 3 | Council (H) |
| `cheat monster super:30` | Wyand Voidfinger | councilmember2 | 3 | Council (H) |
| `cheat monster super:31` | Maffer Dragonhand | councilmember3 | 3 | Council (H) |
| `cheat monster super:32` | Winged Death | megademon3 | 4 | Act 4 (H) Super A |
| `cheat monster super:33` | The Tormentor | willowisp3 | 4 | Act 4 (H) Super A |
| `cheat monster super:34` | Taintbreeder | vilemother2 | 4 | Act 4 (H) Super A |
| `cheat monster super:35` | Riftwraith the Cannibal | regurgitator2 | 4 | Act 4 (H) Super A |
| `cheat monster super:36` | Infector of Souls | megademon3 | 4 | Act 4 (H) Super B |
| `cheat monster super:37` | Lord De Seis | doomknight3 | 4 | Act 4 (H) Super C |
| `cheat monster super:38` | Grand Vizier of Chaos | fingermage3 | 4 | Act 4 (H) Super B |
| `cheat monster super:39` | The Cow King | cowking | 1 | Cow King (H) |
| `cheat monster super:40` | Corpsefire | zombie1 | 1 | Act 1 (H) Super A |
| `cheat monster super:41` | Hephasto the Armorer (`The Feature Creep`) | hephasto | 4 | Haphesto (H) |
| `cheat monster super:42` | **Shenk the Overseer (`Siege Boss`)** | overseer1 | 5 | Act 5 (H) Super A |
| `cheat monster super:43` | Talic (Ancient) (`Ancient Barbarian 1`) | ancientbarb1 | 5 | – |
| `cheat monster super:44` | Madawc (Ancient) (`Ancient Barbarian 2`) | ancientbarb2 | 5 | – |
| `cheat monster super:45` | Korlic (Ancient) (`Ancient Barbarian 3`) | ancientbarb3 | 5 | – |
| `cheat monster super:46` | Axe Dweller | bloodlord3 | 5 | Act 5 (H) Super C |
| `cheat monster super:47` | Bonesaw Breaker | reanimatedhorde2 | 5 | Act 5 (H) Super A |
| `cheat monster super:48` | Dac Farren | imp3 | 5 | Act 5 (H) Super B |
| `cheat monster super:49` | Eldritch the Rectifier (`Megaflow Rectifier`) | minion1 | 5 | Act 5 (H) Super A |
| `cheat monster super:50` | Eyeback the Unleashed (`Eyeback Unleashed`) | deathmauler1 | 5 | Act 5 (H) Super A |
| `cheat monster super:51` | Thresh Socket (`Threash Socket`) | siegebeast3 | 5 | Act 5 (H) Super Cx |
| `cheat monster super:52` | **Pindleskin** | reanimatedhorde5 | 5 | Act 5 (H) Super Cx |
| `cheat monster super:53` | Snapchip Shatter | frozenhorror1 | 5 | Act 5 (H) Super C |
| `cheat monster super:54` | Anodized Elite | succubus4 | 5 | Act 5 (H) Super C |
| `cheat monster super:55` | Vinvear Molech | succubuswitch2 | 5 | Act 5 (H) Super A |
| `cheat monster super:56` | Sharptooth Slayer (`Sharp Tooth Sayer`) | overseer3 | 5 | Act 5 (H) Super B |
| `cheat monster super:57` | Magma Torquer | imp5 | 5 | Act 5 (H) Super C |
| `cheat monster super:58` | Blaze Ripper | deathmauler5 | 5 | Act 5 (H) Super C |
| `cheat monster super:59` | Frozenstein | snowyeti4 | 5 | Act 5 (H) Super C |
| `cheat monster super:60` | **Nihlathak (`Nihlathak Boss`)** | nihlathakboss | 5 | Nihlathak (H) |
| `cheat monster super:61` | Colenzo the Annihilator (Baal wave 1) (`Baal Subject 1`) | fallenshaman5 | 5 | Act 5 (H) Champ C |
| `cheat monster super:62` | Achmel the Cursed (Baal wave 2) (`Baal Subject 2`) | unraveler5 | 5 | Act 5 (H) Champ C |
| `cheat monster super:63` | Bartuc the Bloody (Baal wave 3) (`Baal Subject 3`) | baalhighpriest | 5 | Act 5 (H) Champ C |
| `cheat monster super:64` | Ventar the Unholy (Baal wave 4) (`Baal Subject 4`) | venomlord | 5 | Act 5 (H) Champ C |
| `cheat monster super:65` | Lister the Tormentor (Baal wave 5) (`Baal Subject 5`) | baalminion1 | 5 | Act 5 (H) Champ C |

All 66 super uniques (ids 0-65) from superuniques.txt, by `hcIdx` (the file's Expansion divider row has no id, so these are already correct). Confirmed in-game: `super:6` (The Countess). Names in brackets are the file's row key when the in-game name differs. Super uniques spawn with their minions, once per game when found naturally; the Ancients and Baal's waves have special scripted behaviour, so spawning them elsewhere may act oddly.

### Heralds

Heralds are the Reign of the Warlock elite monsters that spawn in Terror (Desecrated) Zones. In Hell they are the only source of the **Latent sunder charms**, such as Latent Flame Rift.

| Command | Arguments | Notes |
|---|---|---|
| `cheat heraldspawn` | `<monsterId>` | Spawns a Herald version of that monster at you. Use the monster's `*hcIdx` id, the same number as `cheat monster !<id>`. The cheat checks the level first, so it may only work in an area where Heralds can appear. Not tested in-game. |
| `cheat setheraldtier` | `<tier>` | Sets the Herald tier, clamped to the current cap. Higher tiers are stronger Heralds. |
| `cheat heraldsettokens` | `<tokens>` | Sets Herald tokens, clamped to the current cap. Tokens are from the older (pre-3.2) Herald system; in 3.3 Heralds spawn from kill progress instead, so this likely has little effect. |

**How Heralds spawn in 3.3:** since patch 3.2, there are no tokens to collect. Killing monsters in an active Hell Terror Zone builds progress, and once enough progress has built up since the last Herald, the chance of a new one starts rising. Defeating Heralds raises the tier, up to tier 5 (Herald of Terror), and higher tiers have better rewards. The loader's **Desecrated Zones** debug window (`debug tools`) shows current progress, the tier, and buttons to spawn a Herald or change the tier. Messages you'll see: "You draw the Ire of a Herald!" and "A Herald is hunting you in ...!".

A monster can be a Herald unless its `CannotHerald` flag is set in monstats.txt. Of 752 monster rows, **422** can be Heralds. Unique bosses such as Andariel or the Countess can't. A spawned Herald may not use the normal Herald drop table, so for real Latent sunder charm drops, farm Heralds in Hell Terror Zones.

**Herald-eligible monsters in good Hell farming areas:**

| Area | Area level | Monsters (id) |
|---|---:|---|
| Mausoleum | 85 | Skeleton `!0`, HungryDead `!6` |
| Stony Field | 68 | Skeleton `!0`, HungryDead `!6`, FoulCrow `!15`, MoonClan `!53`, DarkRanger `!160` |
| Moo Moo Farm | 81 | Hell Bovine `!391` |
| Tower Cellar Level 5 | 79 | Devilkin `!21`, Ghost `!38`, BloodClan `!55`, DarkArcher `!162` |
| Catacombs Level 4 | 73 | Ghoul `!7`, Afflicted `!10` |
| Stony Tomb Level 1 | 85 | Horror `!4`, DungSoldier `!91`, BurningDeadMage `!389` |
| Maggot Lair Level 3 | 85 | BlackLocusts `!88`, SandWarrior `!92`, Scarab `!93` |
| Ancient Tunnels | 85 | PlagueBearer `!9`, Invader `!31`, Embalmed `!98`, HorrorMage `!390` |
| Lower Kurast | 80 | DoomApe `!51`, TreeLurker `!81`, HellBuzzard `!112`, Zakarumite `!235` |
| Travincal | 82 | Heirophant `!240`, NightLord `!132` |
| Durance of Hate Level 3 | 83 | BloodLord `!134`, Undead StygianDoll `!216` |
| River of Flame | 85 | Urdar `!189`, Grotesque `!300`, Strangler `!305`, MawFiend `!309`, AbyssKnight `!311`, VenomLord `!362` |
| Chaos Sanctum | 85 | StormCaster `!306`, OblivionKnight `!312`, VenomLord `!362` |
| Halls of Vaught | 84 | IceSpawn `!458`, Hell Temptress `!472`, Putrid Defiler1 `!546` |
| Throne of Destruction | 85 | Blood Lord5 `!510`, StygianFury `!476` |

<details>
<summary>All 422 Herald-eligible monsters, by act</summary>

**Act 1:** Skeleton (skeleton1) `0`, Returned (skeleton2) `1`, BoneWarrior (skeleton3) `2`, Zombie (zombie1) `5`, HungryDead (zombie2) `6`, Afflicted (bighead1) `10`, Tainted (bighead2) `11`, Misshapen (bighead3) `12`, Disfigured (bighead4) `13`, FoulCrow (foulcrow1) `15`, BloodHawk (foulcrow2) `16`, Fallen (fallen1) `19`, Carver (fallen2) `20`, Devilkin (fallen3) `21`, DarkOne (fallen4) `22`, Brute (brute2) `24`, Yeti (brute3) `25`, GargantuanBeast (brute1) `28`, Ghost (wraith1) `38`, Wraith (wraith2) `39`, DarkHunter (corruptrogue1) `43`, VileHunter (corruptrogue2) `44`, DarkStalker (corruptrogue3) `45`, BlackRogue (corruptrogue4) `46`, MoonClan (goatman1) `53`, NightClan (goatman2) `54`, BloodClan (goatman3) `55`, DeathClan (goatman5) `57`, FallenShaman (fallenshaman1) `58`, CarverShaman (fallenshaman2) `59`, DevilkinShaman (fallenshaman3) `60`, DarkShaman (fallenshaman4) `61`, QuillRat (quillrat1) `63`, SpikeFiend (quillrat2) `64`, ThornBeast (quillrat3) `65`, RazorSpine (quillrat4) `66`, TombViper (clawviper1) `73`, Arach (arach1) `122`, Banished (vampire5) `135`, RatMan (fetish1) `141`, DarkRanger (cr_archer1) `160`, VileArcher (cr_archer2) `161`, DarkArcher (cr_archer3) `162`, BlackArcher (cr_archer4) `163`, DarkSpearwoman (cr_lancer1) `165`, VileLancer (cr_lancer2) `166`, DarkLancer (cr_lancer3) `167`, BlackLancer (cr_lancer4) `168`, SkeletonArcher (sk_archer1) `170`, ReturnedArcher (sk_archer2) `171`, BoneArcher (sk_archer3) `172`, Undead RatMan (bonefetish1) `212`, ReturnedMage (skmage_pois1) `274`, BoneMage (skmage_pois2) `275`, RatManShaman (fetishshaman1) `278`, ReturnedMage (skmage_cold1) `379`, BoneMage (skmage_cold2) `380`, ReturnedMage (skmage_fire1) `383`, BoneMage (skmage_fire2) `384`, ReturnedMage (skmage_ltng1) `387`, BoneMage (skmage_ltng2) `388`, RatMan (fetishblow1) `396`

**Act 2:** BurningDead (skeleton4) `3`, Horror (skeleton5) `4`, Ghoul (zombie3) `7`, PlagueBearer (zombie5) `9`, BlackRaptor (foulcrow3) `17`, Crusher (brute4) `26`, SandRaider (sandraider1) `29`, Marauder (sandraider2) `30`, Invader (sandraider3) `31`, Specter (wraith3) `40`, Apparition (wraith4) `41`, DuneBeast (baboon1) `48`, RockDweller (baboon2) `49`, HellClan (goatman4) `56`, ClawViper (clawviper2) `74`, Salamander (clawviper3) `75`, SandLeaper (sandleaper1) `78`, CaveLeaper (sandleaper2) `79`, TombCreeper (sandleaper3) `80`, Huntress (pantherwoman1) `83`, SaberCat (pantherwoman2) `84`, NightTiger (pantherwoman3) `85`, HellCat (pantherwoman4) `86`, Itchies (swarm1) `87`, BlackLocusts (swarm2) `88`, DungSoldier (scarab1) `91`, SandWarrior (scarab2) `92`, Scarab (scarab3) `93`, SteelWeevil (scarab4) `94`, DriedCorpse (mummy1) `96`, Decayed (mummy2) `97`, Embalmed (mummy3) `98`, HollowOne (unraveler1) `101`, Guardian (unraveler2) `102`, Unraveler (unraveler3) `103`, CarrionBird (vulture1) `110`, UndeadScavenger (vulture2) `111`, SandFisher (arach2) `123`, GhoulLord (vampire1) `131`, DesertWing (batdemon1) `136`, Fiend (batdemon2) `137`, BurningDeadArcher (sk_archer4) `173`, HorrorArcher (sk_archer5) `174`, Blunderbore (blunderbore1) `186`, Gorbelly (blunderbore2) `187`, Mauler (blunderbore3) `188`, BurningDeadMage (skmage_pois3) `276`, HorrorMage (skmage_pois4) `277`, Slinger (slinger1) `373`, SpearCat (slinger2) `374`, NightSlinger (slinger3) `375`, HellSlinger (slinger4) `376`, HorrorMage (skmage_cold4) `382`, BurningDeadMage (skmage_fire3) `385`, HorrorMage (skmage_fire4) `386`, BurningDeadMage (skmage_ltng3) `389`, HorrorMage (skmage_ltng4) `390`, SpearCat (slinger5) `394`, NightSlinger (slinger6) `395`, HorrorMage (skmage_pois5) `625`, HorrorMage (skmage_pois6) `626`, BoneWarrior (skeleton6) `648`, Returned (skeleton7) `649`, PlagueBearer (darkelder) `736`

**Act 3:** DrownedCarcass (zombie4) `8`, CloudStalker (foulcrow4) `18`, WailingBeast (brute5) `27`, Infidel (sandraider4) `32`, DarkShape (wraith5) `42`, FleshHunter (corruptrogue5) `47`, JungleHunter (baboon3) `50`, DoomApe (baboon4) `51`, TempleGuard (baboon5) `52`, JungleUrchin (quillrat5) `67`, PitViper (clawviper4) `76`, SerpentMagus (clawviper5) `77`, TreeLurker (sandleaper4) `81`, PlagueBugs (swarm3) `89`, HellSwarm (swarm4) `90`, AlbinoRoach (scarab5) `95`, PreservedDead (mummy4) `99`, Cadaver (mummy5) `100`, Horadrim Ancient (unraveler4) `104`, HellBuzzard (vulture3) `112`, WingedNightmare (vulture4) `113`, Sucker (mosquito1) `114`, Feeder (mosquito2) `115`, BloodHook (mosquito3) `116`, BloodWing (mosquito4) `117`, Gloam (willowisp1) `118`, SwampGhost (willowisp2) `119`, BurningSoul (willowisp3) `120`, BlackSoul (willowisp4) `121`, PoisonSpinner (arach3) `124`, FlameSpider (arach4) `125`, SpiderMagus (arach5) `126`, ThornedHulk (thornhulk1) `127`, BrambleHulk (thornhulk2) `128`, Thrasher (thornhulk3) `129`, NightLord (vampire2) `132`, DarkLord (vampire3) `133`, BloodLord (vampire4) `134`, Gloombat (batdemon3) `138`, BloodDiver (batdemon4) `139`, DarkFamiliar (batdemon5) `140`, Fetish (fetish2) `142`, Flayer (fetish3) `143`, SoulKiller (fetish4) `144`, StygianDoll (fetish5) `145`, FleshArcher (cr_archer5) `164`, FleshLancer (cr_lancer5) `169`, Undead Fetish (bonefetish2) `213`, Undead Flayer (bonefetish3) `214`, Undead SoulKiller (bonefetish4) `215`, Undead StygianDoll (bonefetish5) `216`, Zakarumite (zealot1) `235`, Faithful (zealot2) `236`, Zealot (zealot3) `237`, Sexton (cantor1) `238`, Cantor (cantor2) `239`, Heirophant (cantor3) `240`, Heirophant (cantor4) `241`, FetishShaman (fetishshaman2) `279`, FlayerShaman (fetishshaman3) `280`, SoulKillerShaman (fetishshaman4) `281`, StygianDollShaman (fetishshaman5) `282`, NightMarauder (baboon6) `295`, Council Member (councilmember1) `345`, Council Member (councilmember2) `346`, Council Member (councilmember3) `347`, Fetish (fetishblow2) `397`, Flayer (fetishblow3) `398`, SoulKiller (fetishblow4) `399`, StygianDoll (fetishblow5) `400`, RatMan (fetish11) `407`, Gloombat (batdemon6) `650`, Fiend (batdemon7) `651`, Scarab (scarab6) `654`, SteelWeevil (scarab7) `655`, Flayer (fetish6) `656`, StygianDoll (fetish7) `657`, SoulKiller (fetish8) `658`, Flayer (fetishblow6) `659`, StygianDoll (fetishblow7) `660`, SoulKiller (fetishblow8) `661`, FlayerShaman (fetishshaman6) `662`, StygianDollShaman (fetishshaman7) `663`, SoulKillerShaman (fetishshaman8) `664`, TempleGuard (baboon7) `665`, TempleGuard (baboon8) `666`, Zealot (zealot4) `671`, Zealot (zealot5) `672`, Heirophant (cantor5) `673`, Heirophant (cantor6) `674`, Arach (arach6) `685`, Undead StygianDoll (bonefetish6) `690`, Undead SoulKiller (bonefetish7) `691`, BloodLord (vampire6) `695`, GhoulLord (vampire7) `696`, DarkLord (vampire8) `697`, Cadaver (mummy6) `703`, HellSwarm (swarm5) `715`, Arach (arach7) `717`, SteelWeevil (scarab8) `718`, FleshHunter (corruptrogue6) `721`

**Act 4:** Damned (bighead5) `14`, Assailant (sandraider5) `33`, RazorPitDemon (sandleaper5) `82`, Spikefist (thornhulk4) `130`, Urdar (blunderbore4) `189`, FleshSpawner (vilemother1) `298`, StygianHag (vilemother2) `299`, Grotesque (vilemother3) `300`, Groper (fingermage1) `304`, Strangler (fingermage2) `305`, StormCaster (fingermage3) `306`, Corpulent (regurgitator1) `307`, CorpseSpitter (regurgitator2) `308`, MawFiend (regurgitator3) `309`, DoomKnight (doomknight1) `310`, AbyssKnight (doomknight2) `311`, OblivionKnight (doomknight3) `312`, Balrog (megademon1) `360`, PitLord (megademon2) `361`, VenomLord (megademon3) `362`, Hell Bovine (hellbovine) `391`, Grotesque (vilemother4) `675`, FleshSpawner (vilemother5) `676`, WorldKiller (sandmaggot6) `679`, Balrog (megademon4) `686`, PitLord (megademon5) `687`, Strangler (fingermage4) `692`, StormCaster (fingermage5) `693`, MawFiend (regurgitator4) `694`, DoomKnight (dkfig1) `699`, DoomKnight (dkfig2) `700`, OblivionKnight (dkmag1) `701`, OblivionKnight (dkmag2) `702`, OblivionKnight (dkmag3) `713`, WorldKiller (sandmaggot7) `716`, Hell Bovine (cowking) `735`

**Act 5:** WarpedFallen (fallen5) `23`, WarpedShaman (fallenshaman5) `62`, Baal Subject Mummy (unraveler5) `105`, BaalColdMage (skmage_cold3) `381`, RotWalker (reanimatedhorde1) `436`, ReanimatedHorde (reanimatedhorde2) `437`, ProwlingDead (reanimatedhorde3) `438`, UnholyCorpse (reanimatedhorde4) `439`, DefiledWarrior (reanimatedhorde5) `440`, Siege Beast (siegebeast1) `441`, CrushBiest (siegebeast2) `442`, BloodBringer (siegebeast3) `443`, GoreBearer (siegebeast4) `444`, DeamonSteed (siegebeast5) `445`, SnowYeti1 (snowyeti1) `446`, SnowYeti2 (snowyeti2) `447`, SnowYeti3 (snowyeti3) `448`, SnowYeti4 (snowyeti4) `449`, Minionexp (minion1) `453`, Slayerexp (minion2) `454`, IceBoar (minion3) `455`, FireBoar (minion4) `456`, HellSpawn (minion5) `457`, IceSpawn (minion6) `458`, GreaterHellSpawn (minion7) `459`, GreaterIceSpawn (minion8) `460`, Succubusexp (succubus1) `469`, VileTemptress (succubus2) `470`, StygianHarlot (succubus3) `471`, Hell Temptress (succubus4) `472`, Blood Temptress (succubus5) `473`, Dominus (succubuswitch1) `474`, VileWitch (succubuswitch2) `475`, StygianFury (succubuswitch3) `476`, Blood Witch (succubuswitch4) `477`, Hell Witch (succubuswitch5) `478`, OverSeer (overseer1) `479`, Lasher (overseer2) `480`, OverLord (overseer3) `481`, BloodBoss (overseer4) `482`, HellWhip (overseer5) `483`, Imp1 (imp1) `492`, Imp2 (imp2) `493`, Imp3 (imp3) `494`, Imp4 (imp4) `495`, Imp5 (imp5) `496`, Frozen Horror1 (frozenhorror1) `501`, Frozen Horror2 (frozenhorror2) `502`, Frozen Horror3 (frozenhorror3) `503`, Frozen Horror4 (frozenhorror4) `504`, Frozen Horror5 (frozenhorror5) `505`, Blood Lord1 (bloodlord1) `506`, Blood Lord2 (bloodlord2) `507`, Blood Lord3 (bloodlord3) `508`, Blood Lord4 (bloodlord4) `509`, Blood Lord5 (bloodlord5) `510`, Death Mauler1 (deathmauler1) `529`, Death Mauler2 (deathmauler2) `530`, Death Mauler3 (deathmauler3) `531`, Death Mauler4 (deathmauler4) `532`, Death Mauler5 (deathmauler5) `533`, Putrid Defiler1 (putriddefiler1) `546`, Putrid Defiler2 (putriddefiler2) `547`, Putrid Defiler3 (putriddefiler3) `548`, Putrid Defiler4 (putriddefiler4) `549`, Putrid Defiler5 (putriddefiler5) `550`, VenomLord (venomlord) `558`, Baals Minion (baalminion1) `571`, Baals Minion (baalminion2) `572`, Baals Minion (baalminion3) `573`, BurningDeadArcher (sk_archer6) `575`, BoneArcher (sk_archer7) `576`, BurningDeadArcher (sk_archer8) `577`, ReturnedArcher (sk_archer9) `578`, HorrorArcher (sk_archer10) `579`, Afflicted (bighead6) `580`, Tainted (bighead7) `581`, Misshapen (bighead8) `582`, Disfigured (bighead9) `583`, Damned (bighead10) `584`, MoonClan (goatman6) `585`, NightClan (goatman7) `586`, HellClan (goatman8) `587`, BloodClan (goatman9) `588`, DeathClan (goatman10) `589`, FoulCrow (foulcrow5) `590`, BloodHawk (foulcrow6) `591`, BlackRaptor (foulcrow7) `592`, CloudStalker (foulcrow8) `593`, ClawViper (clawviper6) `594`, PitViper (clawviper7) `595`, Salamander (clawviper8) `596`, TombViper (clawviper9) `597`, SerpentMagus (clawviper10) `598`, Marauder (sandraider6) `599`, Infidel (sandraider7) `600`, SandRaider (sandraider8) `601`, Invader (sandraider9) `602`, Assailant (sandraider10) `603`, Death Mauler1 (deathmauler6) `604`, QuillRat (quillrat6) `605`, SpikeFiend (quillrat7) `606`, RazorSpine (quillrat8) `607`, CarrionBird (vulture5) `608`, ThornedHulk (thornhulk5) `609`, Slinger (slinger7) `610`, Slinger (slinger8) `611`, Slinger (slinger9) `612`, VileArcher (cr_archer6) `613`, DarkArcher (cr_archer7) `614`, VileLancer (cr_lancer6) `615`, DarkLancer (cr_lancer7) `616`, BlackLancer (cr_lancer8) `617`, Blunderbore (blunderbore5) `618`, Mauler (blunderbore6) `619`, ReturnedMage (skmage_fire5) `620`, BurningDeadMage (skmage_fire6) `621`, ReturnedMage (skmage_ltng5) `622`, HorrorMage (skmage_ltng6) `623`, BoneMage (skmage_cold5) `624`, Huntress (pantherwoman5) `627`, SaberCat (pantherwoman6) `628`, CaveLeaper (sandleaper6) `629`, TombCreeper (sandleaper7) `630`, Ghost (wraith6) `631`, Wraith (wraith7) `632`, Specter (wraith8) `633`, Succubusexp (succubus6) `634`, Hell Temptress (succubus7) `635`, Dominus (succubuswitch6) `636`, Hell Witch (succubuswitch7) `637`, VileWitch (succubuswitch8) `638`, Gloam (willowisp5) `639`, BlackSoul (willowisp6) `640`, BurningSoul (willowisp7) `641`, Carver (fallen6) `642`, Devilkin (fallen7) `643`, DarkOne (fallen8) `644`, CarverShaman (fallenshaman6) `645`, DevilkinShaman (fallenshaman7) `646`, DarkShaman (fallenshaman8) `647`, Blood Lord1 (bloodlord6) `652`, Blood Lord4 (bloodlord7) `653`, Guardian (unraveler6) `667`, Unraveler (unraveler7) `668`, Horadrim Ancient (unraveler8) `669`, Horadrim Ancient (unraveler9) `670`, Slayerexp (minion9) `682`, HellSpawn (minion10) `683`, GreaterHellSpawn (minion11) `684`, Imp1 (imp6) `688`, Imp4 (imp7) `689`, UnholyCorpse (reanimatedhorde6) `698`, Imp4 (imp8) `714`, Hell Temptress (succubus8) `719`, VileWitch (succubuswitch9) `720`, DarkArcher (cr_archer8) `722`, BlackLancer (cr_lancer9) `723`, HellWhip (overseer6) `724`

</details>

## Rune farming

Odds are calculated from treasureclassex.txt and are vanilla drop rates; the Perfect Drops mod doesn't change drops. They assume a single player (`/players 1`). Raising the player count makes drops more likely to land on an item rather than nothing.

### The Countess

`cheat monster super:6`, or `cheat goto 25` (Tower Cellar Level 5). She spawns once per game.

On top of her normal item drops, she rolls her **rune table 3 times**. Each roll gives nothing 25% of the time. That averages **2.25 runes per kill**; 0 runes happens 1.6% of the time, 1 rune 14%, 2 or 3 runes 42% each.

| # | Rune | Normal | Nightmare | Hell | At least one per Hell kill |
|---:|---|---:|---:|---:|---:|
| 1 | El | 3.75% | 1.84% | 1.74% | 5.14% |
| 2 | Eld | 2.50% | 1.23% | 1.16% | 3.45% |
| 3 | Tir | 9.38% | 4.60% | 4.36% | 12.52% |
| 4 | Nef | 6.25% | 3.07% | 2.91% | 8.47% |
| 5 | Eth | 13.13% | 6.44% | 6.11% | 17.22% |
| 6 | Ith | 8.75% | 4.29% | 4.07% | 11.72% |
| 7 | Tal | 18.75% | 9.20% | 8.72% | 23.95% |
| 8 | Ral | 12.50% | 6.13% | 5.81% | 16.45% |
| 9 | Ort | – | 9.20% | 8.72% | 23.95% |
| 10 | Thul | – | 6.13% | 5.81% | 16.45% |
| 11 | Amn | – | 7.11% | 6.74% | 18.89% |
| 12 | Sol | – | 4.74% | 4.49% | 12.88% |
| 13 | Shael | – | 4.26% | 4.04% | 11.65% |
| 14 | Dol | – | 2.84% | 2.70% | 7.87% |
| 15 | Hel | – | 2.37% | 2.25% | 6.59% |
| 16 | Io | – | 1.58% | 1.50% | 4.43% |
| 17 | Lum | – | – | 1.19% | 3.52% |
| 18 | Ko | – | – | 0.79% | 2.35% |
| 19 | Fal | – | – | 0.61% | 1.82% |
| 20 | Lem | – | – | 0.41% | 1.21% |
| 21 | Pul | – | – | 0.31% | 0.92% |
| 22 | Um | – | – | 0.21% | 0.62% |
| 23 | Mal | – | – | 0.21% | 0.63% |
| 24 | Ist | – | – | 0.14% | 0.42% |

Odds are per rune roll; she gets 3 rolls. Her rune table tops out at **Ral (#8) in Normal, Io (#16) in Nightmare and Ist (#24) in Hell**. In Hell, her regular item drops can also contain runes up to Lo (#28), but very rarely (about 1 in 20,000 to 46,000 kills for Gul through Lo).

### Runes the Countess can't drop

**Sur (#29) and above never drop from the Countess**, and Gul through Lo are far rarer from her than from bosses. Per-kill odds by source:

| Source | Ist (#24) | Gul (#25) | Vex (#26) | Ohm (#27) | Lo (#28) | Sur (#29) | Ber (#30) | Jah (#31) | Cham (#32) | Zod (#33) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hell Countess | 1 in 236 | 1 in 21,434 | 1 in 32,150 | 1 in 30,519 | 1 in 45,779 | – | – | – | – | – |
| Hell Andariel (quest) | 1 in 9,965 | 1 in 9,422 | 1 in 14,133 | 1 in 13,416 | 1 in 20,124 | – | – | – | – | – |
| Hell Mephisto | 1 in 20,897 | 1 in 19,758 | 1 in 29,638 | 1 in 28,134 | 1 in 42,201 | 1 in 38,042 | 1 in 57,063 | 1 in 51,097 | 1 in 76,646 | – |
| Hell Mephisto (quest) | 1 in 16,956 | 1 in 16,033 | 1 in 24,049 | 1 in 22,829 | 1 in 34,243 | 1 in 30,868 | 1 in 46,303 | 1 in 41,462 | 1 in 62,193 | – |
| Hell Diablo / Baal | 1 in 20,901 | 1 in 19,762 | 1 in 29,643 | 1 in 28,139 | 1 in 42,209 | 1 in 38,049 | 1 in 57,074 | 1 in 51,107 | 1 in 76,661 | 1 in 200,068 |
| Hell Diablo / Baal (quest) | 1 in 16,959 | 1 in 16,036 | 1 in 24,054 | 1 in 22,833 | 1 in 34,249 | 1 in 30,874 | 1 in 46,312 | 1 in 41,470 | 1 in 62,205 | 1 in 162,341 |
| Hell Nihlathak | 1 in 20,399 | 1 in 19,288 | 1 in 28,932 | 1 in 27,464 | 1 in 41,196 | 1 in 37,136 | 1 in 55,704 | 1 in 49,881 | 1 in 74,821 | 1 in 195,267 |
| Hell Pindleskin | 1 in 33,961 | 1 in 32,111 | 1 in 48,167 | 1 in 46,711 | 1 in 70,067 | 1 in 63,162 | 1 in 94,743 | 1 in 84,838 | 1 in 127,257 | 1 in 332,114 |
| Hell Herald (Act 5) | 1 in 10,912 | 1 in 10,317 | 1 in 15,476 | 1 in 14,691 | 1 in 22,036 | 1 in 19,865 | 1 in 29,797 | 1 in 26,682 | 1 in 40,022 | 1 in 104,450 |
| Hell Cow (each) | 1 in 267,529 | 1 in 252,957 | 1 in 379,436 | 1 in 360,182 | 1 in 540,273 | 1 in 487,033 | 1 in 730,549 | 1 in 654,171 | 1 in 981,256 | 1 in 2,560,876 |

**Takeaways:**
- **Lem through Ist (#20-24):** the **Hell Countess** is by far the best, at about 1 in 81 (Lem) to 1 in 236 (Ist) kills.
- **Gul through Lo (#25-28):** **Hell Andariel (quest)** and **Act 5 Heralds** are best per kill, then the act bosses.
- **Sur through Cham (#29-32):** Hell Mephisto, Diablo, Baal, Nihlathak, Pindleskin and Heralds. **Ber is about 1 in 46,000 from quest bosses** and 1 in 30,000 from Act 5 Heralds.
- **Zod (#33):** only Hell Diablo, Baal, Nihlathak, Pindleskin and Heralds. Hell Mephisto can't drop it.
- **Quest versions** (the first kill while that quest is unfinished) are about 20% better than the normal versions.
- **Cows** have poor per-kill odds, but a Cow Level has hundreds of them, so a full clear adds up.

**Cube upgrades** (vanilla recipes):

| Upgrade | Recipe |
|---|---|
| El (#1) up to Thul (#10) | 3 of the rune below, no gem |
| Amn (#11) up to Pul (#21) | 3 of the rune below + 1 chipped or flawed gem |
| Um (#22) up to Zod (#33) | **2** of the rune below + 1 gem (flawed for Um, standard for Mal to Lo, flawless for Sur to Zod) |

From Um up, each upgrade only needs 2 runes, so **2 Sur + 1 Flawless Amethyst = Ber**. Farming the Countess for Lem to Ist and cubing upward is a realistic route to the mid-high runes.

## Affix reference: charms, amulets and rings

Every prefix and suffix that can roll on charms, amulets and rings, for use with the item spawner. Generated from `data-perfect/magicprefix.txt` and `magicsuffix.txt`.

Only affixes that can actually roll in D2R are listed. The files also contain old Classic Diablo II rows (version 0, frequency 0), such as Prismatic Id 63 with +25 all res. The game never picks them, so they're left out here.

| Column | Meaning |
|---|---|
| **Spawner Id** | The id D2RLoader's item spawner uses. It's the Cube Id minus 1 for every affix after the file's "Expansion" divider row (prefix row 118, suffix row 114), the same shift as the monster ids. Confirmed for Prismatic (spawner 330, cube 331). |
| **Cube Id** | Row number in the file, counting the first data row as 0. The cube's `pre=` / `suf=` uses this, and so do your working charm recipes. |
| **Item level** | Minimum item level for this affix to roll |
| **Max level** | Highest item level it can still roll on, if limited |
| **Rare?** | Whether it can roll on rare items. "no" means magic-only. Ignore this column for charms: charms are always magic. |
| **Group** | Affixes in the same group can't appear together on one item |
| **Freq** | Roll weight. Higher means it shows up more often. |
| **Stats (mod max)** | The value with the Perfect Drops mod, which always rolls the max |
| **Vanilla range** | The unmodded roll range, for comparison |

**Rules for legit items:**
- **Magic items:** at most 1 prefix and 1 suffix.
- **Rare items:** 1 to 3 prefixes and 1 to 3 suffixes, 6 affixes at most, with only "Rare? yes" affixes and no two from the same group.
- **Charms:** can only be magic, never rare, so they get at most 1 prefix and 1 suffix.
- **Duplicate names:** some affixes appear several times with different Ids. Each is a separate tier with its own item level. Pick the Id that matches the item level you want.
- **Item level:** the item's level must be at least the affix's item level, and no higher than its max level if one is set.

### Small charm

#### Small charm prefixes (50)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 321 | 322 | Shimmering | 33 |  | no | 116 | 1 | All res +5 | 3-5 |
| 233 | 234 | Bronze | 1 |  | yes | 110 | 4 | Attack rating +4 | 2-4 |
| 234 | 235 | Bronze | 21 |  | yes | 110 | 4 | Attack rating +12 | 6-12 |
| 255 | 256 | Fine | 28 |  | no | 111 | 4 | Attack rating +20; Max damage +3 | 10-20, 1-3 |
| 235 | 236 | Iron | 39 |  | yes | 110 | 4 | Attack rating +24 | 13-24 |
| 236 | 237 | Steel | 57 |  | no | 110 | 4 | Attack rating +36 | 25-36 |
| 621 | 622 | Snowflake | 27 |  | yes | 137 | 2 | Cold dmg min +2; Cold dmg max +4 | 1-2, 2-4 |
| 622 | 623 | Shivering | 42 |  | yes | 137 | 1 | Cold dmg min +4; Cold dmg max +8 | 3-4, 5-8 |
| 623 | 624 | Boreal | 66 |  | yes | 137 | 1 | Cold dmg min +7; Cold dmg max +14 | 5-7, 9-14 |
| 624 | 625 | Hibernal | 91 |  | no | 137 | 1 | Cold dmg min +10; Cold dmg max +20 | 8-10, 15-20 |
| 345 | 346 | Azure | 1 |  | yes | 117 | 2 | Cold res +5 | 3-5 |
| 346 | 347 | Lapis | 14 |  | yes | 117 | 2 | Cold res +7 | 6-7 |
| 347 | 348 | Cobalt | 27 |  | yes | 117 | 2 | Cold res +9 | 8-9 |
| 348 | 349 | Sapphire | 40 |  | no | 117 | 2 | Cold res +11 | 10-11 |
| 134 | 135 | Stout | 1 |  | yes | 101 | 4 | Defense +1 |  |
| 135 | 136 | Stout | 21 |  | yes | 101 | 4 | Defense +8 | 4-8 |
| 136 | 137 | Burly | 36 |  | yes | 101 | 4 | Defense +20 | 15-20 |
| 137 | 138 | Stalwart | 48 |  | no | 101 | 4 | Defense +30 | 20-30 |
| 633 | 634 | Ember | 21 |  | yes | 138 | 2 | Fire dmg min +1; Fire dmg max +3 | 2-3 |
| 634 | 635 | Smoldering | 40 |  | yes | 138 | 1 | Fire dmg min +3; Fire dmg max +10 | 2-3, 4-10 |
| 635 | 636 | Smoking | 64 |  | yes | 138 | 1 | Fire dmg min +9; Fire dmg max +19 | 4-9, 11-19 |
| 636 | 637 | Flaming | 89 |  | no | 138 | 1 | Fire dmg min +19; Fire dmg max +29 | 10-19, 20-29 |
| 365 | 366 | Crimson | 1 |  | yes | 118 | 2 | Fire res +5 | 3-5 |
| 366 | 367 | Russet | 14 |  | yes | 118 | 2 | Fire res +7 | 6-7 |
| 367 | 368 | Garnet | 27 |  | no | 118 | 2 | Fire res +9 | 8-9 |
| 368 | 369 | Ruby | 40 |  | yes | 118 | 2 | Fire res +11 | 10-11 |
| 645 | 646 | Static | 23 |  | yes | 139 | 2 | Light dmg min +1; Light dmg max +11 | 6-11 |
| 646 | 647 | Glowing | 41 |  | yes | 139 | 1 | Light dmg min +1; Light dmg max +24 | 12-24 |
| 647 | 648 | Arcing | 65 |  | yes | 139 | 1 | Light dmg min +1; Light dmg max +43 | 25-43 |
| 648 | 649 | Shocking | 90 |  | no | 139 | 1 | Light dmg min +1; Light dmg max +71 | 44-71 |
| 384 | 385 | Tangerine | 1 |  | yes | 119 | 2 | Light res +5 | 3-5 |
| 385 | 386 | Ocher | 14 |  | yes | 119 | 2 | Light res +7 | 6-7 |
| 386 | 387 | Coral | 27 |  | yes | 119 | 2 | Light res +9 | 8-9 |
| 387 | 388 | Amber | 40 |  | no | 119 | 2 | Light res +11 | 10-11 |
| 299 | 300 | Lizard's | 16 |  | yes | 115 | 4 | Mana +2 | 1-2 |
| 300 | 301 | Lizard's | 16 |  | yes | 115 | 4 | Mana +7 | 3-7 |
| 301 | 302 | Snake's | 32 |  | yes | 115 | 4 | Mana +12 | 8-12 |
| 302 | 303 | Serpent's | 48 |  | no | 115 | 4 | Mana +17 | 13-17 |
| 612 | 613 | Jagged | 81 |  | yes | 104 | 4 | Max damage +1 |  |
| 209 | 210 | Rugged | 1 |  | yes | 109 | 4 | Max stamina +8 | 4-8 |
| 210 | 211 | Rugged | 21 |  | yes | 109 | 4 | Max stamina +16 | 9-16 |
| 606 | 607 | Red | 90 |  | yes | 103 | 4 | Min damage +1 |  |
| 657 | 658 | Septic | 18 |  | yes | 140 | 2 | Poison damage +52 |  |
| 658 | 659 | Envenomed | 39 |  | yes | 140 | 1 | Poison damage +128 |  |
| 659 | 660 | Toxic | 63 |  | yes | 140 | 1 | Poison damage +205 |  |
| 660 | 661 | Pestilent | 88 |  | no | 140 | 1 | Poison damage +299 |  |
| 404 | 405 | Beryl | 1 |  | yes | 120 | 2 | Poison res +5 | 3-5 |
| 405 | 406 | Viridian | 14 |  | yes | 120 | 2 | Poison res +7 | 6-7 |
| 406 | 407 | Jade | 27 |  | yes | 120 | 2 | Poison res +9 | 8-9 |
| 407 | 408 | Emerald | 40 |  | no | 120 | 2 | Poison res +11 | 10-11 |

#### Small charm suffixes (29)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 701 | 702 | of Frost | 14 |  | yes | 10 | 2 | Cold dmg min +1; Cold dmg max +2 |  |
| 702 | 703 | of the Icicle | 21 |  | yes | 10 | 1 | Cold dmg min +2; Cold dmg max +4 | 3-4 |
| 703 | 704 | of the Glacier | 33 |  | yes | 10 | 1 | Cold dmg min +3; Cold dmg max +6 | 5-6 |
| 704 | 705 | of Winter | 46 |  | no | 10 | 1 | Cold dmg min +5; Cold dmg max +9 | 4-5, 7-9 |
| 256 | 257 | of Dexterity | 7 |  | yes | 31 | 4 | Dex +1 |  |
| 259 | 260 | of Dexterity | 22 |  | yes | 31 | 4 | Dex +2 |  |
| 266 | 267 | of Balance | 37 |  | yes | 18 | 4 | FHR % +5 |  |
| 400 | 401 | of Inertia | 35 |  | no | 35 | 4 | FRW % +3 |  |
| 713 | 714 | of Flame | 11 |  | yes | 12 | 2 | Fire dmg min +1; Fire dmg max +2 |  |
| 714 | 715 | of Fire | 20 |  | yes | 12 | 1 | Fire dmg min +2; Fire dmg max +4 | 3-4 |
| 715 | 716 | of Burning | 32 |  | yes | 12 | 1 | Fire dmg min +4; Fire dmg max +8 | 3-4, 5-8 |
| 716 | 717 | of Incineration | 45 |  | no | 12 | 1 | Fire dmg min +7; Fire dmg max +13 | 5-7, 9-13 |
| 283 | 284 | of Greed | 1 |  | yes | 21 | 4 | Gold find % +10 | 5-10 |
| 346 | 347 | of Life | 1 |  | yes | 26 | 4 | Life +10 | 5-10 |
| 347 | 348 | of Substinence | 23 |  | yes | 26 | 4 | Life +15 | 11-15 |
| 348 | 349 | of Vita | 47 |  | no | 26 | 4 | Life +20 | 16-20 |
| 725 | 726 | of Shock | 12 |  | yes | 13 | 2 | Light dmg min +1; Light dmg max +6 | 3-6 |
| 726 | 727 | of Lightning | 21 |  | yes | 13 | 1 | Light dmg min +1; Light dmg max +10 | 7-10 |
| 727 | 728 | of Thunder | 33 |  | yes | 13 | 1 | Light dmg min +1; Light dmg max +18 | 11-18 |
| 728 | 729 | of Storms | 45 |  | no | 13 | 1 | Light dmg min +1; Light dmg max +28 | 19-28 |
| 289 | 290 | of Fortune | 31 |  | yes | 22 | 3 | MF % +5 | 3-5 |
| 290 | 291 | of Good Luck | 47 |  | no | 22 | 2 | MF % +7 | 6-7 |
| 680 | 681 | of Craftsmanship | 85 |  | yes | 14 | 4 | Max damage +1 |  |
| 689 | 690 | of Blight | 9 |  | yes | 16 | 2 | Poison damage +21 |  |
| 690 | 691 | of Venom | 20 |  | yes | 16 | 1 | Poison damage +39 |  |
| 691 | 692 | of Pestilence | 32 |  | yes | 16 | 1 | Poison damage +52 |  |
| 692 | 693 | of Anthrax | 44 |  | no | 16 | 1 | Poison damage +86 |  |
| 388 | 389 | of Strength | 7 |  | yes | 31 | 4 | Str +1 |  |
| 391 | 392 | of Strength | 22 |  | yes | 31 | 4 | Str +2 |  |

### Large charm

#### Large charm prefixes (67)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 319 | 320 | Shimmering | 17 | 33 | no | 116 | 1 | All res +5 | 3-5 |
| 320 | 321 | Shimmering | 34 |  | no | 116 | 1 | All res +8 | 6-8 |
| 226 | 227 | Bronze | 1 |  | yes | 110 | 4 | Attack rating +8 | 4-8 |
| 227 | 228 | Bronze | 7 |  | yes | 110 | 4 | Attack rating +12 | 6-12 |
| 228 | 229 | Bronze | 16 |  | yes | 110 | 4 | Attack rating +25 | 13-25 |
| 253 | 254 | Fine | 19 |  | yes | 111 | 4 | Attack rating +20; Max damage +3 | 10-20, 1-3 |
| 229 | 230 | Iron | 25 |  | yes | 110 | 4 | Attack rating +38 | 26-38 |
| 254 | 255 | Sharp | 28 |  | yes | 111 | 4 | Attack rating +48; Max damage +6 | 21-48, 4-6 |
| 230 | 231 | Iron | 34 |  | yes | 110 | 4 | Attack rating +51 | 39-51 |
| 231 | 232 | Steel | 43 |  | no | 110 | 4 | Attack rating +64 | 52-64 |
| 232 | 233 | Steel | 52 |  | no | 110 | 4 | Attack rating +77 | 65-77 |
| 617 | 618 | Snowflake | 18 |  | yes | 137 | 2 | Cold dmg min +3; Cold dmg max +5 | 2-3, 3-5 |
| 618 | 619 | Shivering | 29 |  | yes | 137 | 1 | Cold dmg min +5; Cold dmg max +10 | 4-5, 6-10 |
| 619 | 620 | Boreal | 49 |  | yes | 137 | 1 | Cold dmg min +10; Cold dmg max +20 | 6-10, 11-20 |
| 620 | 621 | Hibernal | 69 |  | no | 137 | 1 | Cold dmg min +15; Cold dmg max +30 | 11-15, 21-30 |
| 341 | 342 | Azure | 1 |  | yes | 117 | 2 | Cold res +7 | 4-7 |
| 342 | 343 | Lapis | 16 |  | yes | 117 | 2 | Cold res +10 | 8-10 |
| 343 | 344 | Cobalt | 25 |  | yes | 117 | 2 | Cold res +12 | 11-12 |
| 344 | 345 | Sapphire | 35 |  | no | 117 | 2 | Cold res +15 | 13-15 |
| 127 | 128 | Stout | 1 |  | yes | 101 | 4 | Defense +3 | 2-3 |
| 128 | 129 | Stout | 14 |  | yes | 101 | 4 | Defense +6 | 4-6 |
| 129 | 130 | Stout | 20 |  | yes | 101 | 4 | Defense +12 | 8-12 |
| 130 | 131 | Burly | 26 |  | yes | 101 | 4 | Defense +18 | 13-18 |
| 131 | 132 | Burly | 32 |  | yes | 101 | 4 | Defense +30 | 20-30 |
| 132 | 133 | Stalwart | 38 |  | no | 101 | 4 | Defense +40 | 30-40 |
| 133 | 134 | Stalwart | 45 |  | no | 101 | 4 | Defense +60 | 45-60 |
| 629 | 630 | Ember | 13 |  | yes | 138 | 2 | Fire dmg min +1; Fire dmg max +3 | 2-3 |
| 630 | 631 | Smoldering | 27 |  | yes | 138 | 1 | Fire dmg min +3; Fire dmg max +12 | 2-3, 4-12 |
| 631 | 632 | Smoking | 47 |  | yes | 138 | 1 | Fire dmg min +9; Fire dmg max +27 | 4-9, 13-27 |
| 632 | 633 | Flaming | 67 |  | no | 138 | 1 | Fire dmg min +27; Fire dmg max +43 | 10-27, 28-43 |
| 361 | 362 | Crimson | 1 |  | yes | 118 | 2 | Fire res +7 | 4-7 |
| 362 | 363 | Russet | 16 |  | yes | 118 | 2 | Fire res +10 | 8-10 |
| 363 | 364 | Garnet | 25 |  | yes | 118 | 2 | Fire res +12 | 11-12 |
| 364 | 365 | Ruby | 35 |  | no | 118 | 2 | Fire res +15 | 13-15 |
| 641 | 642 | Static | 14 |  | yes | 139 | 2 | Light dmg min +1; Light dmg max +9 | 5-9 |
| 642 | 643 | Glowing | 28 |  | yes | 139 | 1 | Light dmg min +1; Light dmg max +26 | 10-26 |
| 643 | 644 | Arcing | 48 |  | yes | 139 | 1 | Light dmg min +1; Light dmg max +58 | 27-58 |
| 644 | 645 | Shocking | 68 |  | no | 139 | 1 | Light dmg min +1; Light dmg max +90 | 59-90 |
| 380 | 381 | Tangerine | 1 |  | yes | 119 | 2 | Light res +7 | 4-7 |
| 381 | 382 | Ocher | 16 |  | yes | 119 | 2 | Light res +10 | 8-10 |
| 382 | 383 | Coral | 25 |  | yes | 119 | 2 | Light res +12 | 11-12 |
| 383 | 384 | Amber | 35 |  | no | 119 | 2 | Light res +15 | 13-15 |
| 277 | 278 | Lucky | 34 |  | yes | 114 | 4 | MF % +1 |  |
| 279 | 280 | Lucky | 51 |  | no | 114 | 4 | MF % +6 | 4-6 |
| 278 | 279 | Lucky | 53 |  | no | 114 | 4 | MF % +3 | 2-3 |
| 292 | 293 | Lizard's | 1 |  | yes | 115 | 4 | Mana +4 | 2-4 |
| 293 | 294 | Lizard's | 9 |  | yes | 115 | 4 | Mana +7 | 5-7 |
| 294 | 295 | Lizard's | 17 |  | yes | 115 | 4 | Mana +12 | 8-12 |
| 295 | 296 | Snake's | 25 |  | yes | 115 | 4 | Mana +18 | 13-18 |
| 296 | 297 | Snake's | 33 |  | yes | 115 | 4 | Mana +23 | 19-23 |
| 297 | 298 | Serpent's | 41 |  | yes | 115 | 4 | Mana +29 | 24-29 |
| 298 | 299 | Serpent's | 49 |  | yes | 115 | 4 | Mana +34 | 30-34 |
| 610 | 611 | Jagged | 22 |  | yes | 104 | 4 | Max damage +1 |  |
| 611 | 612 | Forked | 52 |  | no | 104 | 4 | Max damage +2 |  |
| 206 | 207 | Rugged | 1 |  | yes | 109 | 4 | Max stamina +16 | 8-16 |
| 207 | 208 | Rugged | 7 |  | yes | 109 | 4 | Max stamina +25 | 17-25 |
| 208 | 209 | Rugged | 21 |  | yes | 109 | 4 | Max stamina +32 | 26-32 |
| 604 | 605 | Red | 30 |  | yes | 103 | 4 | Min damage +1 |  |
| 605 | 606 | Sanguinary | 60 |  | no | 103 | 4 | Min damage +2 |  |
| 653 | 654 | Septic | 9 |  | yes | 140 | 2 | Poison damage +35 |  |
| 654 | 655 | Envenomed | 26 |  | yes | 140 | 1 | Poison damage +77 |  |
| 655 | 656 | Toxic | 46 |  | yes | 140 | 1 | Poison damage +185 |  |
| 656 | 657 | Pestilent | 66 |  | no | 140 | 1 | Poison damage +299 |  |
| 400 | 401 | Beryl | 1 |  | yes | 120 | 2 | Poison res +7 | 4-7 |
| 401 | 402 | Viridian | 16 |  | yes | 120 | 2 | Poison res +10 | 8-10 |
| 402 | 403 | Jade | 25 |  | yes | 120 | 2 | Poison res +12 | 11-12 |
| 403 | 404 | Emerald | 35 |  | no | 120 | 2 | Poison res +15 | 13-15 |

#### Large charm suffixes (32)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 697 | 698 | of Frost | 9 |  | yes | 10 | 2 | Cold dmg min +1; Cold dmg max +3 | 2-3 |
| 698 | 699 | of the Icicle | 15 |  | yes | 10 | 1 | Cold dmg min +2; Cold dmg max +5 | 4-5 |
| 699 | 700 | of the Glacier | 25 |  | yes | 10 | 1 | Cold dmg min +3; Cold dmg max +8 | 6-8 |
| 700 | 701 | of Winter | 35 |  | no | 10 | 1 | Cold dmg min +6; Cold dmg max +12 | 4-6, 9-12 |
| 255 | 256 | of Dexterity | 3 |  | yes | 31 | 4 | Dex +3 | 2-3 |
| 258 | 259 | of Dexterity | 18 |  | yes | 31 | 4 | Dex +5 | 4-5 |
| 265 | 266 | of Balance | 19 |  | yes | 18 | 4 | FHR % +8 |  |
| 399 | 400 | of Inertia | 24 |  | yes | 35 | 4 | FRW % +5 |  |
| 709 | 710 | of Flame | 7 |  | yes | 12 | 2 | Fire dmg min +1; Fire dmg max +2 |  |
| 710 | 711 | of Fire | 14 |  | yes | 12 | 1 | Fire dmg min +2; Fire dmg max +5 | 3-5 |
| 711 | 712 | of Burning | 24 |  | yes | 12 | 1 | Fire dmg min +5; Fire dmg max +11 | 3-5, 6-11 |
| 712 | 713 | of Incineration | 34 |  | no | 12 | 1 | Fire dmg min +10; Fire dmg max +17 | 6-10, 12-17 |
| 281 | 282 | of Greed | 1 |  | yes | 21 | 4 | Gold find % +10 | 5-10 |
| 282 | 283 | of Greed | 20 |  | yes | 21 | 4 | Gold find % +22 | 11-22 |
| 340 | 341 | of Life | 1 |  | yes | 26 | 4 | Life +10 | 6-10 |
| 341 | 342 | of Life | 12 |  | yes | 26 | 4 | Life +15 | 11-15 |
| 342 | 343 | of Substinence | 26 |  | yes | 26 | 4 | Life +20 | 16-20 |
| 343 | 344 | of Substinence | 42 |  | yes | 26 | 4 | Life +25 | 21-25 |
| 344 | 345 | of Vita | 58 |  | no | 26 | 4 | Life +30 | 26-30 |
| 345 | 346 | of Vita | 74 |  | no | 26 | 4 | Life +35 | 31-35 |
| 721 | 722 | of Shock | 7 |  | yes | 13 | 2 | Light dmg min +1; Light dmg max +5 | 3-5 |
| 722 | 723 | of Lightning | 14 |  | yes | 13 | 1 | Light dmg min +1; Light dmg max +13 | 6-13 |
| 723 | 724 | of Thunder | 24 |  | yes | 13 | 1 | Light dmg min +1; Light dmg max +25 | 14-25 |
| 724 | 725 | of Storms | 34 |  | no | 13 | 1 | Light dmg min +1; Light dmg max +38 | 26-38 |
| 678 | 679 | of Craftsmanship | 26 |  | yes | 14 | 4 | Max damage +1 |  |
| 679 | 680 | of Quality | 56 |  | no | 14 | 4 | Max damage +2 |  |
| 685 | 686 | of Blight | 5 |  | yes | 16 | 2 | Poison damage +21 |  |
| 686 | 687 | of Venom | 13 |  | yes | 16 | 1 | Poison damage +39 |  |
| 687 | 688 | of Pestilence | 23 |  | yes | 16 | 1 | Poison damage +52 |  |
| 688 | 689 | of Anthrax | 33 |  | no | 16 | 1 | Poison damage +86 |  |
| 387 | 388 | of Strength | 3 |  | yes | 31 | 4 | Str +3 | 2-3 |
| 390 | 391 | of Strength | 18 |  | yes | 31 | 4 | Str +5 | 4-5 |

### Grand charm

#### Grand charm prefixes (101)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 316 | 317 | Shimmering | 8 | 13 | no | 116 | 1 | All res +6 | 3-6 |
| 317 | 318 | Shimmering | 14 | 34 | no | 116 | 1 | All res +12 | 8-12 |
| 318 | 319 | Shimmering | 35 |  | no | 116 | 1 | All res +15 | 13-15 |
| 217 | 218 | Bronze | 1 |  | yes | 110 | 4 | Attack rating +12 | 6-12 |
| 218 | 219 | Bronze | 7 |  | yes | 110 | 4 | Attack rating +27 | 13-27 |
| 219 | 220 | Bronze | 13 |  | yes | 110 | 4 | Attack rating +42 | 28-42 |
| 250 | 251 | Fine | 15 |  | yes | 111 | 4 | Attack rating +20; Max damage +3 | 10-20, 1-3 |
| 220 | 221 | Iron | 19 |  | yes | 110 | 4 | Attack rating +57 | 43-57 |
| 251 | 252 | Fine | 22 |  | yes | 111 | 4 | Attack rating +48; Max damage +6 | 21-48, 4-6 |
| 221 | 222 | Iron | 25 |  | yes | 110 | 4 | Attack rating +72 | 58-72 |
| 252 | 253 | Sharp | 29 |  | yes | 111 | 4 | Attack rating +76; Max damage +10 | 49-76, 7-10 |
| 222 | 223 | Iron | 31 |  | yes | 110 | 4 | Attack rating +87 | 73-87 |
| 223 | 224 | Steel | 37 |  | no | 110 | 4 | Attack rating +102 | 88-102 |
| 224 | 225 | Steel | 43 |  | no | 110 | 4 | Attack rating +117 | 103-117 |
| 225 | 226 | Steel | 49 |  | no | 110 | 4 | Attack rating +132 | 118-132 |
| 613 | 614 | Snowflake | 9 |  | yes | 137 | 2 | Cold dmg min +1; Cold dmg max +3 | 2-3 |
| 614 | 615 | Shivering | 15 |  | yes | 137 | 1 | Cold dmg min +4; Cold dmg max +8 | 2-4, 4-8 |
| 615 | 616 | Boreal | 30 |  | yes | 137 | 1 | Cold dmg min +7; Cold dmg max +15 | 5-7, 9-15 |
| 616 | 617 | Hibernal | 45 |  | no | 137 | 1 | Cold dmg min +13; Cold dmg max +25 | 8-13, 16-25 |
| 337 | 338 | Azure | 1 |  | yes | 117 | 2 | Cold res +15 | 7-15 |
| 338 | 339 | Lapis | 10 |  | yes | 117 | 2 | Cold res +20 | 16-20 |
| 339 | 340 | Cobalt | 20 |  | yes | 117 | 2 | Cold res +25 | 21-25 |
| 340 | 341 | Sapphire | 30 |  | no | 117 | 2 | Cold res +30 | 26-30 |
| 118 | 119 | Stout | 1 |  | yes | 101 | 4 | Defense +5 | 3-5 |
| 119 | 120 | Stout | 7 |  | yes | 101 | 4 | Defense +9 | 6-9 |
| 120 | 121 | Stout | 12 |  | yes | 101 | 4 | Defense +12 | 10-12 |
| 121 | 122 | Burly | 17 |  | yes | 101 | 4 | Defense +15 | 13-15 |
| 122 | 123 | Burly | 22 |  | yes | 101 | 4 | Defense +22 | 16-22 |
| 123 | 124 | Burly | 27 |  | yes | 101 | 4 | Defense +30 | 23-30 |
| 124 | 125 | Stalwart | 32 |  | no | 101 | 4 | Defense +40 | 33-40 |
| 125 | 126 | Stalwart | 37 |  | no | 101 | 4 | Defense +50 | 44-50 |
| 126 | 127 | Stalwart | 42 |  | no | 101 | 4 | Defense +100 | 60-100 |
| 625 | 626 | Ember | 5 |  | yes | 138 | 2 | Fire dmg min +1; Fire dmg max +3 | 2-3 |
| 626 | 627 | Smoldering | 15 |  | yes | 138 | 1 | Fire dmg min +3; Fire dmg max +7 | 2-3, 4-7 |
| 627 | 628 | Smoking | 28 |  | yes | 138 | 1 | Fire dmg min +7; Fire dmg max +19 | 4-7, 8-19 |
| 628 | 629 | Flaming | 43 |  | no | 138 | 1 | Fire dmg min +18; Fire dmg max +36 | 8-18, 20-36 |
| 357 | 358 | Crimson | 1 |  | yes | 118 | 2 | Fire res +15 | 7-15 |
| 358 | 359 | Russet | 10 |  | yes | 118 | 2 | Fire res +20 | 16-20 |
| 359 | 360 | Garnet | 20 |  | yes | 118 | 2 | Fire res +25 | 21-25 |
| 360 | 361 | Ruby | 30 |  | no | 118 | 2 | Fire res +30 | 26-30 |
| 637 | 638 | Static | 7 |  | yes | 139 | 2 | Light dmg min +1; Light dmg max +5 | 4-5 |
| 638 | 639 | Glowing | 14 |  | yes | 139 | 1 | Light dmg min +1; Light dmg max +17 | 6-17 |
| 639 | 640 | Arcing | 29 |  | yes | 139 | 1 | Light dmg min +1; Light dmg max +44 | 18-44 |
| 640 | 641 | Shocking | 44 |  | no | 139 | 1 | Light dmg min +1; Light dmg max +79 | 45-79 |
| 376 | 377 | Tangerine | 1 |  | yes | 119 | 2 | Light res +15 | 7-15 |
| 377 | 378 | Ocher | 10 |  | yes | 119 | 2 | Light res +20 | 16-20 |
| 378 | 379 | Coral | 20 |  | yes | 119 | 2 | Light res +25 | 21-25 |
| 379 | 380 | Amber | 30 |  | no | 119 | 2 | Light res +30 | 26-30 |
| 274 | 275 | Lucky | 21 |  | yes | 114 | 4 | MF % +4 | 1-4 |
| 275 | 276 | Lucky | 38 |  | no | 114 | 4 | MF % +7 | 5-7 |
| 276 | 277 | Lucky | 55 |  | no | 114 | 4 | MF % +12 | 8-12 |
| 283 | 284 | Lizard's | 1 |  | yes | 115 | 4 | Mana +7 | 3-7 |
| 284 | 285 | Lizard's | 7 |  | yes | 115 | 4 | Mana +13 | 8-13 |
| 285 | 286 | Lizard's | 13 |  | yes | 115 | 4 | Mana +20 | 14-20 |
| 286 | 287 | Snake's | 19 |  | yes | 115 | 4 | Mana +26 | 21-26 |
| 287 | 288 | Snake's | 25 |  | yes | 115 | 4 | Mana +33 | 27-33 |
| 288 | 289 | Snake's | 31 |  | yes | 115 | 4 | Mana +39 | 34-39 |
| 289 | 290 | Serpent's | 37 |  | yes | 115 | 4 | Mana +46 | 40-46 |
| 290 | 291 | Serpent's | 43 |  | yes | 115 | 4 | Mana +52 | 47-52 |
| 291 | 292 | Serpent's | 49 |  | yes | 115 | 4 | Mana +59 | 53-59 |
| 607 | 608 | Jagged | 7 |  | yes | 104 | 4 | Max damage +1 |  |
| 608 | 609 | Forked | 37 |  | yes | 104 | 4 | Max damage +2 |  |
| 609 | 610 | Serrated | 67 |  | no | 104 | 4 | Max damage +3 |  |
| 203 | 204 | Rugged | 1 |  | yes | 109 | 4 | Max stamina +24 | 12-24 |
| 204 | 205 | Rugged | 7 |  | yes | 109 | 4 | Max stamina +36 | 25-36 |
| 205 | 206 | Rugged | 21 |  | yes | 109 | 4 | Max stamina +50 | 37-50 |
| 601 | 602 | Red | 15 |  | yes | 103 | 4 | Min damage +1 |  |
| 602 | 603 | Sanguinary | 45 |  | yes | 103 | 4 | Min damage +2 |  |
| 603 | 604 | Bloody | 75 |  | no | 103 | 4 | Min damage +3 |  |
| 649 | 650 | Septic | 1 |  | yes | 140 | 2 | Poison damage +18 |  |
| 650 | 651 | Envenomed | 12 |  | yes | 140 | 1 | Poison damage +39 |  |
| 651 | 652 | Toxic | 27 |  | yes | 140 | 1 | Poison damage +103 |  |
| 652 | 653 | Pestilent | 42 |  | no | 140 | 1 | Poison damage +171 |  |
| 396 | 397 | Beryl | 1 |  | yes | 120 | 2 | Poison res +15 | 7-15 |
| 397 | 398 | Viridian | 10 |  | yes | 120 | 2 | Poison res +20 | 16-20 |
| 398 | 399 | Jade | 20 |  | yes | 120 | 2 | Poison res +25 | 21-25 |
| 399 | 400 | Emerald | 30 |  | no | 120 | 2 | Poison res +30 | 26-30 |
| 429 | 430 | Fletcher's | 50 |  | no | 125 | 1 | +1 Amazon tree 1 (Magic Arrow) |  |
| 430 | 431 | Acrobat's | 50 |  | no | 125 | 1 | +1 Amazon tree 2 (Inner Sight) |  |
| 431 | 432 | Harpoonist's | 50 |  | no | 125 | 1 | +1 Amazon tree 3 (Jab) |  |
| 501 | 502 | Entrapping | 50 |  | yes | 125 | 1 | +1 Assassin tree 1 (Fire Trauma) |  |
| 502 | 503 | Mentalist's | 50 |  | yes | 125 | 1 | +1 Assassin tree 2 (Claw Mastery) |  |
| 503 | 504 | Shogukusha's | 50 |  | yes | 125 | 1 | +1 Assassin tree 3 (Tiger Strike) |  |
| 477 | 478 | Expert's | 50 |  | yes | 125 | 1 | +1 Barbarian tree 1 (Bash) |  |
| 478 | 479 | Fanatic | 50 |  | yes | 125 | 1 | +1 Barbarian tree 2 (Blade Mastery) |  |
| 479 | 480 | Sounding | 50 |  | yes | 125 | 1 | +1 Barbarian tree 3 (Howl) |  |
| 489 | 490 | Trainer's | 50 |  | yes | 125 | 1 | +1 Druid tree 1 (Raven) |  |
| 490 | 491 | Spiritual | 50 |  | yes | 125 | 1 | +1 Druid tree 2 (Wearwolf) |  |
| 491 | 492 | Nature's | 50 |  | yes | 125 | 1 | +1 Druid tree 3 (Firestorm) |  |
| 453 | 454 | Hexing | 50 |  | yes | 125 | 1 | +1 Necromancer tree 1 (Amplify Damage) |  |
| 454 | 455 | Fungal | 50 |  | yes | 125 | 1 | +1 Necromancer tree 2 (Teeth) |  |
| 455 | 456 | Graverobber's | 50 |  | yes | 125 | 1 | +1 Necromancer tree 3 (Skeleton Mastery) |  |
| 465 | 466 | Lion Branded | 50 |  | yes | 125 | 1 | +1 Paladin tree 1 (Sacrifice) |  |
| 466 | 467 | Captain's | 50 |  | yes | 125 | 1 | +1 Paladin tree 2 (Might) |  |
| 467 | 468 | Preserver's | 50 |  | yes | 125 | 1 | +1 Paladin tree 3 (Prayer) |  |
| 441 | 442 | Burning | 50 |  | yes | 125 | 1 | +1 Sorceress tree 1 (Fire Bolt) |  |
| 442 | 443 | Sparking | 50 |  | yes | 125 | 1 | +1 Sorceress tree 2 (Charged Bolt) |  |
| 443 | 444 | Chilling | 50 |  | yes | 125 | 1 | +1 Sorceress tree 3 (Ice Bolt) |  |
| 701 | 702 | Fiendish | 50 |  | yes | 125 | 1 | +1 Warlock Demon skills |  |
| 700 | 701 | Sullied | 50 |  | yes | 125 | 1 | +1 Warlock Eldritch skills |  |
| 699 | 700 | Chaotic | 50 |  | yes | 125 | 1 | +1 Warlock Fire skills |  |

#### Grand charm suffixes (37)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 693 | 694 | of Frost | 5 |  | yes | 10 | 2 | Cold dmg min +1; Cold dmg max +2 |  |
| 694 | 695 | of the Icicle | 8 |  | yes | 10 | 1 | Cold dmg min +2; Cold dmg max +4 | 3-4 |
| 695 | 696 | of the Glacier | 15 |  | yes | 10 | 1 | Cold dmg min +3; Cold dmg max +7 | 5-7 |
| 696 | 697 | of Winter | 23 |  | no | 10 | 1 | Cold dmg min +6; Cold dmg max +11 | 4-6, 8-11 |
| 254 | 255 | of Dexterity | 1 |  | yes | 31 | 4 | Dex +4 | 3-4 |
| 257 | 258 | of Dexterity | 14 |  | yes | 31 | 4 | Dex +6 | 5-6 |
| 264 | 265 | of Balance | 1 |  | yes | 18 | 4 | FHR % +12 |  |
| 398 | 399 | of Inertia | 19 |  | yes | 35 | 4 | FRW % +7 |  |
| 705 | 706 | of Flame | 3 |  | yes | 12 | 2 | Fire dmg min +1; Fire dmg max +2 |  |
| 706 | 707 | of Fire | 8 |  | yes | 12 | 1 | Fire dmg min +2; Fire dmg max +3 | 1-2 |
| 707 | 708 | of Burning | 14 |  | yes | 12 | 1 | Fire dmg min +3; Fire dmg max +7 | 2-3, 4-7 |
| 708 | 709 | of Incineration | 22 |  | no | 12 | 1 | Fire dmg min +7; Fire dmg max +14 | 4-7, 8-14 |
| 278 | 279 | of Greed | 1 |  | yes | 21 | 4 | Gold find % +20 | 10-20 |
| 279 | 280 | of Greed | 7 |  | yes | 21 | 4 | Gold find % +30 | 21-30 |
| 280 | 281 | of Greed | 19 |  | yes | 21 | 4 | Gold find % +40 | 31-40 |
| 331 | 332 | of Life | 1 |  | yes | 26 | 4 | Life +10 | 5-10 |
| 332 | 333 | of Life | 9 |  | yes | 26 | 4 | Life +15 | 11-15 |
| 333 | 334 | of Life | 19 |  | yes | 26 | 4 | Life +20 | 16-20 |
| 334 | 335 | of Substinence | 31 |  | yes | 26 | 4 | Life +25 | 21-25 |
| 335 | 336 | of Substinence | 45 |  | yes | 26 | 4 | Life +30 | 26-30 |
| 336 | 337 | of Substinence | 61 |  | yes | 26 | 4 | Life +35 | 31-35 |
| 337 | 338 | of Vita | 77 |  | no | 26 | 4 | Life +40 | 36-40 |
| 338 | 339 | of Vita | 91 |  | no | 26 | 4 | Life +45 | 41-45 |
| 339 | 340 | of Vita (never rolls naturally: needs affix level 110, capped at 99) | 110 |  | no | 26 | 4 | Life +50 | 46-50 |
| 717 | 718 | of Shock | 4 |  | yes | 13 | 2 | Light dmg min +1; Light dmg max +3 | 2-3 |
| 718 | 719 | of Lightning | 7 |  | yes | 13 | 1 | Light dmg min +1; Light dmg max +7 | 4-7 |
| 719 | 720 | of Thunder | 15 |  | yes | 13 | 1 | Light dmg min +1; Light dmg max +21 | 8-21 |
| 720 | 721 | of Storms | 22 |  | no | 13 | 1 | Light dmg min +1; Light dmg max +33 | 22-33 |
| 675 | 676 | of Craftsmanship | 1 |  | yes | 14 | 4 | Max damage +1 |  |
| 676 | 677 | of Quality | 41 |  | yes | 14 | 4 | Max damage +2 |  |
| 677 | 678 | of Maiming | 71 |  | no | 14 | 4 | Max damage +4 | 3-4 |
| 681 | 682 | of Blight | 1 |  | yes | 16 | 2 | Poison damage +21 |  |
| 682 | 683 | of Venom | 6 |  | yes | 16 | 1 | Poison damage +39 |  |
| 683 | 684 | of Pestilence | 14 |  | yes | 16 | 1 | Poison damage +52 |  |
| 684 | 685 | of Anthrax | 21 |  | no | 16 | 1 | Poison damage +86 |  |
| 386 | 387 | of Strength | 1 |  | yes | 31 | 4 | Str +4 | 3-4 |
| 389 | 390 | of Strength | 14 |  | yes | 31 | 4 | Str +6 | 5-6 |

### Amulet

#### Amulet prefixes (121)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 327 | 328 | Shimmering | 8 |  | yes | 116 | 5 | All res +7 | 3-7 |
| 328 | 329 | Rainbow | 21 |  | yes | 116 | 5 | All res +11 | 8-11 |
| 329 | 330 | Scintillating | 34 |  | yes | 116 | 5 | All res +15 | 12-15 |
| 330 | 331 | Prismatic | 42 |  | yes | 116 | 4 | All res +20 | 16-20 |
| 331 | 332 | Chromatic | 55 |  | no | 116 | 3 | All res +30 | 21-30 |
| 237 | 238 | Bronze | 1 |  | yes | 110 | 8 | Attack rating +20 | 10-20 |
| 663 | 664 | Azure | 1 | 4 | yes | 117 | 3 | Cold res +5 |  |
| 349 | 350 | Azure | 5 |  | yes | 117 | 2 | Cold res +10 | 5-10 |
| 350 | 351 | Lapis | 12 |  | yes | 117 | 4 | Cold res +20 | 11-20 |
| 352 | 353 | Cobalt | 18 |  | yes | 117 | 3 | Cold res +30 | 21-30 |
| 354 | 355 | Sapphire | 25 |  | yes | 117 | 3 | Cold res +40 | 31-40 |
| 198 | 199 | Vulpine | 9 |  | yes | 107 | 3 | Dmg taken to mana % +12 | 7-12 |
| 664 | 665 | Crimson | 1 | 4 | yes | 118 | 3 | Fire res +5 |  |
| 600 | 601 | Crimson | 5 |  | yes | 118 | 4 | Fire res +10 | 5-10 |
| 369 | 370 | Russet | 12 |  | yes | 118 | 4 | Fire res +20 | 11-20 |
| 371 | 372 | Garnet | 18 |  | yes | 118 | 3 | Fire res +30 | 21-30 |
| 373 | 374 | Ruby | 25 |  | yes | 118 | 3 | Fire res +40 | 31-40 |
| 265 | 266 | Glimmering | 1 |  | yes | 112 | 1 | Light radius +1 |  |
| 266 | 267 | Glowing | 6 |  | yes | 112 | 1 | Light radius +2 |  |
| 665 | 666 | Tangerine | 1 | 4 | yes | 119 | 3 | Light res +5 |  |
| 388 | 389 | Tangerine | 5 |  | yes | 119 | 4 | Light res +10 | 5-10 |
| 389 | 390 | Ocher | 12 |  | yes | 119 | 4 | Light res +20 | 11-20 |
| 391 | 392 | Coral | 18 |  | yes | 119 | 3 | Light res +30 | 21-30 |
| 393 | 394 | Amber | 25 |  | yes | 119 | 3 | Light res +40 | 31-40 |
| 280 | 281 | Felicitous | 5 |  | yes | 114 | 4 | MF % +10 | 5-10 |
| 281 | 282 | Fortuitous | 12 |  | no | 114 | 4 | MF % +15 | 11-15 |
| 662 | 663 | Lizard's | 1 | 2 | yes | 115 | 4 | Mana +2 | 1-2 |
| 303 | 304 | Lizard's | 3 |  | yes | 115 | 4 | Mana +5 | 3-5 |
| 304 | 305 | Snake's | 6 |  | yes | 115 | 4 | Mana +10 | 5-10 |
| 305 | 306 | Serpent's | 14 |  | yes | 115 | 3 | Mana +20 | 11-20 |
| 307 | 308 | Drake's | 20 |  | yes | 115 | 2 | Mana +30 | 21-30 |
| 308 | 309 | Dragon's | 24 |  | yes | 115 | 2 | Mana +40 | 31-40 |
| 310 | 311 | Wyrm's | 30 |  | yes | 115 | 2 | Mana +60 | 41-60 |
| 311 | 312 | Great Wyrm's | 37 |  | yes | 115 | 2 | Mana +90 | 61-90 |
| 312 | 313 | Bahamut's | 45 |  | no | 115 | 2 | Mana +120 | 91-120 |
| 211 | 212 | Rugged | 1 |  | yes | 109 | 4 | Max stamina +10 | 5-10 |
| 213 | 214 | Rugged | 8 |  | yes | 109 | 4 | Max stamina +20 | 11-20 |
| 666 | 667 | Beryl | 1 | 4 | yes | 120 | 3 | Poison res +5 |  |
| 408 | 409 | Beryl | 5 |  | yes | 120 | 4 | Poison res +10 | 5-10 |
| 409 | 410 | Viridian | 12 |  | yes | 120 | 4 | Poison res +20 | 11-20 |
| 411 | 412 | Jade | 18 |  | yes | 120 | 3 | Poison res +30 | 21-30 |
| 413 | 414 | Emerald | 25 |  | yes | 120 | 3 | Poison res +40 | 31-40 |
| 559 | 560 | Maiden's | 36 |  | yes | 125 | 4 | +1 Amazon skills |  |
| 560 | 561 | Valkyrie's | 90 |  | yes | 125 | 2 | +2 Amazon skills |  |
| 435 | 436 | Acrobat's | 20 |  | yes | 125 | 1 | +1 Amazon tree 2 (Inner Sight) |  |
| 436 | 437 | Gymnast's | 40 |  | yes | 125 | 1 | +2 Amazon tree 2 (Inner Sight) |  |
| 437 | 438 | Athlete's | 60 |  | no | 125 | 1 | +3 Amazon tree 2 (Inner Sight) |  |
| 587 | 588 | Magekiller's | 36 |  | yes | 125 | 4 | +1 Assassin skills |  |
| 588 | 589 | Witch-hunter's | 90 |  | yes | 125 | 2 | +2 Assassin skills |  |
| 504 | 505 | Entrapping | 20 |  | yes | 125 | 1 | +1 Assassin tree 1 (Fire Trauma) |  |
| 505 | 506 | Trickster's | 40 |  | yes | 125 | 1 | +2 Assassin tree 1 (Fire Trauma) |  |
| 506 | 507 | Cunning | 60 |  | no | 125 | 1 | +3 Assassin tree 1 (Fire Trauma) |  |
| 507 | 508 | Mentalist's | 20 |  | yes | 125 | 1 | +1 Assassin tree 2 (Claw Mastery) |  |
| 508 | 509 | Psychic | 40 |  | yes | 125 | 1 | +2 Assassin tree 2 (Claw Mastery) |  |
| 509 | 510 | Shadow | 60 |  | no | 125 | 1 | +3 Assassin tree 2 (Claw Mastery) |  |
| 510 | 511 | Shogukusha's | 20 |  | yes | 125 | 1 | +1 Assassin tree 3 (Tiger Strike) |  |
| 511 | 512 | Sensei's | 40 |  | yes | 125 | 1 | +2 Assassin tree 3 (Tiger Strike) |  |
| 512 | 513 | Kenshi's | 60 |  | no | 125 | 1 | +3 Assassin tree 3 (Tiger Strike) |  |
| 577 | 578 | Slayer's | 36 |  | yes | 125 | 4 | +1 Barbarian skills |  |
| 578 | 579 | Berserker's | 90 |  | yes | 125 | 2 | +2 Barbarian skills |  |
| 483 | 484 | Fanatic | 20 |  | yes | 125 | 1 | +1 Barbarian tree 2 (Blade Mastery) |  |
| 484 | 485 | Raging | 40 |  | yes | 125 | 1 | +2 Barbarian tree 2 (Blade Mastery) |  |
| 485 | 486 | Furious | 60 |  | no | 125 | 1 | +3 Barbarian tree 2 (Blade Mastery) |  |
| 486 | 487 | Sounding | 20 |  | yes | 125 | 1 | +1 Barbarian tree 3 (Howl) |  |
| 487 | 488 | Resonant | 40 |  | yes | 125 | 1 | +2 Barbarian tree 3 (Howl) |  |
| 488 | 489 | Echoing | 60 |  | no | 125 | 1 | +3 Barbarian tree 3 (Howl) |  |
| 583 | 584 | Shaman's | 36 |  | yes | 125 | 4 | +1 Druid skills |  |
| 584 | 585 | Hierophant's | 90 |  | yes | 125 | 2 | +2 Druid skills |  |
| 492 | 493 | Trainer's | 20 |  | yes | 125 | 1 | +1 Druid tree 1 (Raven) |  |
| 493 | 494 | Caretaker's | 40 |  | yes | 125 | 1 | +2 Druid tree 1 (Raven) |  |
| 494 | 495 | Keeper's | 60 |  | no | 125 | 1 | +3 Druid tree 1 (Raven) |  |
| 495 | 496 | Spiritual | 20 |  | yes | 125 | 1 | +1 Druid tree 2 (Wearwolf) |  |
| 496 | 497 | Feral | 40 |  | yes | 125 | 1 | +2 Druid tree 2 (Wearwolf) |  |
| 497 | 498 | Communal | 60 |  | no | 125 | 1 | +3 Druid tree 2 (Wearwolf) |  |
| 498 | 499 | Nature's | 20 |  | yes | 125 | 1 | +1 Druid tree 3 (Firestorm) |  |
| 499 | 500 | Terra's | 40 |  | yes | 125 | 1 | +2 Druid tree 3 (Firestorm) |  |
| 500 | 501 | Gaea's | 60 |  | no | 125 | 1 | +3 Druid tree 3 (Firestorm) |  |
| 569 | 570 | Summoner's | 36 |  | yes | 125 | 4 | +1 Necromancer skills |  |
| 570 | 571 | Necromancer's | 90 |  | yes | 125 | 2 | +2 Necromancer skills |  |
| 456 | 457 | Hexing | 20 |  | yes | 125 | 1 | +1 Necromancer tree 1 (Amplify Damage) |  |
| 457 | 458 | Blighting | 40 |  | yes | 125 | 1 | +2 Necromancer tree 1 (Amplify Damage) |  |
| 458 | 459 | Accursed | 60 |  | no | 125 | 1 | +3 Necromancer tree 1 (Amplify Damage) |  |
| 459 | 460 | Fungal | 20 |  | yes | 125 | 1 | +1 Necromancer tree 2 (Teeth) |  |
| 460 | 461 | Noxious | 40 |  | yes | 125 | 1 | +2 Necromancer tree 2 (Teeth) |  |
| 461 | 462 | Venomous | 60 |  | no | 125 | 1 | +3 Necromancer tree 2 (Teeth) |  |
| 462 | 463 | Graverobber's | 20 |  | yes | 125 | 1 | +1 Necromancer tree 3 (Skeleton Mastery) |  |
| 463 | 464 | Vodoun | 40 |  | yes | 125 | 1 | +2 Necromancer tree 3 (Skeleton Mastery) |  |
| 464 | 465 | Golemlord's | 60 |  | no | 125 | 1 | +3 Necromancer tree 3 (Skeleton Mastery) |  |
| 563 | 564 | Monk's | 36 |  | yes | 125 | 4 | +1 Paladin skills |  |
| 564 | 565 | Priest's | 90 |  | yes | 125 | 2 | +2 Paladin skills |  |
| 468 | 469 | Lion Branded | 20 |  | yes | 125 | 1 | +1 Paladin tree 1 (Sacrifice) |  |
| 469 | 470 | Hawk Branded | 40 |  | yes | 125 | 1 | +2 Paladin tree 1 (Sacrifice) |  |
| 470 | 471 | Rose Branded | 60 |  | no | 125 | 1 | +3 Paladin tree 1 (Sacrifice) |  |
| 471 | 472 | Captain's | 20 |  | yes | 125 | 1 | +1 Paladin tree 2 (Might) |  |
| 472 | 473 | Commander's | 40 |  | yes | 125 | 1 | +2 Paladin tree 2 (Might) |  |
| 473 | 474 | Marshal's | 60 |  | no | 125 | 1 | +3 Paladin tree 2 (Might) |  |
| 474 | 475 | Preserver's | 20 |  | yes | 125 | 1 | +1 Paladin tree 3 (Prayer) |  |
| 475 | 476 | Warder's | 40 |  | yes | 125 | 1 | +2 Paladin tree 3 (Prayer) |  |
| 476 | 477 | Guardian's | 60 |  | no | 125 | 1 | +3 Paladin tree 3 (Prayer) |  |
| 573 | 574 | Angel's | 36 |  | yes | 125 | 4 | +1 Sorceress skills |  |
| 574 | 575 | Arch-Angel's | 90 |  | yes | 125 | 2 | +2 Sorceress skills |  |
| 444 | 445 | Burning | 20 |  | yes | 125 | 1 | +1 Sorceress tree 1 (Fire Bolt) |  |
| 445 | 446 | Blazing | 40 |  | yes | 125 | 1 | +2 Sorceress tree 1 (Fire Bolt) |  |
| 446 | 447 | Volcanic | 60 |  | no | 125 | 1 | +3 Sorceress tree 1 (Fire Bolt) |  |
| 447 | 448 | Sparking | 20 |  | yes | 125 | 1 | +1 Sorceress tree 2 (Charged Bolt) |  |
| 448 | 449 | Charged | 40 |  | yes | 125 | 1 | +2 Sorceress tree 2 (Charged Bolt) |  |
| 449 | 450 | Powered | 60 |  | no | 125 | 1 | +3 Sorceress tree 2 (Charged Bolt) |  |
| 450 | 451 | Chilling | 20 |  | yes | 125 | 1 | +1 Sorceress tree 3 (Ice Bolt) |  |
| 451 | 452 | Freezing | 40 |  | yes | 125 | 1 | +2 Sorceress tree 3 (Ice Bolt) |  |
| 452 | 453 | Glacial | 60 |  | no | 125 | 1 | +3 Sorceress tree 3 (Ice Bolt) |  |
| 708 | 709 | Fiendish | 20 |  | yes | 125 | 1 | +1 Warlock Demon skills |  |
| 709 | 710 | Dreadful | 40 |  | yes | 125 | 1 | +2 Warlock Demon skills |  |
| 710 | 711 | Malevolent | 60 |  | no | 125 | 1 | +3 Warlock Demon skills |  |
| 705 | 706 | Sullied | 20 |  | yes | 125 | 1 | +1 Warlock Eldritch skills |  |
| 706 | 707 | TaintedAffix | 40 |  | yes | 125 | 1 | +2 Warlock Eldritch skills |  |
| 707 | 708 | Forbidden | 60 |  | no | 125 | 1 | +3 Warlock Eldritch skills |  |
| 702 | 703 | Chaotic | 20 |  | yes | 125 | 1 | +1 Warlock Fire skills |  |
| 703 | 704 | Erratic | 40 |  | yes | 125 | 1 | +2 Warlock Fire skills |  |
| 704 | 705 | Torrid | 60 |  | no | 125 | 1 | +3 Warlock Fire skills |  |
| 711 | 712 | Devil's | 36 |  | yes | 125 | 4 | +1 Warlock skills |  |
| 712 | 713 | Arch-Devil's | 90 |  | yes | 125 | 2 | +2 Warlock skills |  |

#### Amulet suffixes (89)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 420 | 421 | of Charged Shield | 6 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Charged Bolt when struck |  |
| 453 | 454 | of Hydra Shield | 40 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Hydra when struck |  |
| 421 | 422 | of Charged Shield | 16 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Charged Bolt when struck |  |
| 422 | 423 | of Charged Shield | 26 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Charged Bolt when struck |  |
| 441 | 442 | of Chain Lightning | 25 |  | yes | 44 | 1 | 5% chance to cast lvl 3 Chain Lightning on attack |  |
| 427 | 428 | of Frost Shield | 12 |  | yes | 44 | 1 | 5% chance to cast lvl 3 Frost Nova when struck |  |
| 442 | 443 | of Chain Lightning | 35 |  | yes | 44 | 1 | 8% chance to cast lvl 3 Chain Lightning on attack |  |
| 443 | 444 | of Chain Lightning | 45 |  | yes | 44 | 1 | 8% chance to cast lvl 5 Chain Lightning on attack |  |
| 586 | 587 | of Attraction | 60 |  | yes | 44 | 1 | Attract charges (scale with item level: up to lvl 2, 25 charges at ilvl 99) |  |
| 598 | 599 | of Bone Spirits | 72 |  | yes | 44 | 1 | Bone Spirit charges (scale with item level: up to lvl 1, 22 charges at ilvl 99) |  |
| 179 | 180 | of Frost | 55 |  | yes | 10 | 2 | Cold dmg min +1; Cold dmg max +6 | 3-6 |
| 114 | 115 | of Health | 7 |  | yes | 1 | 4 | Damage reduced +1 |  |
| 115 | 116 | of Protection | 18 |  | yes | 1 | 4 | Damage reduced +2 |  |
| 116 | 117 | of Absorption | 26 |  | yes | 1 | 4 | Damage reduced +3 |  |
| 117 | 118 | of Life | 35 |  | yes | 1 | 4 | Damage reduced +4 |  |
| 118 | 119 | of Life Everlasting | 45 |  | no | 1 | 4 | Damage reduced +25 | 10-25 |
| 239 | 240 | of Dexterity | 1 |  | yes | 17 | 4 | Dex +2 | 1-2 |
| 240 | 241 | of Skill | 11 |  | yes | 17 | 3 | Dex +5 | 3-5 |
| 241 | 242 | of Accuracy | 27 |  | yes | 17 | 3 | Dex +9 | 6-9 |
| 242 | 243 | of Precision | 43 |  | yes | 17 | 3 | Dex +15 | 10-15 |
| 243 | 244 | of Perfection | 59 |  | yes | 17 | 3 | Dex +20 | 16-20 |
| 244 | 245 | of Nirvana | 72 |  | no | 17 | 3 | Dex +30 | 21-30 |
| 292 | 293 | of Energy | 1 |  | yes | 23 | 4 | Energy +3 | 1-3 |
| 739 | 740 | of Energy | 1 | 4 | yes | 23 | 4 | Energy +1 |  |
| 293 | 294 | of the Mind | 7 |  | yes | 23 | 4 | Energy +6 | 4-6 |
| 294 | 295 | of Brilliance | 13 |  | yes | 23 | 3 | Energy +10 | 7-10 |
| 295 | 296 | of Sorcery | 21 |  | yes | 23 | 3 | Energy +15 | 11-15 |
| 296 | 297 | of Wizardry | 31 |  | yes | 23 | 3 | Energy +20 | 16-20 |
| 297 | 298 | of Enlightenment | 41 |  | no | 23 | 3 | Energy +30 | 21-30 |
| 173 | 174 | of the Apprentice | 5 |  | yes | 9 | 6 | FCR % +10 |  |
| 186 | 187 | of Flame | 40 |  | yes | 12 | 2 | Fire dmg min +1; Fire dmg max +6 | 2-6 |
| 512 | 513 | of Frost Novas | 24 |  | yes | 44 | 1 | Frost Nova charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 276 | 277 | of Greed | 1 |  | yes | 21 | 4 | Gold find % +40 | 25-40 |
| 277 | 278 | of Wealth | 17 |  | yes | 21 | 4 | Gold find % +80 | 41-80 |
| 638 | 639 | of Grim Ward | 60 |  | yes | 44 | 1 | Grim Ward charges (scale with item level: up to lvl 2, 25 charges at ilvl 99) |  |
| 181 | 182 | of Warmth | 10 |  | yes | 11 | 4 | Half freeze +1 |  |
| 606 | 607 | of Holy Bolts | 24 |  | yes | 44 | 1 | Holy Bolt charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 461 | 462 | of Inner Sight | 18 |  | yes | 44 | 1 | Inner Sight charges (scale with item level: up to lvl 6, 52 charges at ilvl 99) |  |
| 312 | 313 | of the Jackal | 1 |  | yes | 26 | 3 | Life +5 | 1-5 |
| 313 | 314 | of the Fox | 7 |  | yes | 26 | 3 | Life +10 | 6-10 |
| 314 | 315 | of the Wolf | 15 |  | yes | 26 | 3 | Life +20 | 11-20 |
| 315 | 316 | of the Tiger | 20 |  | yes | 26 | 3 | Life +30 | 21-30 |
| 316 | 317 | of the Mammoth | 25 |  | yes | 26 | 3 | Life +40 | 31-40 |
| 317 | 318 | of the Colosuss | 30 |  | yes | 26 | 3 | Life +60 | 41-60 |
| 318 | 319 | of the Squid | 40 |  | no | 26 | 3 | Life +80 | 61-80 |
| 319 | 320 | of the Whale | 50 |  | no | 26 | 3 | Life +100 | 81-100 |
| 741 | 742 | of the Leech | 24 |  | yes | 27 | 2 | Life leech % +3 | 2-3 |
| 742 | 743 | of the Locust | 57 |  | yes | 27 | 2 | Life leech % +5 | 4-5 |
| 743 | 744 | of the Lamprey | 85 |  | yes | 27 | 2 | Life leech % +6 |  |
| 406 | 407 | of the Kraken | 20 |  | no | 41 | 1 | Life per level + |  |
| 192 | 193 | of Shock | 50 |  | yes | 13 | 2 | Light dmg min +1; Light dmg max +23 | 11-23 |
| 740 | 741 | of Light | 1 | 5 | yes | 25 | 4 | Light radius +1; Attack rating +10 |  |
| 309 | 310 | of Light | 6 |  | yes | 25 | 1 | Light radius +1; Attack rating +15 |  |
| 310 | 311 | of Radiance | 15 |  | yes | 25 | 1 | Light radius +3; Attack rating +30 |  |
| 311 | 312 | of the Sun | 17 |  | yes | 25 | 1 | Light radius +5; AR % +5 |  |
| 285 | 286 | of Chance | 12 |  | yes | 22 | 4 | MF % +15 | 5-15 |
| 286 | 287 | of Fortune | 16 |  | yes | 22 | 4 | MF % +25 | 16-25 |
| 288 | 289 | of Luck | 26 |  | no | 22 | 4 | MF % +35 | 26-35 |
| 123 | 124 | of Warding | 7 |  | yes | 2 | 4 | Magic dmg reduced +1 |  |
| 124 | 125 | of the Sentinel | 18 |  | yes | 2 | 4 | Magic dmg reduced +2 |  |
| 125 | 126 | of Guarding | 26 |  | yes | 2 | 4 | Magic dmg reduced +3 |  |
| 126 | 127 | of Negation | 42 |  | no | 2 | 4 | Magic dmg reduced +6 | 4-6 |
| 361 | 362 | of the Bat | 15 |  | yes | 28 | 4 | Mana leech % +4 | 3-4 |
| 362 | 363 | of the Wraith | 58 |  | yes | 28 | 4 | Mana leech % +6 | 5-6 |
| 363 | 364 | of the Vampire | 78 |  | yes | 28 | 4 | Mana leech % +8 | 7-8 |
| 407 | 408 | of Memory | 20 |  | no | 41 | 1 | Mana per level + |  |
| 194 | 195 | of Craftsmanship | 1 |  | yes | 14 | 8 | Max damage +1 |  |
| 203 | 204 | of Maiming | 42 |  | yes | 14 | 4 | Max damage +4 | 3-4 |
| 227 | 228 | of Worth | 15 |  | yes | 15 | 4 | Min damage +3 | 2-3 |
| 228 | 229 | of Measure | 37 |  | yes | 15 | 4 | Min damage +5 | 4-5 |
| 229 | 230 | of Excellence | 59 |  | yes | 15 | 4 | Min damage +9 | 6-9 |
| 230 | 231 | of Performance | 81 |  | no | 15 | 4 | Min damage +13 | 10-13 |
| 237 | 238 | of Blight | 45 |  | yes | 16 | 2 | Poison damage +171 |  |
| 367 | 368 | of Remedy | 7 |  | yes | 29 | 3 | Poison length reduced % +25 |  |
| 366 | 367 | of Amelioration | 18 |  | yes | 29 | 3 | Poison length reduced % +50 |  |
| 365 | 366 | of Defiance | 25 |  | yes | 29 | 2 | Poison length reduced % +75 |  |
| 738 | 739 | of Regeneration | 1 | 9 | yes | 19 | 3 | Replenish life +2 |  |
| 268 | 269 | of Regeneration | 10 |  | yes | 19 | 4 | Replenish life +5 | 3-5 |
| 271 | 272 | of Regrowth | 17 |  | yes | 19 | 4 | Replenish life +10 | 6-10 |
| 273 | 274 | of Revivification | 38 |  | no | 19 | 4 | Replenish life +15 | 11-15 |
| 371 | 372 | of Strength | 1 |  | yes | 31 | 4 | Str +2 | 1-2 |
| 372 | 373 | of Might | 10 |  | yes | 31 | 3 | Str +5 | 3-5 |
| 373 | 374 | of the Ox | 26 |  | yes | 31 | 3 | Str +9 | 6-9 |
| 374 | 375 | of the Giant | 42 |  | yes | 31 | 3 | Str +15 | 10-15 |
| 375 | 376 | of the Titan | 58 |  | yes | 31 | 3 | Str +20 | 16-20 |
| 376 | 377 | of Atlus | 71 |  | yes | 31 | 3 | Str +30 | 21-30 |
| 532 | 533 | of Teleportation | 48 |  | yes | 44 | 1 | Teleport charges (scale with item level: up to lvl 3, 27 charges at ilvl 99) |  |
| 656 | 657 | of Tornado | 60 |  | yes | 44 | 1 | Tornado charges (scale with item level: up to lvl 2, 25 charges at ilvl 99) |  |
| 652 | 653 | of Twister | 48 |  | yes | 44 | 1 | Twister charges (scale with item level: up to lvl 3, 27 charges at ilvl 99) |  |

### Ring

#### Ring prefixes (41)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 332 | 333 | Shimmering | 45 |  | yes | 116 | 3 | All res +7 | 3-7 |
| 333 | 334 | Rainbow | 56 |  | yes | 116 | 2 | All res +11 | 8-11 |
| 334 | 335 | Scintillating | 67 |  | no | 116 | 2 | All res +15 | 12-15 |
| 237 | 238 | Bronze | 1 |  | yes | 110 | 8 | Attack rating +20 | 10-20 |
| 238 | 239 | Iron | 4 |  | yes | 110 | 8 | Attack rating +40 | 21-40 |
| 239 | 240 | Steel | 8 |  | yes | 110 | 7 | Attack rating +60 | 41-60 |
| 240 | 241 | Silver | 12 |  | yes | 110 | 7 | Attack rating +80 | 61-80 |
| 241 | 242 | Gold | 17 |  | yes | 110 | 6 | Attack rating +100 | 81-100 |
| 242 | 243 | Platinum | 22 |  | yes | 110 | 6 | Attack rating +120 | 101-120 |
| 663 | 664 | Azure | 1 | 4 | yes | 117 | 3 | Cold res +5 |  |
| 349 | 350 | Azure | 5 |  | yes | 117 | 2 | Cold res +10 | 5-10 |
| 350 | 351 | Lapis | 12 |  | yes | 117 | 4 | Cold res +20 | 11-20 |
| 352 | 353 | Cobalt | 18 |  | yes | 117 | 3 | Cold res +30 | 21-30 |
| 664 | 665 | Crimson | 1 | 4 | yes | 118 | 3 | Fire res +5 |  |
| 600 | 601 | Crimson | 5 |  | yes | 118 | 4 | Fire res +10 | 5-10 |
| 369 | 370 | Russet | 12 |  | yes | 118 | 4 | Fire res +20 | 11-20 |
| 371 | 372 | Garnet | 18 |  | yes | 118 | 3 | Fire res +30 | 21-30 |
| 265 | 266 | Glimmering | 1 |  | yes | 112 | 1 | Light radius +1 |  |
| 266 | 267 | Glowing | 6 |  | yes | 112 | 1 | Light radius +2 |  |
| 665 | 666 | Tangerine | 1 | 4 | yes | 119 | 3 | Light res +5 |  |
| 388 | 389 | Tangerine | 5 |  | yes | 119 | 4 | Light res +10 | 5-10 |
| 389 | 390 | Ocher | 12 |  | yes | 119 | 4 | Light res +20 | 11-20 |
| 391 | 392 | Coral | 18 |  | yes | 119 | 3 | Light res +30 | 21-30 |
| 280 | 281 | Felicitous | 5 |  | yes | 114 | 4 | MF % +10 | 5-10 |
| 281 | 282 | Fortuitous | 12 |  | no | 114 | 4 | MF % +15 | 11-15 |
| 662 | 663 | Lizard's | 1 | 2 | yes | 115 | 4 | Mana +2 | 1-2 |
| 303 | 304 | Lizard's | 3 |  | yes | 115 | 4 | Mana +5 | 3-5 |
| 304 | 305 | Snake's | 6 |  | yes | 115 | 4 | Mana +10 | 5-10 |
| 305 | 306 | Serpent's | 14 |  | yes | 115 | 3 | Mana +20 | 11-20 |
| 307 | 308 | Drake's | 20 |  | yes | 115 | 2 | Mana +30 | 21-30 |
| 308 | 309 | Dragon's | 24 |  | yes | 115 | 2 | Mana +40 | 31-40 |
| 310 | 311 | Wyrm's | 30 |  | yes | 115 | 2 | Mana +60 | 41-60 |
| 311 | 312 | Great Wyrm's | 37 |  | yes | 115 | 2 | Mana +90 | 61-90 |
| 312 | 313 | Bahamut's | 45 |  | no | 115 | 2 | Mana +120 | 91-120 |
| 416 | 417 | Triumphant | 3 |  | yes | 121 | 4 | Mana per kill +1 |  |
| 211 | 212 | Rugged | 1 |  | yes | 109 | 4 | Max stamina +10 | 5-10 |
| 213 | 214 | Rugged | 8 |  | yes | 109 | 4 | Max stamina +20 | 11-20 |
| 666 | 667 | Beryl | 1 | 4 | yes | 120 | 3 | Poison res +5 |  |
| 408 | 409 | Beryl | 5 |  | yes | 120 | 4 | Poison res +10 | 5-10 |
| 409 | 410 | Viridian | 12 |  | yes | 120 | 4 | Poison res +20 | 11-20 |
| 411 | 412 | Jade | 18 |  | yes | 120 | 3 | Poison res +30 | 21-30 |

#### Ring suffixes (69)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 420 | 421 | of Charged Shield | 6 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Charged Bolt when struck |  |
| 421 | 422 | of Charged Shield | 16 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Charged Bolt when struck |  |
| 422 | 423 | of Charged Shield | 26 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Charged Bolt when struck |  |
| 441 | 442 | of Chain Lightning | 25 |  | yes | 44 | 1 | 5% chance to cast lvl 3 Chain Lightning on attack |  |
| 442 | 443 | of Chain Lightning | 35 |  | yes | 44 | 1 | 8% chance to cast lvl 3 Chain Lightning on attack |  |
| 443 | 444 | of Chain Lightning | 45 |  | yes | 44 | 1 | 8% chance to cast lvl 5 Chain Lightning on attack |  |
| 586 | 587 | of Attraction | 60 |  | yes | 44 | 1 | Attract charges (scale with item level: up to lvl 2, 25 charges at ilvl 99) |  |
| 502 | 503 | of Charged Bolts | 14 |  | yes | 44 | 1 | Charged Bolt charges (scale with item level: up to lvl 6, 35 charges at ilvl 99) |  |
| 576 | 577 | of Confusion | 48 |  | yes | 44 | 1 | Confuse charges (scale with item level: up to lvl 3, 27 charges at ilvl 99) |  |
| 114 | 115 | of Health | 7 |  | yes | 1 | 4 | Damage reduced +1 |  |
| 115 | 116 | of Protection | 18 |  | yes | 1 | 4 | Damage reduced +2 |  |
| 730 | 731 | of Dexterity | 1 | 5 | yes | 17 | 4 | Dex +1 |  |
| 245 | 246 | of Dexterity | 6 |  | yes | 17 | 4 | Dex +2 | 1-2 |
| 246 | 247 | of Skill | 22 |  | yes | 17 | 3 | Dex +5 | 3-5 |
| 247 | 248 | of Accuracy | 39 |  | yes | 17 | 3 | Dex +9 | 6-9 |
| 248 | 249 | of Precision | 56 |  | yes | 17 | 3 | Dex +15 | 10-15 |
| 249 | 250 | of Perfection | 75 |  | no | 17 | 3 | Dex +20 | 16-20 |
| 558 | 559 | of Dim Vision | 24 |  | yes | 44 | 1 | Dim Vision charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 739 | 740 | of Energy | 1 | 4 | yes | 23 | 4 | Energy +1 |  |
| 298 | 299 | of Energy | 7 |  | yes | 23 | 4 | Energy +3 | 1-3 |
| 299 | 300 | of the Mind | 13 |  | yes | 23 | 3 | Energy +6 | 4-6 |
| 300 | 301 | of Brilliance | 21 |  | yes | 23 | 3 | Energy +10 | 7-10 |
| 301 | 302 | of Sorcery | 31 |  | yes | 23 | 3 | Energy +15 | 11-15 |
| 302 | 303 | of Wizardry | 41 |  | no | 23 | 3 | Energy +20 | 16-20 |
| 173 | 174 | of the Apprentice | 5 |  | yes | 9 | 6 | FCR % +10 |  |
| 500 | 501 | of Fire Bolts | 14 |  | yes | 44 | 1 | Fire Bolt charges (scale with item level: up to lvl 6, 35 charges at ilvl 99) |  |
| 186 | 187 | of Flame | 40 |  | yes | 12 | 2 | Fire dmg min +1; Fire dmg max +6 | 2-6 |
| 276 | 277 | of Greed | 1 |  | yes | 21 | 4 | Gold find % +40 | 25-40 |
| 181 | 182 | of Warmth | 10 |  | yes | 11 | 4 | Half freeze +1 |  |
| 514 | 515 | of Ice Blasts | 24 |  | yes | 44 | 1 | Ice Blast charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 326 | 327 | of the Jackal | 8 |  | yes | 26 | 3 | Life +5 | 1-5 |
| 327 | 328 | of the Fox | 17 |  | yes | 26 | 3 | Life +10 | 6-10 |
| 328 | 329 | of the Wolf | 34 |  | yes | 26 | 3 | Life +20 | 11-20 |
| 329 | 330 | of the Tiger | 51 |  | yes | 26 | 3 | Life +30 | 21-30 |
| 330 | 331 | of the Mammoth | 68 |  | yes | 26 | 3 | Life +40 | 31-40 |
| 354 | 355 | of the Leech | 14 |  | yes | 27 | 4 | Life leech % +4 | 3-4 |
| 355 | 356 | of the Locust | 47 |  | yes | 27 | 4 | Life leech % +6 | 5-6 |
| 356 | 357 | of the Lamprey | 77 |  | yes | 27 | 4 | Life leech % +8 | 7-8 |
| 192 | 193 | of Shock | 50 |  | yes | 13 | 2 | Light dmg min +1; Light dmg max +23 | 11-23 |
| 740 | 741 | of Light | 1 | 5 | yes | 25 | 4 | Light radius +1; Attack rating +10 |  |
| 309 | 310 | of Light | 6 |  | yes | 25 | 1 | Light radius +1; Attack rating +15 |  |
| 310 | 311 | of Radiance | 15 |  | yes | 25 | 1 | Light radius +3; Attack rating +30 |  |
| 311 | 312 | of the Sun | 17 |  | yes | 25 | 1 | Light radius +5; AR % +5 |  |
| 285 | 286 | of Chance | 12 |  | yes | 22 | 4 | MF % +15 | 5-15 |
| 287 | 288 | of Fortune | 42 |  | no | 22 | 4 | MF % +25 | 16-25 |
| 123 | 124 | of Warding | 7 |  | yes | 2 | 4 | Magic dmg reduced +1 |  |
| 124 | 125 | of the Sentinel | 18 |  | yes | 2 | 4 | Magic dmg reduced +2 |  |
| 744 | 745 | of the Bat | 25 |  | yes | 28 | 2 | Mana leech % +3 | 2-3 |
| 745 | 746 | of the Wraith | 58 |  | yes | 28 | 2 | Mana leech % +5 | 4-5 |
| 746 | 747 | of the Vampire | 86 |  | yes | 28 | 2 | Mana leech % +6 |  |
| 194 | 195 | of Craftsmanship | 1 |  | yes | 14 | 8 | Max damage +1 |  |
| 203 | 204 | of Maiming | 42 |  | yes | 14 | 4 | Max damage +4 | 3-4 |
| 227 | 228 | of Worth | 15 |  | yes | 15 | 4 | Min damage +3 | 2-3 |
| 228 | 229 | of Measure | 37 |  | yes | 15 | 4 | Min damage +5 | 4-5 |
| 229 | 230 | of Excellence | 59 |  | yes | 15 | 4 | Min damage +9 | 6-9 |
| 230 | 231 | of Performance | 81 |  | no | 15 | 4 | Min damage +13 | 10-13 |
| 562 | 563 | of Poison Dagger | 24 |  | yes | 44 | 1 | Poison Dagger charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 237 | 238 | of Blight | 45 |  | yes | 16 | 2 | Poison damage +171 |  |
| 367 | 368 | of Remedy | 7 |  | yes | 29 | 3 | Poison length reduced % +25 |  |
| 268 | 269 | of Regeneration | 10 |  | yes | 19 | 4 | Replenish life +5 | 3-5 |
| 272 | 273 | of Regrowth | 55 |  | yes | 19 | 4 | Replenish life +9 | 6-9 |
| 780 | 781 | of Lethargy | 24 |  | yes | 44 | 1 | Sigil Lethargy charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 732 | 733 | of Strength | 1 | 4 | yes | 31 | 4 | Str +1 |  |
| 377 | 378 | of Strength | 5 |  | yes | 31 | 4 | Str +2 | 1-2 |
| 378 | 379 | of Might | 21 |  | yes | 31 | 3 | Str +5 | 3-5 |
| 379 | 380 | of the Ox | 38 |  | yes | 31 | 3 | Str +9 | 6-9 |
| 380 | 381 | of the Giant | 55 |  | yes | 31 | 3 | Str +15 | 10-15 |
| 381 | 382 | of the Titan | 74 |  | yes | 31 | 3 | Str +20 | 16-20 |
| 510 | 511 | of Telekinesis | 24 |  | yes | 44 | 1 | Telekinesis charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |

## Affix reference: helms, gloves and boots

Every prefix and suffix that can roll on helms, gloves and boots, with the same columns and rules as the charm, amulet and ring reference above. Generated from `data-perfect/magicprefix.txt` and `magicsuffix.txt`; only affixes that can roll in D2R are listed. Each list includes the affixes allowed on all armor, plus the ones for that slot.

**Notes for these slots:**
- **Circlets** (Circlet, Coronet, Tiara, Diadem) are helms and can roll everything in the helm list, plus many circlet affixes, such as +2 class skills and skill trees. See [Affix reference: circlets](#affix-reference-circlets) below.
- **Class helms** (Barbarian helms, Druid pelts) can roll the helm list, plus their class skill affixes.
- **Charged skills** marked "scale with item level" get their skill level and number of charges from the item's level when it's made, so the mod can't max them. The values shown are for item level 99.
- **Rare items** can use only the "Rare? yes" affixes, at most 3 prefixes and 3 suffixes, and no two from the same group.

### Helm

#### Helm prefixes (40)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 538 | 539 | Visionary | 25 |  | yes | 111 | 1 | AR % +1 per character level (+99 at level 99) |  |
| 663 | 664 | Azure | 1 | 4 | yes | 117 | 3 | Cold res +5 |  |
| 349 | 350 | Azure | 5 |  | yes | 117 | 2 | Cold res +10 | 5-10 |
| 350 | 351 | Lapis | 12 |  | yes | 117 | 4 | Cold res +20 | 11-20 |
| 352 | 353 | Cobalt | 18 |  | yes | 117 | 3 | Cold res +30 | 21-30 |
| 142 | 143 | Sturdy | 1 |  | yes | 101 | 9 | Enhanced defense % +20 | 10-20 |
| 143 | 144 | Sturdy | 4 |  | yes | 101 | 9 | Enhanced defense % +30 | 21-30 |
| 144 | 145 | Strong | 9 |  | yes | 101 | 8 | Enhanced defense % +40 | 31-40 |
| 145 | 146 | Glorious | 19 |  | yes | 101 | 8 | Enhanced defense % +50 | 41-50 |
| 146 | 147 | Blessed | 25 |  | yes | 101 | 7 | Enhanced defense % +65 | 51-65 |
| 147 | 148 | Saintly | 31 |  | yes | 101 | 7 | Enhanced defense % +80 | 66-80 |
| 148 | 149 | Holy | 36 |  | yes | 101 | 6 | Enhanced defense % +100 | 81-100 |
| 149 | 150 | Godly | 45 |  | no | 101 | 3 | Enhanced defense % +200 | 101-200 |
| 667 | 668 | Godly | 50 |  | yes | 101 | 1 | Enhanced defense % +200 | 101-200 |
| 664 | 665 | Crimson | 1 | 4 | yes | 118 | 3 | Fire res +5 |  |
| 600 | 601 | Crimson | 5 |  | yes | 118 | 4 | Fire res +10 | 5-10 |
| 369 | 370 | Russet | 12 |  | yes | 118 | 4 | Fire res +20 | 11-20 |
| 371 | 372 | Garnet | 18 |  | yes | 118 | 3 | Fire res +30 | 21-30 |
| 265 | 266 | Glimmering | 1 |  | yes | 112 | 1 | Light radius +1 |  |
| 266 | 267 | Glowing | 6 |  | yes | 112 | 1 | Light radius +2 |  |
| 665 | 666 | Tangerine | 1 | 4 | yes | 119 | 3 | Light res +5 |  |
| 388 | 389 | Tangerine | 5 |  | yes | 119 | 4 | Light res +10 | 5-10 |
| 389 | 390 | Ocher | 12 |  | yes | 119 | 4 | Light res +20 | 11-20 |
| 391 | 392 | Coral | 18 |  | yes | 119 | 3 | Light res +30 | 21-30 |
| 662 | 663 | Lizard's | 1 | 2 | yes | 115 | 4 | Mana +2 | 1-2 |
| 303 | 304 | Lizard's | 3 |  | yes | 115 | 4 | Mana +5 | 3-5 |
| 539 | 540 | Mnemonic | 25 |  | yes | 115 | 1 | Mana +0.75 per character level (+74 at level 99) |  |
| 666 | 667 | Beryl | 1 | 4 | yes | 120 | 3 | Poison res +5 |  |
| 408 | 409 | Beryl | 5 |  | yes | 120 | 4 | Poison res +10 | 5-10 |
| 409 | 410 | Viridian | 12 |  | yes | 120 | 4 | Poison res +20 | 11-20 |
| 411 | 412 | Jade | 18 |  | yes | 120 | 3 | Poison res +30 | 21-30 |
| 419 | 420 | Mechanist's | 10 |  | yes | 122 | 3 | Sockets +2 | 1-2 |
| 420 | 421 | Artificer's | 33 |  | no | 122 | 2 | Sockets + |  |
| 421 | 422 | Jeweler's | 55 |  | no | 122 | 1 | Sockets + |  |
| 507 | 508 | Mentalist's | 20 |  | yes | 125 | 1 | +1 Assassin tree 2 (Claw Mastery) |  |
| 508 | 509 | Psychic | 40 |  | yes | 125 | 1 | +2 Assassin tree 2 (Claw Mastery) |  |
| 509 | 510 | Shadow | 60 |  | no | 125 | 1 | +3 Assassin tree 2 (Claw Mastery) |  |
| 480 | 481 | Expert's | 20 |  | yes | 125 | 1 | +1 Barbarian tree 1 (Bash) |  |
| 481 | 482 | Veteran's | 40 |  | yes | 125 | 1 | +2 Barbarian tree 1 (Bash) |  |
| 482 | 483 | Master's | 60 |  | no | 125 | 1 | +3 Barbarian tree 1 (Bash) |  |

#### Helm suffixes (25)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 420 | 421 | of Charged Shield | 6 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Charged Bolt when struck |  |
| 433 | 434 | of Nova Shield | 18 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Nova when struck |  |
| 421 | 422 | of Charged Shield | 16 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Charged Bolt when struck |  |
| 434 | 435 | of Nova Shield | 28 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Nova when struck |  |
| 422 | 423 | of Charged Shield | 26 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Charged Bolt when struck |  |
| 435 | 436 | of Nova Shield | 38 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Nova when struck |  |
| 427 | 428 | of Frost Shield | 12 |  | yes | 44 | 1 | 5% chance to cast lvl 3 Frost Nova when struck |  |
| 739 | 740 | of Energy | 1 | 4 | yes | 23 | 4 | Energy +1 |  |
| 303 | 304 | of Energy | 4 |  | yes | 23 | 3 | Energy +3 | 1-3 |
| 304 | 305 | of the Mind | 10 |  | yes | 23 | 3 | Energy +6 | 4-6 |
| 305 | 306 | of Brilliance | 16 |  | yes | 23 | 3 | Energy +10 | 7-10 |
| 306 | 307 | of Sorcery | 26 |  | no | 23 | 3 | Energy +15 | 11-15 |
| 261 | 262 | of Balance | 5 |  | yes | 18 | 4 | FHR % +10 |  |
| 403 | 404 | of Ages | 50 |  | no | 39 | 1 | Indestructible + |  |
| 326 | 327 | of the Jackal | 8 |  | yes | 26 | 3 | Life +5 | 1-5 |
| 327 | 328 | of the Fox | 17 |  | yes | 26 | 3 | Life +10 | 6-10 |
| 328 | 329 | of the Wolf | 34 |  | yes | 26 | 3 | Life +20 | 11-20 |
| 329 | 330 | of the Tiger | 51 |  | yes | 26 | 3 | Life +30 | 21-30 |
| 330 | 331 | of the Mammoth | 68 |  | yes | 26 | 3 | Life +40 | 31-40 |
| 309 | 310 | of Light | 6 |  | yes | 25 | 1 | Light radius +1; Attack rating +15 |  |
| 310 | 311 | of Radiance | 15 |  | yes | 25 | 1 | Light radius +3; Attack rating +30 |  |
| 311 | 312 | of the Sun | 17 |  | yes | 25 | 1 | Light radius +5; AR % +5 |  |
| 367 | 368 | of Remedy | 7 |  | yes | 29 | 3 | Poison length reduced % +25 |  |
| 401 | 402 | of Self-Repair | 3 |  | yes | 37 | 3 | Repair 1 durability every N s + |  |
| 402 | 403 | of Fast Repair | 20 |  | yes | 37 | 2 | Repair 1 durability every N s + |  |

### Gloves

#### Gloves prefixes (44)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 237 | 238 | Bronze | 1 |  | yes | 110 | 8 | Attack rating +20 | 10-20 |
| 663 | 664 | Azure | 1 | 4 | yes | 117 | 3 | Cold res +5 |  |
| 349 | 350 | Azure | 5 |  | yes | 117 | 2 | Cold res +10 | 5-10 |
| 350 | 351 | Lapis | 12 |  | yes | 117 | 4 | Cold res +20 | 11-20 |
| 352 | 353 | Cobalt | 18 |  | yes | 117 | 3 | Cold res +30 | 21-30 |
| 520 | 521 | Paleocene | 30 |  | yes | 101 | 3 | Defense +0.5 per character level (+49 at level 99) |  |
| 142 | 143 | Sturdy | 1 |  | yes | 101 | 9 | Enhanced defense % +20 | 10-20 |
| 143 | 144 | Sturdy | 4 |  | yes | 101 | 9 | Enhanced defense % +30 | 21-30 |
| 144 | 145 | Strong | 9 |  | yes | 101 | 8 | Enhanced defense % +40 | 31-40 |
| 145 | 146 | Glorious | 19 |  | yes | 101 | 8 | Enhanced defense % +50 | 41-50 |
| 146 | 147 | Blessed | 25 |  | yes | 101 | 7 | Enhanced defense % +65 | 51-65 |
| 147 | 148 | Saintly | 31 |  | yes | 101 | 7 | Enhanced defense % +80 | 66-80 |
| 148 | 149 | Holy | 36 |  | yes | 101 | 6 | Enhanced defense % +100 | 81-100 |
| 149 | 150 | Godly | 45 |  | no | 101 | 3 | Enhanced defense % +200 | 101-200 |
| 667 | 668 | Godly | 50 |  | yes | 101 | 1 | Enhanced defense % +200 | 101-200 |
| 664 | 665 | Crimson | 1 | 4 | yes | 118 | 3 | Fire res +5 |  |
| 600 | 601 | Crimson | 5 |  | yes | 118 | 4 | Fire res +10 | 5-10 |
| 369 | 370 | Russet | 12 |  | yes | 118 | 4 | Fire res +20 | 11-20 |
| 371 | 372 | Garnet | 18 |  | yes | 118 | 3 | Fire res +30 | 21-30 |
| 265 | 266 | Glimmering | 1 |  | yes | 112 | 1 | Light radius +1 |  |
| 266 | 267 | Glowing | 6 |  | yes | 112 | 1 | Light radius +2 |  |
| 665 | 666 | Tangerine | 1 | 4 | yes | 119 | 3 | Light res +5 |  |
| 388 | 389 | Tangerine | 5 |  | yes | 119 | 4 | Light res +10 | 5-10 |
| 389 | 390 | Ocher | 12 |  | yes | 119 | 4 | Light res +20 | 11-20 |
| 391 | 392 | Coral | 18 |  | yes | 119 | 3 | Light res +30 | 21-30 |
| 306 | 307 | Serpent's | 37 |  | yes | 115 | 2 | Mana +20 | 11-20 |
| 309 | 310 | Dragon's | 52 |  | yes | 115 | 2 | Mana +40 | 31-40 |
| 211 | 212 | Rugged | 1 |  | yes | 109 | 4 | Max stamina +10 | 5-10 |
| 666 | 667 | Beryl | 1 | 4 | yes | 120 | 3 | Poison res +5 |  |
| 408 | 409 | Beryl | 5 |  | yes | 120 | 4 | Poison res +10 | 5-10 |
| 409 | 410 | Viridian | 12 |  | yes | 120 | 4 | Poison res +20 | 11-20 |
| 411 | 412 | Jade | 18 |  | yes | 120 | 3 | Poison res +30 | 21-30 |
| 432 | 433 | Fletcher's | 20 |  | yes | 125 | 1 | +1 Amazon tree 1 (Magic Arrow) |  |
| 433 | 434 | Bowyer's | 40 |  | yes | 125 | 1 | +2 Amazon tree 1 (Magic Arrow) |  |
| 434 | 435 | Archer's | 60 |  | no | 125 | 1 | +3 Amazon tree 1 (Magic Arrow) |  |
| 435 | 436 | Acrobat's | 20 |  | yes | 125 | 1 | +1 Amazon tree 2 (Inner Sight) |  |
| 436 | 437 | Gymnast's | 40 |  | yes | 125 | 1 | +2 Amazon tree 2 (Inner Sight) |  |
| 437 | 438 | Athlete's | 60 |  | no | 125 | 1 | +3 Amazon tree 2 (Inner Sight) |  |
| 438 | 439 | Harpoonist's | 20 |  | yes | 125 | 1 | +1 Amazon tree 3 (Jab) |  |
| 439 | 440 | Spearmaiden's | 40 |  | yes | 125 | 1 | +2 Amazon tree 3 (Jab) |  |
| 440 | 441 | Lancer's | 60 |  | no | 125 | 1 | +3 Amazon tree 3 (Jab) |  |
| 510 | 511 | Shogukusha's | 20 |  | yes | 125 | 1 | +1 Assassin tree 3 (Tiger Strike) |  |
| 511 | 512 | Sensei's | 40 |  | yes | 125 | 1 | +2 Assassin tree 3 (Tiger Strike) |  |
| 512 | 513 | Kenshi's | 60 |  | no | 125 | 1 | +3 Assassin tree 3 (Tiger Strike) |  |

#### Gloves suffixes (48)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 420 | 421 | of Charged Shield | 6 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Charged Bolt when struck |  |
| 433 | 434 | of Nova Shield | 18 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Nova when struck |  |
| 421 | 422 | of Charged Shield | 16 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Charged Bolt when struck |  |
| 434 | 435 | of Nova Shield | 28 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Nova when struck |  |
| 422 | 423 | of Charged Shield | 26 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Charged Bolt when struck |  |
| 435 | 436 | of Nova Shield | 38 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Nova when struck |  |
| 427 | 428 | of Frost Shield | 12 |  | yes | 44 | 1 | 5% chance to cast lvl 3 Frost Nova when struck |  |
| 784 | 785 | of Apocalypse | 72 |  | yes | 44 | 1 | Apocalypse charges (scale with item level: up to lvl 1, 22 charges at ilvl 99) |  |
| 486 | 487 | of Charged Strike | 68 |  | yes | 44 | 1 | Charged Strike charges (scale with item level: up to lvl 3, 27 charges at ilvl 99) |  |
| 466 | 467 | of Cold Arrows | 47 |  | yes | 44 | 1 | Cold Arrow charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 729 | 730 | of Dexterity | 1 | 12 | yes | 17 | 4 | Dex +1 |  |
| 245 | 246 | of Dexterity | 6 |  | yes | 17 | 4 | Dex +2 | 1-2 |
| 246 | 247 | of Skill | 22 |  | yes | 17 | 3 | Dex +5 | 3-5 |
| 247 | 248 | of Accuracy | 39 |  | yes | 17 | 3 | Dex +9 | 6-9 |
| 248 | 249 | of Precision | 56 |  | yes | 17 | 3 | Dex +15 | 10-15 |
| 249 | 250 | of Perfection | 75 |  | no | 17 | 3 | Dex +20 | 16-20 |
| 474 | 475 | of Exploding Arrows | 69 |  | yes | 44 | 1 | Exploding Arrow charges (scale with item level: up to lvl 4, 30 charges at ilvl 99) |  |
| 460 | 461 | of Fire Arrows | 40 |  | yes | 44 | 1 | Fire Arrow charges (scale with item level: up to lvl 6, 35 charges at ilvl 99) |  |
| 186 | 187 | of Flame | 40 |  | yes | 12 | 2 | Fire dmg min +1; Fire dmg max +6 | 2-6 |
| 494 | 495 | of Freezing Arrows | 94 |  | yes | 44 | 1 | Freezing Arrow charges (scale with item level: up to lvl 2, 25 charges at ilvl 99) |  |
| 277 | 278 | of Wealth | 17 |  | yes | 21 | 4 | Gold find % +80 | 41-80 |
| 181 | 182 | of Warmth | 10 |  | yes | 11 | 4 | Half freeze +1 |  |
| 674 | 675 | of Readiness | 20 |  | yes | 7 | 2 | IAS % +10 |  |
| 169 | 170 | of Alacrity | 43 |  | yes | 7 | 4 | IAS % +20 |  |
| 482 | 483 | of Ice Arrows | 72 |  | yes | 44 | 1 | Ice Arrow charges (scale with item level: up to lvl 3, 27 charges at ilvl 99) |  |
| 403 | 404 | of Ages | 50 |  | no | 39 | 1 | Indestructible + |  |
| 462 | 463 | of Inner Sight | 50 |  | yes | 44 | 1 | Inner Sight charges (scale with item level: up to lvl 4, 30 charges at ilvl 99) |  |
| 357 | 358 | of the Leech | 34 |  | yes | 27 | 4 | Life leech % +3 |  |
| 309 | 310 | of Light | 6 |  | yes | 25 | 1 | Light radius +1; Attack rating +15 |  |
| 311 | 312 | of the Sun | 17 |  | yes | 25 | 1 | Light radius +5; AR % +5 |  |
| 496 | 497 | of Lightning Strike | 90 |  | yes | 44 | 1 | Lightning Strike charges (scale with item level: up to lvl 2, 25 charges at ilvl 99) |  |
| 285 | 286 | of Chance | 12 |  | yes | 22 | 4 | MF % +15 | 5-15 |
| 286 | 287 | of Fortune | 16 |  | yes | 22 | 4 | MF % +25 | 16-25 |
| 364 | 365 | of the Bat | 35 |  | yes | 28 | 4 | Mana leech % +3 |  |
| 468 | 469 | of Multiple Shot | 63 |  | yes | 44 | 1 | Multiple Shot charges (scale with item level: up to lvl 4, 30 charges at ilvl 99) |  |
| 562 | 563 | of Poison Dagger | 24 |  | yes | 44 | 1 | Poison Dagger charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 596 | 597 | of Poison Novas | 72 |  | yes | 44 | 1 | Poison Nova charges (scale with item level: up to lvl 1, 22 charges at ilvl 99) |  |
| 367 | 368 | of Remedy | 7 |  | yes | 29 | 3 | Poison length reduced % +25 |  |
| 470 | 471 | of Power Strike | 55 |  | yes | 44 | 1 | Power Strike charges (scale with item level: up to lvl 4, 30 charges at ilvl 99) |  |
| 401 | 402 | of Self-Repair | 3 |  | yes | 37 | 3 | Repair 1 durability every N s + |  |
| 402 | 403 | of Fast Repair | 20 |  | yes | 37 | 2 | Repair 1 durability every N s + |  |
| 269 | 270 | of Regeneration | 40 |  | yes | 19 | 4 | Replenish life +5 | 3-5 |
| 731 | 732 | of Strength | 1 | 11 | yes | 31 | 4 | Str +1 |  |
| 382 | 383 | of Strength | 12 |  | yes | 31 | 3 | Str +2 | 1-2 |
| 383 | 384 | of Might | 33 |  | yes | 31 | 3 | Str +5 | 3-5 |
| 384 | 385 | of the Ox | 45 |  | yes | 31 | 3 | Str +9 | 6-9 |
| 385 | 386 | of the Giant | 59 |  | yes | 31 | 3 | Str +15 | 10-15 |
| 560 | 561 | of Weaken | 24 |  | yes | 44 | 1 | Weaken charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |

### Boots

#### Boots prefixes (40)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 663 | 664 | Azure | 1 | 4 | yes | 117 | 3 | Cold res +5 |  |
| 349 | 350 | Azure | 5 |  | yes | 117 | 2 | Cold res +10 | 5-10 |
| 350 | 351 | Lapis | 12 |  | yes | 117 | 4 | Cold res +20 | 11-20 |
| 352 | 353 | Cobalt | 18 |  | yes | 117 | 3 | Cold res +30 | 21-30 |
| 354 | 355 | Sapphire | 25 |  | yes | 117 | 3 | Cold res +40 | 31-40 |
| 520 | 521 | Paleocene | 30 |  | yes | 101 | 3 | Defense +0.5 per character level (+49 at level 99) |  |
| 142 | 143 | Sturdy | 1 |  | yes | 101 | 9 | Enhanced defense % +20 | 10-20 |
| 143 | 144 | Sturdy | 4 |  | yes | 101 | 9 | Enhanced defense % +30 | 21-30 |
| 144 | 145 | Strong | 9 |  | yes | 101 | 8 | Enhanced defense % +40 | 31-40 |
| 145 | 146 | Glorious | 19 |  | yes | 101 | 8 | Enhanced defense % +50 | 41-50 |
| 146 | 147 | Blessed | 25 |  | yes | 101 | 7 | Enhanced defense % +65 | 51-65 |
| 147 | 148 | Saintly | 31 |  | yes | 101 | 7 | Enhanced defense % +80 | 66-80 |
| 148 | 149 | Holy | 36 |  | yes | 101 | 6 | Enhanced defense % +100 | 81-100 |
| 149 | 150 | Godly | 45 |  | no | 101 | 3 | Enhanced defense % +200 | 101-200 |
| 667 | 668 | Godly | 50 |  | yes | 101 | 1 | Enhanced defense % +200 | 101-200 |
| 664 | 665 | Crimson | 1 | 4 | yes | 118 | 3 | Fire res +5 |  |
| 600 | 601 | Crimson | 5 |  | yes | 118 | 4 | Fire res +10 | 5-10 |
| 369 | 370 | Russet | 12 |  | yes | 118 | 4 | Fire res +20 | 11-20 |
| 371 | 372 | Garnet | 18 |  | yes | 118 | 3 | Fire res +30 | 21-30 |
| 373 | 374 | Ruby | 25 |  | yes | 118 | 3 | Fire res +40 | 31-40 |
| 661 | 662 | Tireless | 1 | 5 | yes | 108 | 4 | Heal stamina % +10 |  |
| 200 | 201 | Tireless | 6 |  | yes | 108 | 4 | Heal stamina % +25 |  |
| 201 | 202 | Tireless | 14 |  | yes | 108 | 4 | Heal stamina % +50 |  |
| 265 | 266 | Glimmering | 1 |  | yes | 112 | 1 | Light radius +1 |  |
| 266 | 267 | Glowing | 6 |  | yes | 112 | 1 | Light radius +2 |  |
| 665 | 666 | Tangerine | 1 | 4 | yes | 119 | 3 | Light res +5 |  |
| 388 | 389 | Tangerine | 5 |  | yes | 119 | 4 | Light res +10 | 5-10 |
| 389 | 390 | Ocher | 12 |  | yes | 119 | 4 | Light res +20 | 11-20 |
| 391 | 392 | Coral | 18 |  | yes | 119 | 3 | Light res +30 | 21-30 |
| 393 | 394 | Amber | 25 |  | yes | 119 | 3 | Light res +40 | 31-40 |
| 306 | 307 | Serpent's | 37 |  | yes | 115 | 2 | Mana +20 | 11-20 |
| 309 | 310 | Dragon's | 52 |  | yes | 115 | 2 | Mana +40 | 31-40 |
| 211 | 212 | Rugged | 1 |  | yes | 109 | 4 | Max stamina +10 | 5-10 |
| 212 | 213 | Rugged | 8 |  | yes | 109 | 4 | Max stamina +20 | 11-20 |
| 214 | 215 | Vigorous | 16 |  | yes | 109 | 4 | Max stamina +30 | 21-30 |
| 666 | 667 | Beryl | 1 | 4 | yes | 120 | 3 | Poison res +5 |  |
| 408 | 409 | Beryl | 5 |  | yes | 120 | 4 | Poison res +10 | 5-10 |
| 409 | 410 | Viridian | 12 |  | yes | 120 | 4 | Poison res +20 | 11-20 |
| 411 | 412 | Jade | 18 |  | yes | 120 | 3 | Poison res +30 | 21-30 |
| 413 | 414 | Emerald | 25 |  | yes | 120 | 3 | Poison res +40 | 31-40 |

#### Boots suffixes (30)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 420 | 421 | of Charged Shield | 6 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Charged Bolt when struck |  |
| 433 | 434 | of Nova Shield | 18 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Nova when struck |  |
| 421 | 422 | of Charged Shield | 16 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Charged Bolt when struck |  |
| 434 | 435 | of Nova Shield | 28 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Nova when struck |  |
| 422 | 423 | of Charged Shield | 26 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Charged Bolt when struck |  |
| 435 | 436 | of Nova Shield | 38 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Nova when struck |  |
| 427 | 428 | of Frost Shield | 12 |  | yes | 44 | 1 | 5% chance to cast lvl 3 Frost Nova when struck |  |
| 729 | 730 | of Dexterity | 1 | 12 | yes | 17 | 4 | Dex +1 |  |
| 250 | 251 | of Dexterity | 13 |  | yes | 17 | 3 | Dex +3 | 2-3 |
| 251 | 252 | of Skill | 34 |  | yes | 17 | 3 | Dex +5 | 4-5 |
| 252 | 253 | of Accuracy | 46 |  | yes | 17 | 3 | Dex +9 | 6-9 |
| 253 | 254 | of Precision | 60 |  | no | 17 | 3 | Dex +15 | 10-15 |
| 261 | 262 | of Balance | 5 |  | yes | 18 | 4 | FHR % +10 |  |
| 393 | 394 | of Pacing | 12 |  | yes | 35 | 3 | FRW % +10 |  |
| 394 | 395 | of Haste | 22 |  | yes | 35 | 4 | FRW % +20 |  |
| 395 | 396 | of Speed | 37 |  | yes | 35 | 4 | FRW % +30 |  |
| 397 | 398 | of Acceleration | 51 |  | no | 35 | 4 | FRW % +40 |  |
| 396 | 397 | of Traveling | 65 |  | no | 35 | 4 | FRW % +30; Slower stamina drain % +90 | 80-90 |
| 277 | 278 | of Wealth | 17 |  | yes | 21 | 4 | Gold find % +80 | 41-80 |
| 181 | 182 | of Warmth | 10 |  | yes | 11 | 4 | Half freeze +1 |  |
| 403 | 404 | of Ages | 50 |  | no | 39 | 1 | Indestructible + |  |
| 192 | 193 | of Shock | 50 |  | yes | 13 | 2 | Light dmg min +1; Light dmg max +23 | 11-23 |
| 309 | 310 | of Light | 6 |  | yes | 25 | 1 | Light radius +1; Attack rating +15 |  |
| 285 | 286 | of Chance | 12 |  | yes | 22 | 4 | MF % +15 | 5-15 |
| 286 | 287 | of Fortune | 16 |  | yes | 22 | 4 | MF % +25 | 16-25 |
| 288 | 289 | of Luck | 26 |  | no | 22 | 4 | MF % +35 | 26-35 |
| 367 | 368 | of Remedy | 7 |  | yes | 29 | 3 | Poison length reduced % +25 |  |
| 401 | 402 | of Self-Repair | 3 |  | yes | 37 | 3 | Repair 1 durability every N s + |  |
| 402 | 403 | of Fast Repair | 20 |  | yes | 37 | 2 | Repair 1 durability every N s + |  |
| 270 | 271 | of Regeneration | 70 |  | yes | 19 | 4 | Replenish life +5 | 3-5 |

## Affix reference: circlets

Every prefix and suffix that can roll on circlets (Circlet, Coronet, Tiara, Diadem), with the same columns and rules as the references above. A circlet counts as a helm, so these lists include everything in the helm list, plus the affixes allowed on all armor and the circlet ones. 106 prefixes and 101 suffixes here come from circlets, not from the helm list. Most of them are shared with amulets.

**Notes for circlets:**
- **Class skills:** the +2 class skill prefixes (such as Arch-Devil's, +2 Warlock skills, item level 90) and the +1 to +3 skill tree prefixes can roll on circlets, the same as on amulets.
- **Sockets:** Mechanist's (+2 sockets with the mod, rare allowed), Artificer's and Jeweler's (magic only, as many sockets as the base allows) are the socket prefixes. Circlets and Coronets allow up to 2 sockets, Tiaras and Diadems up to 3.
- **Max damage suffixes:** of Craftsmanship, of Quality and of Maiming (+2 to +12 max damage) roll only on circlets.
- **Base items and affix level:** each circlet base adds a bonus to its item level when picking affixes: Circlet +3, Coronet +8, Tiara +13, Diadem +18. So a **Diadem** can roll every tier at any item level, while level 90 affixes (the +2 class skill prefixes) need item level 77 on a Tiara, 82 on a Coronet and 87 on a Circlet.
- **Rare items** can use only the "Rare? yes" affixes, at most 3 prefixes and 3 suffixes, and no two from the same group.

### Circlet prefixes (146)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 538 | 539 | Visionary | 25 |  | yes | 111 | 1 | AR % +1 per character level (+99 at level 99) |  |
| 422 | 423 | Assamic | 3 |  | yes | 123 | 2 | AR vs demons +50; Damage to demons % +25 | 25-50, 10-25 |
| 423 | 424 | Arcadian | 15 |  | yes | 123 | 2 | AR vs demons +100; Damage to demons % +50 | 51-100, 26-50 |
| 327 | 328 | Shimmering | 8 |  | yes | 116 | 5 | All res +7 | 3-7 |
| 328 | 329 | Rainbow | 21 |  | yes | 116 | 5 | All res +11 | 8-11 |
| 329 | 330 | Scintillating | 34 |  | yes | 116 | 5 | All res +15 | 12-15 |
| 330 | 331 | Prismatic | 42 |  | yes | 116 | 4 | All res +20 | 16-20 |
| 331 | 332 | Chromatic | 55 |  | no | 116 | 3 | All res +30 | 21-30 |
| 237 | 238 | Bronze | 1 |  | yes | 110 | 8 | Attack rating +20 | 10-20 |
| 238 | 239 | Iron | 4 |  | yes | 110 | 8 | Attack rating +40 | 21-40 |
| 239 | 240 | Steel | 8 |  | yes | 110 | 7 | Attack rating +60 | 41-60 |
| 240 | 241 | Silver | 12 |  | yes | 110 | 7 | Attack rating +80 | 61-80 |
| 241 | 242 | Gold | 17 |  | yes | 110 | 6 | Attack rating +100 | 81-100 |
| 242 | 243 | Platinum | 22 |  | yes | 110 | 6 | Attack rating +120 | 101-120 |
| 540 | 541 | Snowflake | 25 |  | yes | 137 | 3 | Cold dmg min +9; Cold dmg max +30 | 6-9, 19-30 |
| 663 | 664 | Azure | 1 | 4 | yes | 117 | 3 | Cold res +5 |  |
| 349 | 350 | Azure | 5 |  | yes | 117 | 2 | Cold res +10 | 5-10 |
| 350 | 351 | Lapis | 12 |  | yes | 117 | 4 | Cold res +20 | 11-20 |
| 352 | 353 | Cobalt | 18 |  | yes | 117 | 3 | Cold res +30 | 21-30 |
| 354 | 355 | Sapphire | 25 |  | yes | 117 | 3 | Cold res +40 | 31-40 |
| 185 | 186 | Jagged | 1 |  | yes | 105 | 9 | Enhanced damage % +20 | 10-20 |
| 186 | 187 | Deadly | 5 |  | yes | 105 | 9 | Enhanced damage % +30 | 21-30 |
| 142 | 143 | Sturdy | 1 |  | yes | 101 | 9 | Enhanced defense % +20 | 10-20 |
| 143 | 144 | Sturdy | 4 |  | yes | 101 | 9 | Enhanced defense % +30 | 21-30 |
| 144 | 145 | Strong | 9 |  | yes | 101 | 8 | Enhanced defense % +40 | 31-40 |
| 145 | 146 | Glorious | 19 |  | yes | 101 | 8 | Enhanced defense % +50 | 41-50 |
| 146 | 147 | Blessed | 25 |  | yes | 101 | 7 | Enhanced defense % +65 | 51-65 |
| 147 | 148 | Saintly | 31 |  | yes | 101 | 7 | Enhanced defense % +80 | 66-80 |
| 148 | 149 | Holy | 36 |  | yes | 101 | 6 | Enhanced defense % +100 | 81-100 |
| 149 | 150 | Godly | 45 |  | no | 101 | 3 | Enhanced defense % +200 | 101-200 |
| 667 | 668 | Godly | 50 |  | yes | 101 | 1 | Enhanced defense % +200 | 101-200 |
| 544 | 545 | Ember | 25 |  | yes | 138 | 3 | Fire dmg min +25; Fire dmg max +60 | 16-25, 31-60 |
| 664 | 665 | Crimson | 1 | 4 | yes | 118 | 3 | Fire res +5 |  |
| 600 | 601 | Crimson | 5 |  | yes | 118 | 4 | Fire res +10 | 5-10 |
| 369 | 370 | Russet | 12 |  | yes | 118 | 4 | Fire res +20 | 11-20 |
| 371 | 372 | Garnet | 18 |  | yes | 118 | 3 | Fire res +30 | 21-30 |
| 373 | 374 | Ruby | 25 |  | yes | 118 | 3 | Fire res +40 | 31-40 |
| 549 | 550 | Static | 25 |  | yes | 139 | 3 | Light dmg min +1; Light dmg max +120 | 49-120 |
| 265 | 266 | Glimmering | 1 |  | yes | 112 | 1 | Light radius +1 |  |
| 266 | 267 | Glowing | 6 |  | yes | 112 | 1 | Light radius +2 |  |
| 665 | 666 | Tangerine | 1 | 4 | yes | 119 | 3 | Light res +5 |  |
| 388 | 389 | Tangerine | 5 |  | yes | 119 | 4 | Light res +10 | 5-10 |
| 389 | 390 | Ocher | 12 |  | yes | 119 | 4 | Light res +20 | 11-20 |
| 391 | 392 | Coral | 18 |  | yes | 119 | 3 | Light res +30 | 21-30 |
| 393 | 394 | Amber | 25 |  | yes | 119 | 3 | Light res +40 | 31-40 |
| 280 | 281 | Felicitous | 5 |  | yes | 114 | 4 | MF % +10 | 5-10 |
| 281 | 282 | Fortuitous | 12 |  | no | 114 | 4 | MF % +15 | 11-15 |
| 662 | 663 | Lizard's | 1 | 2 | yes | 115 | 4 | Mana +2 | 1-2 |
| 303 | 304 | Lizard's | 3 |  | yes | 115 | 4 | Mana +5 | 3-5 |
| 304 | 305 | Snake's | 6 |  | yes | 115 | 4 | Mana +10 | 5-10 |
| 305 | 306 | Serpent's | 14 |  | yes | 115 | 3 | Mana +20 | 11-20 |
| 307 | 308 | Drake's | 20 |  | yes | 115 | 2 | Mana +30 | 21-30 |
| 308 | 309 | Dragon's | 24 |  | yes | 115 | 2 | Mana +40 | 31-40 |
| 539 | 540 | Mnemonic | 25 |  | yes | 115 | 1 | Mana +0.75 per character level (+74 at level 99) |  |
| 310 | 311 | Wyrm's | 30 |  | yes | 115 | 2 | Mana +60 | 41-60 |
| 311 | 312 | Great Wyrm's | 37 |  | yes | 115 | 2 | Mana +90 | 61-90 |
| 312 | 313 | Bahamut's | 45 |  | no | 115 | 2 | Mana +120 | 91-120 |
| 416 | 417 | Triumphant | 3 |  | yes | 121 | 4 | Mana per kill +1 |  |
| 417 | 418 | Victorious | 17 |  | yes | 121 | 4 | Mana per kill +5 | 2-5 |
| 211 | 212 | Rugged | 1 |  | yes | 109 | 4 | Max stamina +10 | 5-10 |
| 213 | 214 | Rugged | 8 |  | yes | 109 | 4 | Max stamina +20 | 11-20 |
| 554 | 555 | Septic | 1 |  | yes | 140 | 3 | Poison damage +31 |  |
| 666 | 667 | Beryl | 1 | 4 | yes | 120 | 3 | Poison res +5 |  |
| 408 | 409 | Beryl | 5 |  | yes | 120 | 4 | Poison res +10 | 5-10 |
| 409 | 410 | Viridian | 12 |  | yes | 120 | 4 | Poison res +20 | 11-20 |
| 411 | 412 | Jade | 18 |  | yes | 120 | 3 | Poison res +30 | 21-30 |
| 413 | 414 | Emerald | 25 |  | yes | 120 | 3 | Poison res +40 | 31-40 |
| 419 | 420 | Mechanist's | 10 |  | yes | 122 | 3 | Sockets +2 | 1-2 |
| 420 | 421 | Artificer's | 33 |  | no | 122 | 2 | Sockets + |  |
| 421 | 422 | Jeweler's | 55 |  | no | 122 | 1 | Sockets + |  |
| 559 | 560 | Maiden's | 36 |  | yes | 125 | 4 | +1 Amazon skills |  |
| 560 | 561 | Valkyrie's | 90 |  | yes | 125 | 2 | +2 Amazon skills |  |
| 435 | 436 | Acrobat's | 20 |  | yes | 125 | 1 | +1 Amazon tree 2 (Inner Sight) |  |
| 436 | 437 | Gymnast's | 40 |  | yes | 125 | 1 | +2 Amazon tree 2 (Inner Sight) |  |
| 437 | 438 | Athlete's | 60 |  | no | 125 | 1 | +3 Amazon tree 2 (Inner Sight) |  |
| 587 | 588 | Magekiller's | 36 |  | yes | 125 | 4 | +1 Assassin skills |  |
| 588 | 589 | Witch-hunter's | 90 |  | yes | 125 | 2 | +2 Assassin skills |  |
| 504 | 505 | Entrapping | 20 |  | yes | 125 | 1 | +1 Assassin tree 1 (Fire Trauma) |  |
| 505 | 506 | Trickster's | 40 |  | yes | 125 | 1 | +2 Assassin tree 1 (Fire Trauma) |  |
| 506 | 507 | Cunning | 60 |  | no | 125 | 1 | +3 Assassin tree 1 (Fire Trauma) |  |
| 507 | 508 | Mentalist's | 20 |  | yes | 125 | 1 | +1 Assassin tree 2 (Claw Mastery) |  |
| 508 | 509 | Psychic | 40 |  | yes | 125 | 1 | +2 Assassin tree 2 (Claw Mastery) |  |
| 509 | 510 | Shadow | 60 |  | no | 125 | 1 | +3 Assassin tree 2 (Claw Mastery) |  |
| 510 | 511 | Shogukusha's | 20 |  | yes | 125 | 1 | +1 Assassin tree 3 (Tiger Strike) |  |
| 511 | 512 | Sensei's | 40 |  | yes | 125 | 1 | +2 Assassin tree 3 (Tiger Strike) |  |
| 512 | 513 | Kenshi's | 60 |  | no | 125 | 1 | +3 Assassin tree 3 (Tiger Strike) |  |
| 577 | 578 | Slayer's | 36 |  | yes | 125 | 4 | +1 Barbarian skills |  |
| 578 | 579 | Berserker's | 90 |  | yes | 125 | 2 | +2 Barbarian skills |  |
| 480 | 481 | Expert's | 20 |  | yes | 125 | 1 | +1 Barbarian tree 1 (Bash) |  |
| 481 | 482 | Veteran's | 40 |  | yes | 125 | 1 | +2 Barbarian tree 1 (Bash) |  |
| 482 | 483 | Master's | 60 |  | no | 125 | 1 | +3 Barbarian tree 1 (Bash) |  |
| 583 | 584 | Shaman's | 36 |  | yes | 125 | 4 | +1 Druid skills |  |
| 584 | 585 | Hierophant's | 90 |  | yes | 125 | 2 | +2 Druid skills |  |
| 492 | 493 | Trainer's | 20 |  | yes | 125 | 1 | +1 Druid tree 1 (Raven) |  |
| 493 | 494 | Caretaker's | 40 |  | yes | 125 | 1 | +2 Druid tree 1 (Raven) |  |
| 494 | 495 | Keeper's | 60 |  | no | 125 | 1 | +3 Druid tree 1 (Raven) |  |
| 495 | 496 | Spiritual | 20 |  | yes | 125 | 1 | +1 Druid tree 2 (Wearwolf) |  |
| 496 | 497 | Feral | 40 |  | yes | 125 | 1 | +2 Druid tree 2 (Wearwolf) |  |
| 497 | 498 | Communal | 60 |  | no | 125 | 1 | +3 Druid tree 2 (Wearwolf) |  |
| 498 | 499 | Nature's | 20 |  | yes | 125 | 1 | +1 Druid tree 3 (Firestorm) |  |
| 499 | 500 | Terra's | 40 |  | yes | 125 | 1 | +2 Druid tree 3 (Firestorm) |  |
| 500 | 501 | Gaea's | 60 |  | no | 125 | 1 | +3 Druid tree 3 (Firestorm) |  |
| 569 | 570 | Summoner's | 36 |  | yes | 125 | 4 | +1 Necromancer skills |  |
| 570 | 571 | Necromancer's | 90 |  | yes | 125 | 2 | +2 Necromancer skills |  |
| 456 | 457 | Hexing | 20 |  | yes | 125 | 1 | +1 Necromancer tree 1 (Amplify Damage) |  |
| 457 | 458 | Blighting | 40 |  | yes | 125 | 1 | +2 Necromancer tree 1 (Amplify Damage) |  |
| 458 | 459 | Accursed | 60 |  | no | 125 | 1 | +3 Necromancer tree 1 (Amplify Damage) |  |
| 459 | 460 | Fungal | 20 |  | yes | 125 | 1 | +1 Necromancer tree 2 (Teeth) |  |
| 460 | 461 | Noxious | 40 |  | yes | 125 | 1 | +2 Necromancer tree 2 (Teeth) |  |
| 461 | 462 | Venomous | 60 |  | no | 125 | 1 | +3 Necromancer tree 2 (Teeth) |  |
| 462 | 463 | Graverobber's | 20 |  | yes | 125 | 1 | +1 Necromancer tree 3 (Skeleton Mastery) |  |
| 463 | 464 | Vodoun | 40 |  | yes | 125 | 1 | +2 Necromancer tree 3 (Skeleton Mastery) |  |
| 464 | 465 | Golemlord's | 60 |  | no | 125 | 1 | +3 Necromancer tree 3 (Skeleton Mastery) |  |
| 563 | 564 | Monk's | 36 |  | yes | 125 | 4 | +1 Paladin skills |  |
| 564 | 565 | Priest's | 90 |  | yes | 125 | 2 | +2 Paladin skills |  |
| 468 | 469 | Lion Branded | 20 |  | yes | 125 | 1 | +1 Paladin tree 1 (Sacrifice) |  |
| 469 | 470 | Hawk Branded | 40 |  | yes | 125 | 1 | +2 Paladin tree 1 (Sacrifice) |  |
| 470 | 471 | Rose Branded | 60 |  | no | 125 | 1 | +3 Paladin tree 1 (Sacrifice) |  |
| 471 | 472 | Captain's | 20 |  | yes | 125 | 1 | +1 Paladin tree 2 (Might) |  |
| 472 | 473 | Commander's | 40 |  | yes | 125 | 1 | +2 Paladin tree 2 (Might) |  |
| 473 | 474 | Marshal's | 60 |  | no | 125 | 1 | +3 Paladin tree 2 (Might) |  |
| 474 | 475 | Preserver's | 20 |  | yes | 125 | 1 | +1 Paladin tree 3 (Prayer) |  |
| 475 | 476 | Warder's | 40 |  | yes | 125 | 1 | +2 Paladin tree 3 (Prayer) |  |
| 476 | 477 | Guardian's | 60 |  | no | 125 | 1 | +3 Paladin tree 3 (Prayer) |  |
| 573 | 574 | Angel's | 36 |  | yes | 125 | 4 | +1 Sorceress skills |  |
| 574 | 575 | Arch-Angel's | 90 |  | yes | 125 | 2 | +2 Sorceress skills |  |
| 444 | 445 | Burning | 20 |  | yes | 125 | 1 | +1 Sorceress tree 1 (Fire Bolt) |  |
| 445 | 446 | Blazing | 40 |  | yes | 125 | 1 | +2 Sorceress tree 1 (Fire Bolt) |  |
| 446 | 447 | Volcanic | 60 |  | no | 125 | 1 | +3 Sorceress tree 1 (Fire Bolt) |  |
| 447 | 448 | Sparking | 20 |  | yes | 125 | 1 | +1 Sorceress tree 2 (Charged Bolt) |  |
| 448 | 449 | Charged | 40 |  | yes | 125 | 1 | +2 Sorceress tree 2 (Charged Bolt) |  |
| 449 | 450 | Powered | 60 |  | no | 125 | 1 | +3 Sorceress tree 2 (Charged Bolt) |  |
| 450 | 451 | Chilling | 20 |  | yes | 125 | 1 | +1 Sorceress tree 3 (Ice Bolt) |  |
| 451 | 452 | Freezing | 40 |  | yes | 125 | 1 | +2 Sorceress tree 3 (Ice Bolt) |  |
| 452 | 453 | Glacial | 60 |  | no | 125 | 1 | +3 Sorceress tree 3 (Ice Bolt) |  |
| 708 | 709 | Fiendish | 20 |  | yes | 125 | 1 | +1 Warlock Demon skills |  |
| 709 | 710 | Dreadful | 40 |  | yes | 125 | 1 | +2 Warlock Demon skills |  |
| 710 | 711 | Malevolent | 60 |  | no | 125 | 1 | +3 Warlock Demon skills |  |
| 705 | 706 | Sullied | 20 |  | yes | 125 | 1 | +1 Warlock Eldritch skills |  |
| 706 | 707 | TaintedAffix | 40 |  | yes | 125 | 1 | +2 Warlock Eldritch skills |  |
| 707 | 708 | Forbidden | 60 |  | no | 125 | 1 | +3 Warlock Eldritch skills |  |
| 702 | 703 | Chaotic | 20 |  | yes | 125 | 1 | +1 Warlock Fire skills |  |
| 703 | 704 | Erratic | 40 |  | yes | 125 | 1 | +2 Warlock Fire skills |  |
| 704 | 705 | Torrid | 60 |  | no | 125 | 1 | +3 Warlock Fire skills |  |
| 711 | 712 | Devil's | 36 |  | yes | 125 | 4 | +1 Warlock skills |  |
| 712 | 713 | Arch-Devil's | 90 |  | yes | 125 | 2 | +2 Warlock skills |  |

### Circlet suffixes (126)

| Spawner Id | Cube Id | Affix | Item level | Max level | Rare? | Group | Freq | Stats (mod max) | Vanilla range |
|---:|---:|---|---:|---:|:---:|---:|---:|---|---|
| 420 | 421 | of Charged Shield | 6 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Charged Bolt when struck |  |
| 433 | 434 | of Nova Shield | 18 |  | yes | 44 | 1 | 10% chance to cast lvl 3 Nova when struck |  |
| 421 | 422 | of Charged Shield | 16 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Charged Bolt when struck |  |
| 434 | 435 | of Nova Shield | 28 |  | yes | 44 | 1 | 12% chance to cast lvl 4 Nova when struck |  |
| 422 | 423 | of Charged Shield | 26 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Charged Bolt when struck |  |
| 435 | 436 | of Nova Shield | 38 |  | yes | 44 | 1 | 14% chance to cast lvl 5 Nova when struck |  |
| 427 | 428 | of Frost Shield | 12 |  | yes | 44 | 1 | 5% chance to cast lvl 3 Frost Nova when struck |  |
| 160 | 161 | of Thorns | 14 |  | yes | 6 | 4 | Attacker takes damage +3 | 1-3 |
| 161 | 162 | of Spikes | 21 |  | yes | 6 | 4 | Attacker takes damage +6 | 4-6 |
| 162 | 163 | of Razors | 34 |  | yes | 6 | 4 | Attacker takes damage +9 | 7-9 |
| 163 | 164 | of Swords | 47 |  | no | 6 | 4 | Attacker takes damage +20 | 10-20 |
| 586 | 587 | of Attraction | 60 |  | yes | 44 | 1 | Attract charges (scale with item level: up to lvl 2, 25 charges at ilvl 99) |  |
| 598 | 599 | of Bone Spirits | 72 |  | yes | 44 | 1 | Bone Spirit charges (scale with item level: up to lvl 1, 22 charges at ilvl 99) |  |
| 502 | 503 | of Charged Bolts | 14 |  | yes | 44 | 1 | Charged Bolt charges (scale with item level: up to lvl 6, 35 charges at ilvl 99) |  |
| 576 | 577 | of Confusion | 48 |  | yes | 44 | 1 | Confuse charges (scale with item level: up to lvl 3, 27 charges at ilvl 99) |  |
| 114 | 115 | of Health | 7 |  | yes | 1 | 4 | Damage reduced +1 |  |
| 115 | 116 | of Protection | 18 |  | yes | 1 | 4 | Damage reduced +2 |  |
| 119 | 120 | of Protection | 24 |  | yes | 1 | 4 | Damage reduced +2 |  |
| 116 | 117 | of Absorption | 26 |  | yes | 1 | 4 | Damage reduced +3 |  |
| 120 | 121 | of Absorption | 32 |  | yes | 1 | 4 | Damage reduced +3 |  |
| 117 | 118 | of Life | 35 |  | yes | 1 | 4 | Damage reduced +4 |  |
| 121 | 122 | of Life | 41 |  | yes | 1 | 4 | Damage reduced +7 | 4-7 |
| 118 | 119 | of Life Everlasting | 45 |  | no | 1 | 4 | Damage reduced +25 | 10-25 |
| 122 | 123 | of Anima | 51 |  | no | 1 | 4 | Damage reduced +15 | 8-15 |
| 239 | 240 | of Dexterity | 1 |  | yes | 17 | 4 | Dex +2 | 1-2 |
| 240 | 241 | of Skill | 11 |  | yes | 17 | 3 | Dex +5 | 3-5 |
| 241 | 242 | of Accuracy | 27 |  | yes | 17 | 3 | Dex +9 | 6-9 |
| 242 | 243 | of Precision | 43 |  | yes | 17 | 3 | Dex +15 | 10-15 |
| 243 | 244 | of Perfection | 59 |  | yes | 17 | 3 | Dex +20 | 16-20 |
| 244 | 245 | of Nirvana | 72 |  | no | 17 | 3 | Dex +30 | 21-30 |
| 558 | 559 | of Dim Vision | 24 |  | yes | 44 | 1 | Dim Vision charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 292 | 293 | of Energy | 1 |  | yes | 23 | 4 | Energy +3 | 1-3 |
| 739 | 740 | of Energy | 1 | 4 | yes | 23 | 4 | Energy +1 |  |
| 303 | 304 | of Energy | 4 |  | yes | 23 | 3 | Energy +3 | 1-3 |
| 293 | 294 | of the Mind | 7 |  | yes | 23 | 4 | Energy +6 | 4-6 |
| 304 | 305 | of the Mind | 10 |  | yes | 23 | 3 | Energy +6 | 4-6 |
| 294 | 295 | of Brilliance | 13 |  | yes | 23 | 3 | Energy +10 | 7-10 |
| 305 | 306 | of Brilliance | 16 |  | yes | 23 | 3 | Energy +10 | 7-10 |
| 295 | 296 | of Sorcery | 21 |  | yes | 23 | 3 | Energy +15 | 11-15 |
| 306 | 307 | of Sorcery | 26 |  | no | 23 | 3 | Energy +15 | 11-15 |
| 296 | 297 | of Wizardry | 31 |  | yes | 23 | 3 | Energy +20 | 16-20 |
| 297 | 298 | of Enlightenment | 41 |  | no | 23 | 3 | Energy +30 | 21-30 |
| 173 | 174 | of the Apprentice | 5 |  | yes | 9 | 6 | FCR % +10 |  |
| 174 | 175 | of the Magus | 29 |  | yes | 9 | 5 | FCR % +20 |  |
| 261 | 262 | of Balance | 5 |  | yes | 18 | 4 | FHR % +10 |  |
| 393 | 394 | of Pacing | 12 |  | yes | 35 | 3 | FRW % +10 |  |
| 394 | 395 | of Haste | 22 |  | yes | 35 | 4 | FRW % +20 |  |
| 395 | 396 | of Speed | 37 |  | yes | 35 | 4 | FRW % +30 |  |
| 500 | 501 | of Fire Bolts | 14 |  | yes | 44 | 1 | Fire Bolt charges (scale with item level: up to lvl 6, 35 charges at ilvl 99) |  |
| 512 | 513 | of Frost Novas | 24 |  | yes | 44 | 1 | Frost Nova charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 276 | 277 | of Greed | 1 |  | yes | 21 | 4 | Gold find % +40 | 25-40 |
| 277 | 278 | of Wealth | 17 |  | yes | 21 | 4 | Gold find % +80 | 41-80 |
| 181 | 182 | of Warmth | 10 |  | yes | 11 | 4 | Half freeze +1 |  |
| 606 | 607 | of Holy Bolts | 24 |  | yes | 44 | 1 | Holy Bolt charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 514 | 515 | of Ice Blasts | 24 |  | yes | 44 | 1 | Ice Blast charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 403 | 404 | of Ages | 50 |  | no | 39 | 1 | Indestructible + |  |
| 461 | 462 | of Inner Sight | 18 |  | yes | 44 | 1 | Inner Sight charges (scale with item level: up to lvl 6, 52 charges at ilvl 99) |  |
| 312 | 313 | of the Jackal | 1 |  | yes | 26 | 3 | Life +5 | 1-5 |
| 313 | 314 | of the Fox | 7 |  | yes | 26 | 3 | Life +10 | 6-10 |
| 326 | 327 | of the Jackal | 8 |  | yes | 26 | 3 | Life +5 | 1-5 |
| 314 | 315 | of the Wolf | 15 |  | yes | 26 | 3 | Life +20 | 11-20 |
| 327 | 328 | of the Fox | 17 |  | yes | 26 | 3 | Life +10 | 6-10 |
| 315 | 316 | of the Tiger | 20 |  | yes | 26 | 3 | Life +30 | 21-30 |
| 316 | 317 | of the Mammoth | 25 |  | yes | 26 | 3 | Life +40 | 31-40 |
| 317 | 318 | of the Colosuss | 30 |  | yes | 26 | 3 | Life +60 | 41-60 |
| 328 | 329 | of the Wolf | 34 |  | yes | 26 | 3 | Life +20 | 11-20 |
| 408 | 409 | of the Elephant | 37 |  | no | 41 | 2 | Life +0.5 per character level (+49 at level 99); Mana +0.25 per character level (+24 at level 99) |  |
| 318 | 319 | of the Squid | 40 |  | no | 26 | 3 | Life +80 | 61-80 |
| 319 | 320 | of the Whale | 50 |  | no | 26 | 3 | Life +100 | 81-100 |
| 329 | 330 | of the Tiger | 51 |  | yes | 26 | 3 | Life +30 | 21-30 |
| 330 | 331 | of the Mammoth | 68 |  | yes | 26 | 3 | Life +40 | 31-40 |
| 354 | 355 | of the Leech | 14 |  | yes | 27 | 4 | Life leech % +4 | 3-4 |
| 355 | 356 | of the Locust | 47 |  | yes | 27 | 4 | Life leech % +6 | 5-6 |
| 356 | 357 | of the Lamprey | 77 |  | yes | 27 | 4 | Life leech % +8 | 7-8 |
| 309 | 310 | of Light | 6 |  | yes | 25 | 1 | Light radius +1; Attack rating +15 |  |
| 310 | 311 | of Radiance | 15 |  | yes | 25 | 1 | Light radius +3; Attack rating +30 |  |
| 311 | 312 | of the Sun | 17 |  | yes | 25 | 1 | Light radius +5; AR % +5 |  |
| 285 | 286 | of Chance | 12 |  | yes | 22 | 4 | MF % +15 | 5-15 |
| 286 | 287 | of Fortune | 16 |  | yes | 22 | 4 | MF % +25 | 16-25 |
| 288 | 289 | of Luck | 26 |  | no | 22 | 4 | MF % +35 | 26-35 |
| 123 | 124 | of Warding | 7 |  | yes | 2 | 4 | Magic dmg reduced +1 |  |
| 124 | 125 | of the Sentinel | 18 |  | yes | 2 | 4 | Magic dmg reduced +2 |  |
| 127 | 128 | of the Sentinel | 24 |  | yes | 2 | 4 | Magic dmg reduced +2 |  |
| 125 | 126 | of Guarding | 26 |  | yes | 2 | 4 | Magic dmg reduced +3 |  |
| 128 | 129 | of Guarding | 32 |  | yes | 2 | 4 | Magic dmg reduced +3 |  |
| 129 | 130 | of Negation | 41 |  | no | 2 | 4 | Magic dmg reduced +6 | 4-6 |
| 126 | 127 | of Negation | 42 |  | no | 2 | 4 | Magic dmg reduced +6 | 4-6 |
| 407 | 408 | of Memory | 20 |  | no | 41 | 1 | Mana +0.75 per character level (+74 at level 99) |  |
| 361 | 362 | of the Bat | 15 |  | yes | 28 | 4 | Mana leech % +4 | 3-4 |
| 362 | 363 | of the Wraith | 58 |  | yes | 28 | 4 | Mana leech % +6 | 5-6 |
| 363 | 364 | of the Vampire | 78 |  | yes | 28 | 4 | Mana leech % +8 | 7-8 |
| 204 | 205 | of Craftsmanship | 1 | 7 | yes | 14 | 4 | Max damage +2 | 1-2 |
| 205 | 206 | of Craftsmanship | 8 | 14 | yes | 14 | 4 | Max damage +3 | 2-3 |
| 206 | 207 | of Craftsmanship | 15 |  | yes | 14 | 4 | Max damage +5 | 4-5 |
| 207 | 208 | of Quality | 23 | 29 | yes | 14 | 4 | Max damage +7 | 6-7 |
| 208 | 209 | of Quality | 30 |  | yes | 14 | 4 | Max damage +8 | 7-8 |
| 209 | 210 | of Maiming | 37 | 44 | no | 14 | 4 | Max damage +10 | 9-10 |
| 210 | 211 | of Maiming | 45 |  | no | 14 | 4 | Max damage +12 | 11-12 |
| 227 | 228 | of Worth | 15 |  | yes | 15 | 4 | Min damage +3 | 2-3 |
| 228 | 229 | of Measure | 37 |  | yes | 15 | 4 | Min damage +5 | 4-5 |
| 229 | 230 | of Excellence | 59 |  | yes | 15 | 4 | Min damage +9 | 6-9 |
| 230 | 231 | of Performance | 81 |  | no | 15 | 4 | Min damage +13 | 10-13 |
| 562 | 563 | of Poison Dagger | 24 |  | yes | 44 | 1 | Poison Dagger charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 233 | 234 | of Blight | 5 |  | yes | 16 | 5 | Poison damage +24 |  |
| 234 | 235 | of Venom | 15 |  | yes | 16 | 4 | Poison damage +54 |  |
| 235 | 236 | of Pestilence | 25 |  | yes | 16 | 3 | Poison damage +103 |  |
| 367 | 368 | of Remedy | 7 |  | yes | 29 | 3 | Poison length reduced % +25 |  |
| 366 | 367 | of Amelioration | 18 |  | yes | 29 | 3 | Poison length reduced % +50 |  |
| 365 | 366 | of Defiance | 25 |  | yes | 29 | 2 | Poison length reduced % +75 |  |
| 401 | 402 | of Self-Repair | 3 |  | yes | 37 | 3 | Repair 1 durability every N s + |  |
| 402 | 403 | of Fast Repair | 20 |  | yes | 37 | 2 | Repair 1 durability every N s + |  |
| 738 | 739 | of Regeneration | 1 | 9 | yes | 19 | 3 | Replenish life +2 |  |
| 268 | 269 | of Regeneration | 10 |  | yes | 19 | 4 | Replenish life +5 | 3-5 |
| 271 | 272 | of Regrowth | 17 |  | yes | 19 | 4 | Replenish life +10 | 6-10 |
| 273 | 274 | of Revivification | 38 |  | no | 19 | 4 | Replenish life +15 | 11-15 |
| 780 | 781 | of Lethargy | 24 |  | yes | 44 | 1 | Sigil Lethargy charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 371 | 372 | of Strength | 1 |  | yes | 31 | 4 | Str +2 | 1-2 |
| 372 | 373 | of Might | 10 |  | yes | 31 | 3 | Str +5 | 3-5 |
| 373 | 374 | of the Ox | 26 |  | yes | 31 | 3 | Str +9 | 6-9 |
| 374 | 375 | of the Giant | 42 |  | yes | 31 | 3 | Str +15 | 10-15 |
| 375 | 376 | of the Titan | 58 |  | yes | 31 | 3 | Str +20 | 16-20 |
| 376 | 377 | of Atlus | 71 |  | yes | 31 | 3 | Str +30 | 21-30 |
| 510 | 511 | of Telekinesis | 24 |  | yes | 44 | 1 | Telekinesis charges (scale with item level: up to lvl 5, 32 charges at ilvl 99) |  |
| 532 | 533 | of Teleportation | 48 |  | yes | 44 | 1 | Teleport charges (scale with item level: up to lvl 3, 27 charges at ilvl 99) |  |
| 656 | 657 | of Tornado | 60 |  | yes | 44 | 1 | Tornado charges (scale with item level: up to lvl 2, 25 charges at ilvl 99) |  |
| 652 | 653 | of Twister | 48 |  | yes | 44 | 1 | Twister charges (scale with item level: up to lvl 3, 27 charges at ilvl 99) |  |
