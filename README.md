# Scrapland Mods

This repository is a just my playground where I learn how to mod Scrapland and
try to make something useful and/or fun. Don't take this repository too serous.
It is no near good example on modding Scrapland. I am just playing around here 😅.

**Warning**: everything in here is **in development**! \
Anything, at any time can stop work properly, crash your game, set your pc on
fire, start cancer or kill your dog. Use it on your own.

## Mod layout

Each mod has its own directory. The builder looks for either or both of these
entries in it.

| Source          | Output            | Installed to                      |
| ------          | ------            | ------------                      |
| `Name/packed/`  | `out/Name.packed` | `Mods/Name.packed`                |
| `Name/init.lua` | `out/Name.lua`    | Appended to the game's `init.lua` |

Optional `Name/lang/English.txt`, `Name/lang/Russian.txt` and other supported
translations work with either layout. Keep only the new lines in each file.

## Build and install

Copy `config.example.h` to `config.h` and set your paths. Packed mods use
ScrapPackedExplorer and Python scripts in them use Python 1.5.2. Lua-only
builds run neither tool. Install [SML](https://github.com/ReScrap/SML) first
for Lua mods. Keep its original `init.lua` in the game root.

```powershell
cc build.c -o build.exe
.\build.exe                # Build all mods without changing the game
.\build.exe -i             # Build and install all mods
.\build.exe PackedMods -i  # Install or update just the Python loader
.\build.exe Logger -i      # Install one packed mod
.\build.exe Logger -u      # Uninstall one mod
.\build.exe -u             # Uninstall all managed mods
.\build.exe --clean        # Remove build outputs
```

The installer keeps the original Lua file contents and appends the installed
scripts in a stable order (Logger first if present, then by directory name).
Each script gets a `do ... end` block for its locals. Avoid top-level
`return` since all scripts run in the same chunk. Put manual changes above
the managed scripts. If the installed suffix changes, the builder stops
instead of overwriting it. Keep the game's `.scrapmods` directory for updates
and uninstalls. Uninstall Lua mods before replacing SML's `init.lua`.

## PackedMods

This Lua mod requires SML with `loaded_packed()`. Install it once to start
Python mods automatically in the game's archive order. Installing a single
packed mod leaves your choice of Lua mods alone.

When upgrading, move the old `Mods/Loader.packed` and any previous loader
plugins outside the game. Remove the old `Loader/` source directory and
any manually pasted copy of the same loader before installing PackedMods.

For `Hello.packed`, create `Hello/packed/scripts/mods/hello/init.py`.

```python
import Scrap
Scrap.Print("[Hello] Loaded\n")
```

Use letters, digits and underscores for archive names. The entry point path
uses the lowercase archive stem. Asset-only archives need no initializer.

## Existing mods

 - PackedMods: Loads Python entry points from mounted mod archives.
 - Logger: Contains... logger. How surprising.
 - Police2Gear: Replaces default money-bagging police action to transforming to armed police
 - ScorerPlayground: Just playground for working with `SScorer` where I try to make custom menus

Check out `ModName/README.md` for more info.

## Useful links

 - [Python 1.5.2](https://www.python.org/download/releases/1.5/)
 - [ScrapPackedExplorer](https://github.com/romibi/Scrap-Packed-Explorer) (@romibi)
 - [ScrapHacks](https://github.com/ReScrap/ScrapHacks) - tools and documenation for reverse-engeenering Scrapland (@earthnuker)
 - [Notes about how game engine works](https://github.com/ReScrap/Notes) (@earthnuker)
 - [Scraplan Mod Loader](https://github.com/ReScrap/SML) (@earthnuker)
 - [Scrapland Discord server](https://discord.gg/eBw2Pzpu4w)
