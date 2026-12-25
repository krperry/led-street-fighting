# Research

LED Street Fighting is a new design. This says what was read about the
handhelds that inspired it, and what is different on purpose.

## The history

Read on 25 December 2026. Much about these old handhelds is told only by
collectors, so take it with care.

- Tiger Electronics made a Double Dragon handheld in 1988. It had an LCD, and
  not LEDs. The [video that the plan for this game
  names](https://www.youtube.com/watch?v=brWRLPrq8-Q) could not be watched for
  this page. Only its title was read, which says the same.
- No handheld of this kind with LEDs from the 1970s or 1980s was found. That
  does not mean there was none.

Nothing of that game was used: no characters, places, moves, music or story.

## How others made fighting games accessible

Read on 25 December 2026:

- [TheGamer on the sound options of Street Fighter
  6](https://www.thegamer.com/street-fighter-6-audio-accessibility-options/),
  by Sean Murray, 2022
- [AFB AccessWorld on Mortal Kombat, part
  1](https://afb.org/aw/fall2025/mortal-kombat-accessibility-1), by Dmitriy
  Lazarev, 2025
- [Inverse on Mortal Kombat
  1](https://www.inverse.com/gaming/mortal-kombat-1-accessibility), by Grant
  Stoner
- [DareFightingICE, a fighting game with a sound design for blind
  players](https://arxiv.org/abs/2203.01556), 2022
- [PunchPulse, boxing in virtual reality for blind
  players](https://arxiv.org/abs/2508.02610), 2025
- [Boxing in virtual reality with blind players, CHI
  2025](https://techandpeople.github.io/downloads/2025_chi_vrboxing.pdf), by
  Furtado and others
- [My Zelda Cane, on what blind players need in an action
  game](https://arxiv.org/abs/2301.08031), CHI 2023, by Gonçalves and others
- [Cyght, a fighting game played by
  sound](https://magesinstitute.itch.io/cyght)

What they say, and what this game does with it:

| What was found | What LED Street Fighting does |
|---|---|
| Street Fighter 6 beeps to tell how far the opponent is. | Each challenger has a buzz of its own, faster as they get nearer. |
| Street Fighter 6 can tell whether a landed attack was low, middle or high. | The buzz bends up or down to tell where they are. |
| Clear left and right, and a sound of its own for every move, let blind players follow Mortal Kombat long before it had any accessibility options. | Every windup, tag, block and miss has its own sound. Challengers are heard from their own side. |
| Mortal Kombat 1 has a cue for the exact place where something can be used. | One bell after the buzz: your pulse reaches. Two bells: your tag does. |
| The blind competitor Carlos Vasquez describes a sound that approaches and goes away as the fight does. | Everything in sight sounds more often as it gets closer: challengers, tokens and the exit. |
| Players learned by letting a training dummy repeat one attack until they had it. | Practice repeats one windup, and says how early or late your guard was. |
| DareFightingICE has a heartbeat for low health and an alert for the border. | A heartbeat tells low charge, and a thud the edge. |
| In DareFightingICE, loud special moves could cover everything else. | Each kind of sound has one channel, and everything else is quiet while a windup sounds. |
| PunchPulse warns before a punch lands, makes other sounds softer, and took out the crowd because it hid the cues. | The rising sound lasts exactly as long as the windup, and ends at the tag. There is no crowd. |
| PunchPulse found directions like those of a clock hard to follow at speed. | No directions are spoken during play. |
| In the study at CHI 2025, players could not tell whether they had hit or defended. | Six different sounds: tag, block and miss, for each side. |
| Players there asked for fewer and clearer sounds, and for directions that are exaggerated. | Sounds take turns and never start together. Left and right use the full width of the speakers. |
| My Zelda Cane reports that too many sounds at once overwhelm, that bumps need a sound, and that long lists of sounds are hard to remember. | Every obstacle has its own bump, and a quiet one warns you before it. Learn the sounds, a quiz and practice teach a few sounds at a time. |

DareFightingICE was tested with sighted people who could not see the screen,
and not with blind players. PunchPulse worked with 6 blind or low-vision
people. So these are good hints, and not proof. This game has not been tested
by blind players yet either.

## Different on purpose

- A walk for tokens and an exit, where tagging is only one of the ways to
  score
- Floors that are new in every game, and can always be walked
- Fences, blockers and slow squares that can all be heard
- Challengers who lose sparks and go home
- The colours, shapes, layout and every sound

## Where this differs from the plan for the game

- The windups of the plan, 0.25 and 0.45 seconds, are used as a base. On every
  level they are stretched for everyone, so that there is time to react to a
  sound.
- There is no facing. A tag goes to the nearest challenger. A facing would
  have to be kept in mind by players who cannot see it.
- Fences fill a whole column, so nobody has to search for a gap against the
  clock.
- There are never more than two challengers.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, manual, picture or sound of an old handheld was copied or run for
this game.
