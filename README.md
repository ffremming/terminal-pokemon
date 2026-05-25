# Terminal Pokémon

Et tekstbasert Pokémon-inspirert spill som kjøres i terminalen. Skrevet i Python.

![Skjermbilde](screenshot.png)

## Om prosjektet

Dette er et hobbyprosjekt jeg skrev i 1. klasse på informatikk ved Universitetet i Oslo. Det var en av mine første erfaringer med å bygge et større objektorientert program fra bunnen av — målet var å lage en åpen "verden" du kan utforske i terminalen, med tilfeldige Pokémon-møter inspirert av de originale Game Boy-spillene.

## Hva den gjør

- Genererer en 100×100 prosedyregenerert verden med gress, steiner, hus og pokeballer
- Spilleren utforsker verden, plukker opp gjenstander og kan gå inn i hus
- Tilfeldige Pokémon-møter i høyt gress med ASCII-art kampskjerm
- 151 unike Pokémon (Gen 1) lastet fra `pokemon.txt`
- Kommandoer: `h`/`v`/`o`/`n` for retning, `b` for bag

## Kjøring

```bash
pip install colorama consoledraw
python rutenett.py
```

## Stack

Python 3, `colorama` (farger i terminal), `consoledraw` (lerret-rendering).
