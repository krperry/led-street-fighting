"""Keys, sounds and words, and a player who only listens."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for
from test_game import names                                    # noqa: F401

import main
from game import (GUARD, LEVELS, LIVE, OVER, PULSE, READY, SET_TIME, SHOW,
                  STYLES, TAG, WINDUP, Actor, Rules)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start(Rules(), seed=1)
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def go(app, *rivals, **rules):
    """An empty floor, with these challengers, who do nothing."""
    app.start(Rules(**rules), seed=1)
    g = app.game
    g.floor.blocks.clear()
    g.floor.slow.clear()
    g.waiting = []
    press(app, pygame.K_SPACE)
    run_for(app, SET_TIME + 0.02)
    assert g.state == LIVE
    g.decide = lambda rival: None
    g.you.place = 8, 2
    for slot, place in enumerate(rivals):
        g.rivals.append(Actor(place, slot, STYLES[slot], 2))
    app.played.clear()
    return g


# ---- keys ----------------------------------------------------------------
def test_a_walk_by_keyboard(app):
    assert app.spoken[-1] == (
        "Sector 1 of 5: Neon Plaza. Open floor, with few blockers. Collect "
        "3 tokens, then go to the exit on the right. Press Space to start.")
    press(app, pygame.K_RIGHT)
    assert app.game.state == READY and heard(app, "not_now")
    g = go(app, (9, 2))
    press(app, pygame.K_SPACE)
    assert g.you.phase == WINDUP
    run_for(app, 1)
    assert heard(app, "tagged") == [("result", "tagged", 1)]
    press(app, pygame.K_z)
    assert g.you.action == PULSE
    g = go(app, (9, 2))
    app.key(pygame.K_x)
    assert g.you.phase == GUARD
    app.key_up(pygame.K_x)
    assert g.you.phase != GUARD
    press(app, pygame.K_c)
    assert g.you.place != (8, 2) and heard(app, "my_dash")


def test_stopping_lets_go_of_everything(app):
    g = go(app)
    app.key(pygame.K_RIGHT)
    app.key(pygame.K_x)
    app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
    before = g.you.place, g.clock
    run_for(app, 3)
    assert app.page == "Game menu" and (g.you.place, g.clock) == before
    assert g.held is None and not g.guarding


def test_asking_never_changes_the_walk(app):
    g = go(app, (10, 3), (4, 2))
    g.floor.tokens = {(11, 2), (8, 4), (20, 0)}
    g.floor.blocks = {(9, 2)}
    g.floor.slow = {(8, 3)}
    g.rivals[1].phase, g.rivals[1].left = GUARD, 0.5
    words = {
        pygame.K_g: "0 of 3 tokens. In sight: 2 rows up; 3 columns right. "
                    "The exit is closed.",
        pygame.K_d: "Challenger 1, Blinker: 2 columns right and 1 row up, 2 "
                    "sparks. Challenger 2, Echo: 4 columns left, 2 sparks, "
                    "on guard.",
        pygame.K_b: "Right: a blocker. Left: free. Up: a slow square. Down: "
                    "free.",
        pygame.K_l: "Column 9 of 24, row 3 of 5.",
        pygame.K_s: "Score 0. Sector 1 of 5, Neon Plaza.",
        pygame.K_e: "Charge 100 of 100. Energy 100. 3 tries left.",
        pygame.K_t: "100 seconds left.",
        pygame.K_k: "0 tokens. 0 of 0 tags scored."}
    for key, start in words.items():
        before = app.board_view(), g.ticks
        press(app, key)
        assert app.spoken[-1].startswith(start), app.spoken[-1]
        assert (app.board_view(), g.ticks) == before
    g.rivals = [Actor((20, 2), 0, STYLES[0], 2)]
    press(app, pygame.K_d)
    assert app.spoken[-1] == "No challenger in sight."


def test_nothing_out_of_sight_is_told(app):
    """The scans and the sounds know only what the picture shows."""
    g = go(app, (20, 2))
    g.floor.tokens = {(20, 1)}
    run_for(app, 3)
    assert not heard(app, "rival_here") and not heard(app, "token_here")
    assert {sound[2] for sound in heard(app, "way_on")} == {1}
    press(app, pygame.K_g)
    assert "No token in sight." in app.spoken[-1]
    assert app.spoken[-1].endswith("Walk right.")


# ---- sounds --------------------------------------------------------------
def test_a_windup_sound_ends_at_the_moment_of_the_tag(app):
    for level in LEVELS:
        for action in (TAG, PULSE):
            g = go(app, (9, 2), level=level)
            g.act(g.rivals[0], action)
            app.show_events()
            _, _, slot, name, seconds = heard(app, "windup")[0]
            length = app.sound("windup", slot, name, seconds).get_length()
            assert length == pytest.approx(g.rivals[0].left, abs=0.03)
            app.played.clear()
            run_for(app, g.rivals[0].left - 0.02)
            assert not app.played            # and nothing hides it


def test_challengers_and_tokens_take_turns(app):
    g = go(app, (9, 2), (7, 2))
    g.floor.tokens = {(10, 2)}
    times, count = [], 0
    for tick in range(600):
        app.update(0.01)
        new = [p for p in app.played[count:] if p[1] in
               ("rival_here", "token_here")]
        count = len(app.played)
        times += [(tick, p) for p in new]
    assert all(b[0] - a[0] >= 19 for a, b in zip(times, times[1:]))
    assert len({p[2] for _, p in times if p[1] == "rival_here"}) == 2
    slots = [p[2] for _, p in times if p[1] == "rival_here"]
    assert 0.6 < slots.count(0) / slots.count(1) < 1.7
    assert sum(p[1] == "token_here" for _, p in times) >= 4


def test_everything_is_different_in_mono(app):
    app.chosen["Speakers"] = "mono"

    def wave(name, *details, side=0):
        return pygame.sndarray.array(app.sound(
            name, *details, side=side, reach=main.SIDE)).tobytes()
    rivals = {wave("rival_here", slot, above, reach, side=side)
              for slot in (0, 1) for above in (-2, 0, 2)
              for reach in (0, 1, 2) for side in (-5, 0, 5)}
    assert len(rivals) == 2 * 3 * 3 * 3
    assert len({wave("windup", slot, name, 0.4) for slot in (0, 1)
                for name in ("tag", "pulse")}) == 4
    assert len({wave("bump", why) for why in
                ("edge", "blocker", "fence", "exit", "rival")}) == 5
    assert len({wave("token_here", above, side=side) for above in (-1, 0, 1)
                for side in (-5, 0, 5)}) == 9


def test_what_stops_you_and_low_charge_can_be_heard(app):
    g = go(app)
    g.floor.blocks = {(9, 2)}
    press(app, pygame.K_RIGHT)
    assert heard(app, "bump") == [("floor", "bump", "blocker")]
    g.charge = 10
    run_for(app, 1)
    assert heard(app, "heart")


# ---- a player who only listens -------------------------------------------
class Listener:
    """Walks by ear alone. It needs a third of a second to react."""

    def __init__(self, app, guards=True):
        self.app, self.guards = app, guards
        self.queue, self.now, self.wait, self.ready = [], 0.0, 0.0, 0.0
        self.goal, self.near, self.near_at = (0, 0), None, -9.0
        self.guard_at = self.guard_until = self.detour = None
        self.last = None
        self.dice = random.Random(3)
        really = app.play

        def listen(group, name, *details, side=0, reach=3, **how):
            self.queue.append((self.now + 0.3, name, details, side))
            really(group, name, *details, side=side, reach=reach, **how)
        app.play = listen

    def notice(self, name, details, side):
        if name in ("token_here", "exit_here"):
            self.goal = side, details[0]
        elif name == "way_on":
            self.goal = side, 0
        elif name == "rival_here" and details[2]:
            self.near, self.near_at = details[2], self.now
        elif name == "windup" and self.guards:
            left = details[2] - 0.3
            self.guard_at = self.now + max(0.0, left - 0.15)
            self.guard_until = self.now + left + 0.2
        elif name == "bump" and details[0] != "fence":
            ways = ((pygame.K_UP, pygame.K_DOWN) if self.last in
                    (pygame.K_LEFT, pygame.K_RIGHT) else
                    (pygame.K_LEFT, pygame.K_RIGHT))
            self.detour = [self.dice.choice(ways), self.last]

    def walk(self):
        x, y = self.goal
        if self.detour:
            key = self.detour.pop(0)
        elif abs(x) > abs(y) or (x and self.dice.random() < 0.3):
            key = pygame.K_RIGHT if x > 0 else pygame.K_LEFT
        elif y:
            key = pygame.K_UP if y > 0 else pygame.K_DOWN
        else:
            return
        self.last = key
        press(self.app, key)
        if key in (pygame.K_LEFT, pygame.K_RIGHT) and x:
            self.goal = x - (1 if x > 0 else -1), y
        elif y:
            self.goal = x, y - (1 if y > 0 else -1)

    def update(self):
        app = self.app
        app.update(0.01)
        self.now += 0.01
        while self.queue and self.queue[0][0] <= self.now:
            self.notice(*self.queue.pop(0)[1:])
        self.ready = self.ready + 0.01 if app.game.state == READY else 0.0
        if self.ready > 1:
            press(app, pygame.K_SPACE)
            self.goal, self.detour = (0, 0), None
        if self.guard_at and self.now >= self.guard_at:
            self.guard_at = None
            app.key(pygame.K_x)
        if self.guard_until and self.now >= self.guard_until:
            app.key_up(pygame.K_x)
            self.guard_until = None
        self.wait -= 0.01
        if self.wait > 0 or self.guard_until:
            return
        self.wait = 0.4
        if self.now - self.near_at < 0.8:
            press(app, pygame.K_SPACE if self.near == 2 else pygame.K_z)
        else:
            self.walk()


def by_ear(tmp_path, level, seed, guards=True, **rules):
    app = make_app(tmp_path)
    app.welcoming = False
    app.draw = lambda: pytest.fail("no looking")
    app.start(Rules(level, **rules), seed=seed)
    player = Listener(app, guards)
    while app.game.state != OVER:
        player.update()
    return app.game


@pytest.mark.parametrize("level, least", [("easy", 5), ("standard", 4)])
def test_all_five_sectors_can_be_walked_by_ear_alone(tmp_path, level,
                                                     least):
    games = [by_ear(tmp_path, level, seed) for seed in range(6)]
    assert sum(game.won for game in games) >= least


def test_guarding_by_ear_helps(tmp_path):
    taken = [sum(by_ear(tmp_path, "standard", seed, guards, sectors=3)
                 .tally.taken for seed in range(6))
             for guards in (True, False)]
    assert taken[0] < taken[1]


def test_sounds_and_speech_never_change_the_walk(tmp_path):
    logs = []
    for choices in ({}, {"Speakers": "mono", "Sparkle of tokens": "off"},
                    {"Sounds for blind players": "off"}):
        app = make_app(tmp_path)
        app.chosen.update(choices)
        app.welcoming, log, dice = False, [], random.Random(5)
        app.start(Rules(), seed=9)
        for _ in range(1200):
            key = dice.choice((pygame.K_RIGHT, pygame.K_RIGHT, pygame.K_UP,
                               pygame.K_DOWN, pygame.K_SPACE, pygame.K_z,
                               pygame.K_x, pygame.K_c, pygame.K_g))
            app.key(key)
            run_for(app, 0.05)
            app.key_up(key)
            if app.game.state == OVER:
                break
            log.append(app.board_view())
        logs.append(log)
    assert logs[0] == logs[1] == logs[2] and len(logs[0]) > 100


# ---- speech --------------------------------------------------------------
def test_nothing_is_said_during_a_sector(app):
    press(app, pygame.K_SPACE)
    run_for(app, 0.1)
    count = len(app.spoken)
    player = Listener(app)
    while app.game.state not in (READY, SHOW, OVER):
        player.update()
        assert len(app.spoken) == count


def test_a_lost_try_and_the_end_are_told(app):
    g = go(app, (9, 2))
    g.charge = 1
    g.act(g.rivals[0], TAG)
    run_for(app, 1.6)
    assert app.spoken[-1] == "Out of charge. 2 tries left. Back to the start."
    g = go(app)
    g.tries, g.clock, g.score = 2, 0.0, 12
    run_for(app, 1)
    assert app.spoken[-1] == "Time is up. 1 try left. Back to the start."
    app.record = "standard"
    g.state, g.clock = LIVE, 0.0
    run_for(app, 2)
    assert app.spoken[-1] == ("No tries left, after 0 sectors. Your score is "
                              "12. A new high score! Press Enter for the "
                              "menu.")
    app.draw()


def through(app):
    """To the end of this sector."""
    g = app.game
    if g.state == READY:
        press(app, pygame.K_SPACE)
        run_for(app, SET_TIME + 0.02)
    g.floor.blocks.clear()
    g.floor.fences.clear()
    g.rivals, g.waiting, g.found = [], [], 9
    g.you.place = g.floor.columns - 2, g.floor.exit[1]
    g.you.step_wait = 0
    press(app, pygame.K_RIGHT)


def test_sectors_and_the_winner(app):
    through(app)
    run_for(app, 1.2)
    assert app.spoken[-1].startswith(
        "Sector done, 14 points more. Score 14. Sector 2 of 5: Lantern "
        "Market.")
    for _ in range(4):
        through(app)
    run_for(app, 2)
    assert app.game.won
    assert app.spoken[-1].startswith("You walked through all sectors!")


def test_two_players_walk_the_same_sectors(app):
    app.chosen["Sectors"] = "1"
    app.actions()[main.TWO]()
    seed, floor = app.game.seed, vars(app.game.floor).copy()
    blocks = set(floor["blocks"])
    through(app)
    run_for(app, 2)
    assert "Player 2, press Enter" in app.spoken[-1]
    press(app, pygame.K_RETURN)
    assert app.game.seed == seed and app.game.floor.blocks == blocks
    app.game.score = 5
    through(app)
    run_for(app, 2)
    assert "Player 2 wins, 19 to 14." in app.spoken[-1]
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_the_custom_walk(app):
    app.chosen.update({
        "Difficulty": "challenging", "Sectors": "3", "Moves": "advanced",
        "Challengers at once": "1", "Time limit": "off"})
    assert app.custom_rules() == Rules("challenging", 3, True, False, 1)
    app.chosen["Challengers at once"] = "none"
    app.start(app.custom_rules(), seed=1)
    assert app.game.most == 0


def test_every_kind_of_walk_starts_and_draws(app):
    for page in ("Main menu", "Custom walk", "Practice"):
        for line in main.App.PAGES[page]:
            if line in app.actions():
                app.leave_game()
                app.page, app.choice = page, main.App.PAGES[page].index(line)
                app.key(pygame.K_RETURN)
                assert app.page == "game", line
                press(app, pygame.K_SPACE)
                for _ in range(8):
                    run_for(app, 0.5)
                    app.draw()


def test_both_challengers_can_be_seen(app):
    for display in ("off", "on"):
        app.chosen["High contrast"] = display
        g = go(app, (9, 3), (11, 1))
        app.draw()
        page = pygame.Surface((1200, 900))
        app.panel.draw(page, g)
        colors = [page.get_at((x + 12, y + 14))[:3] for x, y in
                  (app.panel.spot(g, r.place) for r in g.rivals)]
        assert all(sum(color) > 200 for color in colors)
