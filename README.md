# IW2 Bot Warfare

Xbox 360 port of [IW2 Bot Warfare](https://github.com/ineedbots/iw2_bot_warfare) for Call of Duty 2 multiplayer. Requires TU3 and [CoD Xe](https://github.com/michaeloliverx/codxe).

## Contents
- [Features](#features)
- [Installation](#installation)
- [Documentation](#documentation)
- [Building a release](#building-a-release)
- [Changelog](#changelog)
- [Credits](#credits)

## Features
- A Waypoint Editor for creating and modifying bot's waypoints of traversing the map. Have a look at [Using the Waypoint Editor](#waypoint-editor).

- A clean and nice menu, you can edit every bot CVAR within in-game.

- Adjust bot counts, teams and difficulty in the menu or through the [CVARs](#cvars).

- Adds AI clients to multiplayer games to simulate playing real players. (essentially Combat Training for CoD2)
	- Bots move around the maps with native engine input. (all normal maps)
		- Can load MeatBot waypoints as well.
	- Bots press all the buttons with native engine input. (ads, jump, etc)
	- Bots play all gamemodes/objectives, they capture flags, plant, defuse bombs, etc. (all normal modes)
	- Bots can camp randomly.
	- Bots can follow others on own will.
	- Bots have smooth and realistic aim.
	- Bots respond smartly to their surroundings, they will go to you if you shoot, compass, etc.
	- Bots use all weapons.
	- Bots difficulty level can be customized and are accurate. (hard is hard, easy is easy, etc.)
	- Bots each all have different classes, traits, and difficulty and remember it all.
	- Bots switch from between primaries and secondaries.
	- Bots can throw grenades, they even use grenades in preset map locations.
	- Bots can melee people.
	- Bots can run!
	- Bots can climb ladders!
	- Bots jump shot and drop shot.
	- Bots detect smoke grenades, and grenade slows.
	- Bots will remember their class, skill and traits, even on multiround based gametypes.
	- ... And pretty much everything you expect a Combat Training bot to have

## Installation

1. Get the Xenon ZIP from [Releases](../../releases) or [build it locally](#building-a-release).
2. Extract it into the CoD Xe data directory for your platform so the mod lands in `mods/mp_bots/`.
   - **Xbox 360** Use `games/iw2/` beside the installed `codxe.xex`, for example `Hdd1:\_codxe\games\iw2\`.
   - **Xenia Canary** Use `plugins/415607D1/_codxe/` inside Canary's storage directory.
3. Set `"active_mod": "mp_bots"` in `codxe.json` beside `mods/`. For a new file, use `{"active_mod": "mp_bots"}`.

If you already use `mods/bots/`, carry over any custom files from its `scriptdata/` into `mods/mp_bots/scriptdata/`.

## Documentation

### Menu Usage

- Host a multiplayer match. With the default layout, hold **X** and click the **right stick** to open the menu.
- Use **LT / RT** to navigate, **A** to select and **right stick click** to go back or close.
- Open **Manage bots** to add bots. Edit `mods/mp_bots/scriptdata/botnames.txt` for custom names, one per line.

### Waypoint Editor

Set `bots_main_debug` to `1` before loading a map. Use **LB** to add, **right stick click** to link, **RB** to delete, **LT** for alternate actions and **X + RT** to save. The editor saves to `mods/mp_bots/scriptdata/waypoints/<map>_wp.csv`.

### CVARs
| Cvar                             | Description                                                                                 | Default Value |
|----------------------------------|---------------------------------------------------------------------------------------------|--------------:|
| bots_main                        | Enable this mod.                                                                            | 1             |
| bots_main_waitForHostTime        | How many seconds to wait for the host player to connect before adding bots to the match.    | 10            |
| bots_main_menu                   | Enable the in-game menu for hosts.                                                          | 1             |
| bots_main_debug                  | `0` disables the editor, `1` enables it, and `2` also prints bot events. | 0 |
| bots_main_kickBotsAtEnd          | Kick the bots at the end of a match.                                                        | 0             |
| bots_main_awareness_quality      | Enemy scan interval. `0` = 50 ms, `1` = 100 ms, `2` = 200 ms, `3` = 400 ms, `4` = 800 ms. | 2 |
| bots_manage_add                  | Amount of bots to add to the game, once bots are added, resets back to `0`.                 | 0             |
| bots_manage_fill                 | Amount of players/bots (look at `bots_manage_fill_mode`) to maintain in the match.          | 0             |
| bots_manage_fill_mode            | `bots_manage_fill` players/bots counting method.<ul><li>`0` - counts both players and bots.</li><li>`1` - only counts bots.</li><li>`2` - exactly `0` but auto adjusts `bots_manage_fill` to map.</li><li>`3` - exactly `1` but auto adjusts `bots_manage_fill` to map.</li><li>`4` - bots are used for balancing teams.</li><li>`5` - exactly `4` but auto adjusts `bots_manage_fill` to map.</li></ul> | 0 |
| bots_manage_fill_watchplayers    | Bots will not be added until one player is in the game                                      | 0             |
| bots_manage_fill_kick            | If the amount of players/bots in the match exceeds `bots_manage_fill`, kick bots until no longer exceeds. | 0 |
| bots_manage_fill_spec            | If when counting players for `bots_manage_fill` should include spectators.                  | 1             |
| bots_team                        | One of `autoassign`, `allies`, `axis`, `spectator`, or `custom`. What team the bots should be on. | autoassign |
| bots_team_amount                 | When `bots_team` is set to `custom`. The amount of bots to be placed on the axis team. The remainder will be placed on the allies team. | 0 |
| bots_team_force                  | If the server should force bots' teams according to the `bots_team` value. When `bots_team` is `autoassign`, unbalanced teams will be balanced. This cvar is ignored when `bots_team` is `custom`. | 0 |
| bots_team_mode                   | When `bots_team_force` is `1` and `bots_team` is `autoassign`, players/bots counting method. <ul><li>`0` - counts both players and bots.</li><li>`1` - only counts bots</li></ul> | 0 |
| bots_skill                       | Bots' difficulty.<ul><li>`0` - Random difficulty for each bot.</li><li>`1` - Easiest difficulty for all bots.</li><li>`2` to `6` - Between easy and hard difficulty for all bots.</li><li>`7` - The hardest difficulty for all bots.</li><li>`8` - custom (look at the `bots_skill_<team>_<difficulty>` cvars)</li><li>`9` - Every difficulty parameter is randomized</li></ul> | 0 |
| bots_skill_axis_hard             | When `bots_skill` is set to `8`, the amount of hard difficulty bots to set on the axis team. | 0            |
| bots_skill_axis_med              | When `bots_skill` is set to `8`, the amount of medium difficulty bots to set on the axis team. The remaining bots on the team will be set to easy difficulty. | 0 |
| bots_skill_allies_hard           | When `bots_skill` is set to `8`, the amount of hard difficulty bots to set on the allies team. | 0          |
| bots_skill_allies_med            | When `bots_skill` is set to `8`, the amount of medium difficulty bots to set on the allies team. The remaining bots on the team will be set to easy difficulty. | 0 |
| bots_skill_min                   | The minimum difficulty level for the bots.                                                     | 1          |
| bots_skill_max                   | The maximum difficulty level for the bots.                                                     | 7          |
| bots_play_move                   | If the bots can move.                                                                          | 1          |
| bots_play_knife                  | If the bots can knife.                                                                         | 1          |
| bots_play_fire                   | If the bots can fire.                                                                          | 1          |
| bots_play_nade                   | If the bots can grenade.                                                                       | 1          |
| bots_play_obj                    | If the bots can play the objective.                                                            | 1          |
| bots_play_camp                   | If the bots can camp.                                                                          | 1          |
| bots_play_jumpdrop               | If the bots can jump/drop shot.                                                                | 1          |
| bots_play_ads                    | If the bots can aim down sights.                                                               | 1          |
| bots_play_aim                    | If the bots can aim.                                                                           | 1          |


## Building a release

Run `python build_release.py` from the repository root to create `iw2bw-<version>.zip`.

## Changelog
- v2.3.0-xenon
	- Added Xbox 360 support through CoD Xe.
- v2.3.0
	- Initial release

## Credits
- voron00 - https://github.com/voron00/CoD2rev_Server
- INeedGames - http://www.moddb.com/mods/bot-warfare
- PeZBot team - http://www.moddb.com/mods/pezbot
- MeatBot team - https://www.moddb.com/mods/meatbot-v092
- Ability
- Salvation

Feel free to use code, host on other sites, host on servers, mod it and merge mods with it, just give credit where credit is due!
	-INeedGames/INeedBot(s) @ ineedbots@outlook.com
