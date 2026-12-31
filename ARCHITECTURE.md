# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job | Knows about |
|---|---|---|
| `engine.py` | equal steps of time, and the list of events | nothing else |
| `game.py` | rules, times, chances | `engine.py` |
| `waves.py` | tools for making sounds | nothing else |
| `sounds.py` | this game's sounds | `waves.py` |
| `panel.py` | lights, digits, menus and captions | nothing else |
| `picture.py` | this game's field | `game.py`, `panel.py` |
| `gamemenu.py` | the main menu: games and options by type | nothing else |
| `shell.py` | menus, speech, settings, sound channels, main loop | `sounds.py`, `panel.py` |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |
| `main.py` | this game's keys, words, menus and use of sounds | all of them |

`engine.py`, `waves.py`, `panel.py` and `shell.py` are the same, apart from
small fixes, in LED Basketball, LED Sub Chase, LED Tank Battle, LED Bowling,
LED Auto Race, LED Golf, LED Word Arcade, LED Codebreaker, LED Gravity, LED
Space Defense, LED Ski Slalom, LED Soccer and LED Hockey, and in the fighting
games LED Boxing, LED Karate, LED Fencing, LED Wrestling and LED Street
Fighting. Each game has its own copy, so each stands alone.

## The game's state

    ready -> set -> live -> sector done -> ready ...
              ^       |
              |       v
              +---- show (a try is lost) ... over

## Floors

`build()` makes a floor from a `Sector` and dice. It throws away every floor
where a token, the middle or the exit cannot be reached, or where all tokens
are in the same half. `ways_from()` counts steps to every square. It is used
for that check, for the nearest token, and for the challengers' way to you. A
test builds 60 floors of every sector.

Each sector has dice of its own, made from the seed and its number. So both
players of a game for two get the same floors, whatever they do.

## What is in sight

`camera` is the first of the 12 columns that can be seen. `visible()` is asked
by the picture, the sounds and the question keys alike. A test puts a token
and a challenger just outside and checks that no sound and no words give them
away. `way_on()` tells which way to walk when nothing is in sight. The picture
shows it as an arrow.

## One step of time

The order settles anything that happens at once:

1. You walk. That may take a token or end the sector.
2. Fences move on, and perhaps somebody arrives.
3. Challengers decide.
4. Phases and energy move on for everyone.
5. Every strike is settled against the guards of this step. All of them are
   found first, and only then counted. So you and a challenger can tag each
   other in the same step.
6. The clock.

## Challengers

They use only the same calls as a player, and only what can be seen. One reads
your windup only after its reaction time. `breather` keeps two of them from
winding up at the same time or right after each other, so there is never a
moment with two deadlines.

At most two challengers are about, for every player. The plan for the game
allows three or four if they can be told apart by ear. Two have clearly
different sounds, and more would have to share the time between them, so each
would be heard too seldom.

## Who may sound

`listen_around()` gives out turns: the nearest challenger, the other one, then
the token or the exit. Each has its own waiting time, which gets shorter as it
comes closer, and nothing starts within a fifth of a second after the last
one. A windup stops the others and keeps them quiet.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game. A test plays one game at several frame rates and compares them.

The main loop uses `time.perf_counter`, runs several hundred times a second,
and never catches up by more than a tenth of a second. The picture is drawn at
most 60 times a second, and only when something has changed.

## Events

The rules add to `events` when something happens. `main.py` reads them after
each step. Events make sounds and words, and never change the rules. A test
plays the same game with sounds on, in mono and off, and checks that nothing
differs.

## Sound

Each kind of sound has its own channel. A new sound takes the place of the old
one in its channel, and nothing is ever queued, so no sound comes late. The
mixer's buffer is 256 samples, about 6 thousandths of a second. The delay of a
real sound card has not been measured.

`play(..., side=)` places a sound. In stereo that is a place between the ears.
In mono, `with_ticks()` adds ticks that can be counted.

If the sound device does not open, the game says so, goes on in silence and
offers to try again.

## Speech

`make_speaker()` is LED Football's, using accessible_output2. `announce()`
waits until a result's sounds are over. Questions are answered at once, and
`duck` makes the game softer while they are.

## Stopping

Losing the window, Escape and F1 open the game menu. No time passes there, and
held keys are let go. Going on counts in for just over a second.

## Settings and high scores

`PAGES` lists the menu pages and `OPTIONS` lists every choice with its values
and default. Settings and high scores are two JSON files. They are written to
a new file which then replaces the old one. Values that make no sense are
ignored when they are read.

## The picture and the help page

The picture is made of lights, seven-segment digits and simple shapes. Each
kind of thing has its own shape as well as its own colour. `assets/help.html`
is made from README.md and ACCESSIBILITY.md by `make_help.py`.
