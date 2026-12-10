# SpotWise

A terminal app for finding places to go in Abuja.

SpotWise is my first project on my journey into AI Engineering. It starts as a simple Python app, and I'll keep upgrading it as I learn more advanced concepts.

## What it does

SpotWise has 50 spots across Abuja, grouped into 5 categories (activities, cafes, libraries, restaurants and sports) and 10 areas around Wuse and Riverplate.

From the main menu you can:

1. View all places
2. Search for a place by name
3. Browse by category
4. Explore by area
5. Search by keyword (matches name, category, area and description)

## Run it

You need [uv](https://docs.astral.sh/uv/) installed. It sets up the right Python version for you.

```bash
git clone https://github.com/YusufsDesigns/SpotWise.git
cd SpotWise
uv run spot-wise
```

## Project structure

```
src/spot_wise/
├── main.py          # the app: menus, search and filtering
└── data/
    └── spots.json   # the places: name, category, zone, location, description
```

## Progress log

I'm building SpotWise bit by bit as I learn. Each version adds something new.

| Version | What changed | What I learned |
|---------|--------------|----------------|
| v0.1 | First release: terminal menu, search, browse by category and area | Python basics, loading JSON, list comprehensions, functions |

## Roadmap

- [ ] Add more spots and more areas of Abuja
- [ ] Save favourite places
- [ ] Turn it into a web app
- [ ] AI-powered recommendations: describe what you're in the mood for and get suggestions

## Credits

Spot data put together by [@mokehindezhjorn](https://x.com/mokehindezhjorn).
