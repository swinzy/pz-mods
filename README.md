# pz-mods

The home page of the TeamBanana mods for Project Zomboid, by Stephen W Zhang: https://swinzy.github.io/pz-mods/

It is a building that only goes down. Each floor holds one kind of mod, and the lowest one the tools for servers and modding, in English, Simplified Chinese and Ukrainian.

## Changing the page
All texts and mods are in `build.py`. It needs only Python 3:

```bash
python3 build.py
```

It writes the three pages into `docs/`, which GitHub Pages serves. Commit `build.py` and `docs/` together.

To add a mod or a tool, put its logo into `docs/logos/` as `<id>.png` (128x128 for pixel art, it is enlarged without blurring), its small icon into
`docs/logos/small/` (32x32), and add an entry to a floor in `FLOORS`.

Social media show `docs/covers/<language>.png` for a link to the page. `cover.py` makes these pictures from the same texts; it needs
Playwright. Run it again after adding a mod.

## Licence
MIT, except for the logos of the mods and tools: see [LICENSE](LICENSE) and [LICENSE-ARTWORK.md](LICENSE-ARTWORK.md).

## Credits
The lettering is [Overpass](https://github.com/RedHatOfficial/Overpass) by The Overpass Project Authors, under the
[SIL Open Font License 1.1](docs/fonts/OFL.txt). The icons in
`icons/` are from [Bootstrap Icons](https://icons.getbootstrap.com/)
by The Bootstrap Authors, under the [MIT licence](icons/LICENSE.txt). Thank you!

Not affiliated with The Indie Stone, the makers of Project Zomboid.
