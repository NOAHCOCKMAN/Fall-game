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

## Cocoa Slide

`cocoa-slide/index.html` is a separate game: a ride down a glowing hot chocolate slide through a snowy candy village at night, seen from the rider's seat (heart pajamas, fuzzy slippers and a mug of cocoa). Touch the screen and slide left or right to steer.

**World 1, Cocoa Village, has 15 levels.** Grab treats (stars, gingerbread men, presents, candy canes) to earn 1, 2 or 3 stars. Each level shows its three targets before it starts. Levels 1-5 need 1 star to unlock the next level, 6-10 need 2 stars, and 11-15 need 3 stars. World 2 opens once every level has 3 stars. Later levels are faster (12 up to about 22) and speed up toward the end of each ride. Treats get scattered side to side and up against the walls, lanes switch and split, and from level 3 grumpy snow blocks knock 3 treats out of your mug if you hit them. Each level hides one golden star worth 3. Star targets are set from the best score a perfect run could get, so every level can be beaten. Each level's layout is fixed so it can be learned. Progress saves automatically in the browser and, when played through the claude.ai link while signed in, also to the player's own private record in their account; the two copies are merged on load, keeping the best stars for each level. A pause button (top left, or P / Esc) freezes the ride and offers Resume, Restart level and Levels; the game also pauses itself if you switch away. The level map has a Reset progress button (with a confirm step) to start over.

Each ride ends by flying off the slide into a hot cocoa lake; a wave of chocolate covers the screen and the results card shows your stars with Retry, Next and Levels buttons. Santa's sleigh flies overhead during each ride, and Jingle Bells, We Wish You a Merry Christmas and Deck the Halls play, all synthesized in the browser. Open the file in a browser (it loads three.js from a CDN).

**World 2, Frostbound,** is open to everyone. It is a bright, icy Christmas wonderland and a launch-and-upgrade game: pull back a Christmas slingshot (drag down and let go), steer down a frozen track, hold Boost, grab presents (small 10, medium 25, large 50, golden 100), jump ramps and dodge ice blocks. Presents and a distance bonus buy upgrades in six categories of 10 levels each (Slingshot Power, Vehicle Frame, Wheels, Boost, Suspension, and Present Multiplier, which multiplies each run's presents from ×1.2 up to ×3); each changes the physics or earnings and the look. Between runs the upgrades sit side by side along the bottom of the screen. The car grows from a bare wooden frame through six stages into a Christmas Tree Car. The track runs 3,600 m through five regions (Frosty Foothills, Crystal Forest, Glacier Peaks, North Pole Pass, Santa's Village), each behind a snowy pass and with a one-time bonus, and reaching the finish plays a completion sequence with fireworks and stats. All tuning lives in `W2CFG`; a built-in pacing check (`cocoaDebug.w2Pace()`) plays the world with a simple policy, which finishes in about 17-18 launches and 31-34 minutes; every upgrade starts cheap, so several can be bought after each early run. World 2 progress is saved separately from World 1, in the browser and in the account record.

**World map.** The worlds are miniature planets floating in space, each built from its own world's scenery (World 1: cocoa lakes, brown snowy mountains, pine forests, cabins, candy canes, marshmallow friends and the glowing slide; World 2: frozen lakes, icy peaks, crystals, frozen waterfalls, giant Christmas trees and the ice track, with its own snowfall), with glowing atmospheres and soft shadows. "Worlds" on the level map, in the garage and in the pause menu pulls the camera up out of the world and into space; swipe, drag, use the arrows or the mouse wheel to move between planets, and PLAY WORLD dives back down through the atmosphere into that world. Each world keeps its own progress, and the game starts in the world played last.

**World 2 has a second map, Santa's Sleigh Ride,** picked with the tabs in the garage. It is just for fun and is not needed to open World 3. It plays like Frostbound but at sunset on its own course, with its own presents and upgrades (Reindeer Team, Sleigh Body, Runners, Magic Dust, Springs, Present Sack). The vehicle grows from a little sled pulled by one reindeer into Santa's sleigh: more reindeer join with every two Reindeer Team levels, Rudolph with his glowing nose leads once Magic Dust reaches level 5, and at the top stage Santa rides with a sack of presents. Its progress saves on the device and in the player's account like the main map.

**World 3, Santa's Workshop,** opens once World 2 is finished. It is a hop-across-the-lanes game in crimson, warm wood and gold. Tap to hop forward; swipe left, right or down (or use the arrow keys) to hop sideways or back. Ride the toy conveyor belts (they carry you sideways, so hop off before you reach the machines), cross elf cart aisles, toy-train tracks (a red light flashes before the train comes) and gaps you ride across on sleds to reach Santa's door. It has 12 levels that get longer and busier, 3 hearts per try, and three stars per level: reach the door, ring all 3 golden bells, and don't get bumped. Finishing a level opens the next. Stars save on the device and in the player's account like the other worlds.

**World 4, Candy Cane Dash,** opens once World 3's main levels are finished. It is one long 3-lane run through a bright candy-coloured Christmas town, like World 2's single course: swipe left or right to change lanes, swipe up (or tap) to jump over striped barriers, swipe down to slide under hanging signs, and go around present piles and toy trains (later on, some trains roll toward you). The 3 km course has five sections (Candy Cane Lane, Gumdrop Gardens, Gingerbread Square, Toy Train Junction, North Pole Plaza) that get faster and busier; each one you reach becomes a checkpoint you can start from. Reaching the North Pole completes World 4. Coins (plus jetpacks and coin magnets found along the way) buy extra hearts, longer jetpacks and stronger magnets. Extras just for fun: Endless Dash (an endless run that keeps speeding up, best distance saved) and a hunt for 15 golden bells hidden along the course. A search over every way of running checked that each section can be run from its checkpoint without a crash while grabbing all its bells. In the basic look it is Snow Town Dash, with a kid in a winter coat running to the Town Plaza.

**Christmas or Basic look.** The "Christmas look" button (on the world map and the World 1 and World 3 level screens) switches every world to a basic, non-Christmas version and back: everyday songs (Twinkle Twinkle, Ode to Joy, Mary Had a Little Lamb) instead of carols, no Santa's sleigh, no candy-cane decorations, tree lights or ornaments, a factory worker instead of an elf, and non-Christmas names (Winter Wonderland, Toy Factory, Snow Town Dash). The choice is saved on the device.

Each world shows a short How to Play card the first time you enter it; the ? next to a world's description on the world map shows it again.

In the World 2 garage and on the results screen, drag the scene to spin the camera around the car and tilt it; pinch or scroll to zoom.
