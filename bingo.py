import click
import typing
import random
import jinja2
import json
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Song:
    title: str
    artist: str
    album: str
    year: int
    ratio: float


@dataclass(frozen=True)
class BingoCard:
    rows: tuple[tuple[Song, ...], ...]

    @classmethod
    def generate(cls, songs: typing.List[Song]) -> 'BingoCard':
        card = set()
        while len(card) < 25:
            song = random.choices(songs, weights=[s.ratio for s in songs], k=1)[0]
            card.add(song)
        songs_list = list(card)
        rows = tuple(tuple(songs_list[i*5:(i+1)*5]) for i in range(5))
        return cls(rows=rows)


class SongFile(click.File):
    def convert(self, value, param, ctx):
        file = super().convert(value, param, ctx)
        try:
            songs_data = json.load(file)
            return [Song(**song) for song in songs_data]
        except json.JSONDecodeError as e:
            raise click.BadParameter(f"Invalid JSON: {e}")



@click.command()
@click.argument('template', type=click.File('r'))
@click.argument('songs', type=SongFile('r'))
@click.option('--count', type=int, default=4, help='Number of bingo cards to generate.')
def bingo(template, songs, count):
    seen = set()
    cards = []
    while len(cards) < count:
        card = BingoCard.generate(songs)
        if card not in seen:
            seen.add(card)
            cards.append(card)
    template_content = template.read()
    print(jinja2.Template(template_content).render(cards=cards))

if __name__ == "__main__":
    bingo()
