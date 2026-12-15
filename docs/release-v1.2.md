## Crusader of Centy Recomp 1.2

Three new versions, and fixes from your reports.

### New: Soleil, the European versions
Thanks to CroCop86, the game now builds from **Soleil (Germany)**, **Soleil (France)** and **Soleil (Europe)**, the uncensored British translation, next to the USA, Japanese and Korean versions:
- the journal, animals and places use the cartridge's own text, and the menus follow its language (German, French or English)
- **Settings > General > PAL at 60 Hz** runs the 50 Hz cartridges at the USA speed
- Setup and the builder also take the ROM inside a .zip, .7z or .rar

### Fixed
- **Achievements and stats no longer count enemies you never beat** (#2). When you left an area, every enemy still in it was counted as defeated, so "Giant Slayer" and "Bane of Giants" could unlock on the way out of Soleil, and the overworld map showed damage numbers. Leaving an area now counts nothing. Achievements and stats already earned this way stay as they are.
- **Widescreen: the player and objects near the sides are drawn** (#3). Some of the game's drawing code still stopped at the original screen width, so things near either edge vanished, the player too in rooms that don't scroll. All of it now covers the whole 16:9 or 16:10 view, in every version.
- **Widescreen: the overworld map stays 4:3** (#3). The map is too small for a wider view, so its far side showed through wrapped around.

With widescreen off, the game still runs exactly like the original.

Updating keeps your settings, saves and save states.
