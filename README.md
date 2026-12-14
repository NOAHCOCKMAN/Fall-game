# Fall Apartment

A first-person, fully interactive 3D recreation of my apartment, built from a walkthrough video. Walk around, use almost everything, and redecorate it however you want. Layouts save in your browser so you can switch between decorations.

**Play:** open `index.html` in a browser (it loads three.js from a CDN, so it needs an internet connection). It also works on GitHub Pages.

## What's in it

- **Real floor plan:** the 785 sq ft 1 bed / 1 bath plan. Bedroom (13'5" x 11'1") and recessed balcony along the north side, living room (11'8" x 16') with French doors and a ceiling fan, a short hall, a bathroom with double vanity and corner glass shower, a walk-in closet behind it, an L-shaped kitchen with island, range wall, microwave and French-door fridge, and the washer/dryer and mechanical closets by the entry. Furniture and decor come from the walkthrough video, and finishes come from the listing photos.
- **Live a day:** five needs (hunger, energy, hygiene, bladder, fun) drain over time and show up as effects when low (slower walking and a dark vignette when exhausted, warnings when hungry or desperate for the bathroom). One real second is one game minute, and the sun rises and sets over the fall trees. Sleep to skip to morning or take a nap.
- **Things to do:** every door, cabinet, drawer and curtain opens. Brew espresso and drink it, cook on the burners, bake cookies, boil tea, heat leftovers, wash dishes, run the dishwasher, do a full laundry cycle, iron, brush your teeth, use the toilet, shower (the mirror fogs up), watch TV from the couch, play records, flip switches and the breaker, and more. A to-do list tracks 31 of these.
- **Things in your hand:** pick up mugs, plates and pizza. They show in your hand, and eating or drinking plays an animation.
- **Your phone (Tab):** order pizza, Thai, burgers or burritos (the doorbell rings and it is left outside the front door), play music, control lights and the lock, read texts.
- **Random events:** packages get delivered and friends text you.
- **Phone friendly:** on-screen joystick, drag to look, and touch buttons.

## Controls

| Key | Action |
| --- | --- |
| WASD / arrows | walk (Shift to run) |
| Mouse | look (click to lock; or click-and-drag) |
| E / click | use the thing you're aiming at |
| G | pick up · Q drop · F eat or drink what you hold |
| Tab | phone · T to-do list · L room lights · M mute · Esc menu |

## Development

Source lives in `src/` (`01_util.js` textures and synthesized audio, `02_catalog.js` furniture and decor, `03_apartment.js` the building, built-ins and outdoors, `04_main.js` engine, UI and saving, `template.html` the page shell). Run `python3 build.py` to bundle everything into `index.html`.

## Lumber Man (bonus game)

`churchkids/games/lumberman/index.html` is a separate pixel-art chopping game: tap the left or right side to chop, dodge the branches and beat the timer. It is one self-contained file with no downloads. To use your own pictures, put them in `churchkids/games/lumberman/` and type their file names into the `ART` list at the top of the file.

## Church Kids website (draft)

`churchkids/index.html` is a draft home page for churchkids.org. Numbered green boxes mark spots for pictures still to come. Its Games section opens Lumber Man in a window on the page.
