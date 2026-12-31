# LED Street Fighting

A walk through a made-up arcade district of lights, in the style of old LED
handhelds. Collect tokens, wait for fences of light, tag the digital
challengers who come to you, and find the exit of each of the five sectors.
You can play it entirely by ear. Sighted players get a scrolling street made
of lights. Both play the same game by the same rules. It is an abstract arcade
game: a tag takes a spark, and a challenger without sparks simply goes home.
Nobody gets hurt.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-street-fighting/releases/latest) and
run it. You do not need Python or an administrator password. The installer is
not signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

1. Press the Space bar to start a sector. You begin at the left end.
2. Walk with the arrow keys toward the sparkle. It is the nearest token. If it
   bends up, go up, and if it bends down, go down.
3. If you hear three soft notes instead, nothing is in sight. Rising means
   walk right, falling means walk left.
4. When a buzz has two bells after it, a challenger is next to you: press the
   Space bar to tag. With one bell, press Z.
5. When you hear a rising sound, a challenger is about to tag you. Hold X just
   before it ends.
6. With enough tokens, the exit opens. Walk right until you hear it hum, and
   go in.

## Keys

| Key | What it does |
|---|---|
| Arrows | Walk. Hold one to keep going. |
| Space bar | Start a sector. A tag: reaches 1 square, 1 point. |
| Z | A pulse: reaches 2 squares, 2 points, but slower and more tiring |
| X | Guard, as long as you hold it, up to 0.75 seconds |
| C | A quick step: where the arrow you hold points, or away from the nearest challenger |
| G | Tokens and exits in sight, and how many tokens you still need |
| D | Challengers in sight |
| B | What is up, down, left and right of you, and fences in sight |
| W | Where you are |
| S | Score and sector |
| E | Charge, energy and tries |
| T | Time left |
| K | Numbers of this walk |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game, and tell only what is in sight.

## Rules

### Sectors

Each sector is a floor with 5 rows and 24 to 34 columns. You see and hear 12
columns at a time. They move along with you.

| Sector | Columns | Tokens you need | Tokens in all | What is there | Seconds |
|---|---|---|---|---|---|
| Neon Plaza | 24 | 3 | 4 | Open floor, few blockers | 100 |
| Lantern Market | 28 | 4 | 5 | Many blockers | 120 |
| Rain Arcade | 28 | 4 | 5 | Slow squares | 120 |
| Gate Walk | 30 | 4 | 5 | Three fences | 130 |
| Grand Floor | 34 | 5 | 6 | Everything | 150 |

- The floors are new in every game. All tokens and the exit can always be
  reached.
- **Blockers** stand on single squares. No column has more than two, so there
  is always a way around.
- **Slow squares** take 0.45 seconds to leave, instead of 0.2.
- **Fences** fill a whole column. They are open for 2.4 seconds and closed for
  1.6. They never close on anyone.
- **The exit** is at the right end. It opens when you have enough tokens.

### Points

| What | Points |
|---|---|
| A token | 1 |
| A tag | 1 |
| A pulse | 2 |
| The end of a sector | 5, and 1 for every 10 seconds left |
| A second tag within 5 seconds, with the advanced moves, if nobody tags you in between | 1 more |

### Tags

| | Reach | Windup | It can score for | Recovery | Energy | Charge it takes from you |
|---|---|---|---|---|---|---|
| Tag | 1 square | 0.25 seconds | 0.10 seconds | 0.30 seconds | 6 | 18 |
| Pulse | 2 squares | 0.45 seconds | 0.15 seconds | 0.55 seconds | 16 | 28 |

- Squares are counted diagonally too. You always tag the nearest challenger,
  and never need to turn around.
- Windups last longer on every level, for everyone: 2.4 times as long on easy,
  1.9 times on standard and 1.6 times on challenging.
- A tag stops a windup.
- A guard stops tags from all sides. After it, you need 0.3 seconds before the
  next one. A quick step can be used every 0.45 seconds.
- Energy comes back while you walk or stand.

### Charge and tries

- You start with a charge of 100. Every tag from a challenger takes some of
  it. A token gives 4 back.
- After a tag, nobody can tag you for 1.2 seconds.
- Without charge, or when the time is up, you lose one of three tries. Then
  you go on from the start of the sector, or from the middle if you had come
  that far. You keep your points and tokens, and your charge is full again.

### Challengers

- On easy, one comes at a time, and on the other levels two. They arrive one
  after the other as you walk on.
- They always arrive in sight, at least 5 squares away, and wait a moment.
- Only one of them winds up at a time, and there is a pause of at least 0.6
  seconds between two windups.
- They have 2 sparks, or 3 on challenging. A tag takes one, and a pulse two.

There are four kinds:

- **Blinker** comes straight to you.
- **Echo** guards well.
- **Zigzag** wanders about.
- **Static** likes the long pulse.

They pay for everything as you do, and react only to what can be seen and
heard.

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game** chooses which one that is.
3. **Options** has the choices of the custom walk and the practice.
4. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## Kinds of walks

- **Walk the five sectors:** standard level.
- **Easy walk:** one challenger at a time, fewer of them, and slower windups.
- **Challenging walk:** quicker challengers, with the advanced moves.
- **Endless walk:** sector after sector, until all tries are gone. It starts
  easy and gets harder.
- **Two players, one after the other:** both walk through the same sectors.
  The higher score wins.
- **Custom walk:** difficulty, number of sectors, moves, challengers at once
  or none, and the time limit.
- **Practice**, in Options: walking, finding tokens, reading windups, one
  challenger, and two challengers. There is no clock, and no try can be lost.

## Options

The Custom walk and the walk for two players use these. Practice uses the
Difficulty. The other walks have settings of their own.

- **Difficulty:** easy; standard; challenging. At first easy.
- **Sectors:** 1, 3 or 5. At first 5.
- **Moves:** simple; advanced. At first simple.
- **Challengers at once:** none; 1; 2. At first 2.
- **Time limit:** on at first
- **Practice:** Walking; Finding tokens; Reading windups; One challenger; Two
  challengers; Practice guide.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### In the game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Walk. Hold one to keep going. |
| A | Start a sector. A tag: reaches 1 square, 1 point. |
| B | Guard, as long as you hold it, up to 0.75 seconds. |
| X | A pulse: reaches 2 squares, 2 points, but slower and more tiring. |
| Y | A quick step: where the arrow you hold points, or away from the nearest challenger. |
| Left bumper | Tokens and exits in sight, and how many tokens you still need. |
| Right bumper | Challengers in sight. |
| Left trigger | Where you are. |
| Right trigger | Score and sector. |
| Right stick, up and down | Choose one of these, and press the stick to do it: What is up, down, left and right of you, and fences in sight; Charge, energy and tries; Time left; Numbers of this walk. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in
`%APPDATA%\LED Street Fighting`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono replaces left and right with ticks that you
  can count.
- Sparkle of tokens: on or off. When off, use G to find tokens.
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDStreetFightingSetup-<version>.exe` with Inno Setup 6. The
installer needs no administrator password, and players do not need Python. If
Inno Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `game.py`: the rules, with no sound, picture or keys

- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Street Fighting is open source under the [MIT License](LICENSE). It is by
Ken Perry and builds on [LED
Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a new game in the style of old LED handhelds. It is not connected with
Mattel or any other maker, and contains no part of their programs, manuals or
artwork.
