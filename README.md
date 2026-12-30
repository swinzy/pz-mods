# pz-mods

The home page of swinzy's Project Zomboid mods: https://swinzy.github.io/pz-mods/

It is a building that only goes down. Each floor holds one kind of mod, in English, Simplified Chinese and Ukrainian.

## Changing the page
All texts and mods are in `build.py`. It needs only Python 3:

```bash
python3 build.py
```

It writes the three pages into `docs/`, which GitHub Pages serves. Commit `build.py` and `docs/` together.

To add a mod, put its logo into `docs/logos/` as `<id>.png` (128x128 for pixel art, it is enlarged without blurring) and add an
entry to a floor in `FLOORS`.

## Licence
MIT, except for the mods' logos: see [LICENSE](LICENSE) and [LICENSE-ARTWORK.md](LICENSE-ARTWORK.md).

## Credits
The lettering is [Overpass](https://github.com/RedHatOfficial/Overpass) by The Overpass Project Authors, under the
[SIL Open Font License 1.1](docs/fonts/OFL.txt). Thank you!

Not affiliated with The Indie Stone, the makers of Project Zomboid.
