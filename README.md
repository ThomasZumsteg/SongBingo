# Bingo card generator

Generate html bingo cards from a template and a list of songs. Included tempate makes 4 cards on an 8.5x11 sheet in landscape mode.

## Usege

```bash
python bingo.py template.jinja songs.json --count 20 > output.html
```

## songs.json format

`ratio` from 0.0 to 1.0 how likely that entry is to be selected. Everthing else is about the song.

```json
[
    {
      "title": "Yellow Submarine",
      "artist": "Beatles",
      "album": "Revolver",
      "year": 1966,
      "ratio": 1.0
    },
    ...
]
```
