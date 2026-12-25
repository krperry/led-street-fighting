# Testing

## Automatic tests

    uv run pytest

- `tests/test_game.py`: the rules, with no clock or device
- `tests/test_app.py`: this game's keys, sounds and words, and a player who
  uses only the sounds
- `tests/test_shell.py`: menus, settings, speech, stopping, high scores and
  missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- That every floor can be walked, for 60 seeds of every sector, with enough
  time
- The window that follows you, and that nothing out of sight is ever told
- Walking, blockers, slow squares, the edge, and fences that never close on
  anyone
- Tokens, the exit, the points at the end of a sector, and combos
- The reach and the times of tags, guards that are in time and too early, and
  two tags in the same step
- Charge, tries, the middle of a sector, and the clock
- Challengers: where they arrive, that only one winds up at a time, their
  pauses, and their reaction time
- That the same presses and the same seed give the same walk at different
  frame rates
- That the sound of a windup ends at the moment of the tag, and that nothing
  covers it
- That challengers and tokens take turns, and both challengers are heard
  equally often
- That all directions, both challengers and all obstacles differ in mono
- That sounds and speech never change a walk
- A scripted player who hears only the sounds and reacts after 0.3 seconds. It
  walks through all five sectors on easy and standard. If it does not guard,
  it is tagged more often.

That scripted player knows the sounds perfectly. It shows that the information
is there, and not that a person finds it easy.

## Tests that need a person

None of these had been done when version 1.0.0 was released.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md, never having played
- [ ] A whole game in stereo with headphones
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns or comparing scores
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Wireless headphones
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured. The mixer's buffer
  is about 6 thousandths of a second, and the sound card adds more.
- The installer is not signed.
- Linux and macOS have not been tried.
