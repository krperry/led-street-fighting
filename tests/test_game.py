"""The rules, with no window, sound or real clock."""
import random

import pytest
from helpers import ROOT                                       # noqa: F401

from engine import TICK
from game import (ARRIVE, BREATHER, CLEAR, CLOSED, COMBO_TIME, DASH_WAIT,
                  DOWN, FULL, GUARD, GUARD_REST, GUARD_TIME, IDLE, LEFT,
                  LEVELS, LIVE, LOW, OPEN, OVER, PULSE, READY, RIGHT, ROWS,
                  SAFE, SECTORS, SET_TIME, SHOW, SHOW_TIME, SLOW_STEP, STEP,
                  STRIKE, STYLES, TAG, TRIES, UP, WAYS, WINDOW, WINDUP,
                  Actor, Game, Rules, build)


def walk(clear=True, seed=1, **rules):
    """A walk that is on. Clear: an empty floor, and nobody comes."""
    game = Game(Rules(**rules), seed)
    if clear:
        game.floor.blocks.clear()
        game.floor.slow.clear()
        game.floor.fences.clear()
        game.waiting = []
    game.begin()
    game.update(SET_TIME)
    assert game.state == LIVE
    game.take_events()
    return game


def meet(gap=1, two=None, sparks=3, **rules):
    """Challengers who do nothing by themselves."""
    game = walk(**rules)
    game.decide = lambda rival: None
    game.you.place = 8, 2
    for slot, far in enumerate((gap, two)):
        if far:
            game.rivals.append(Actor((8 + far, 2), slot, STYLES[slot],
                                     sparks))
    return game


def names(game):
    return [event[0] for event in game.events]


# ---- floors --------------------------------------------------------------
@pytest.mark.parametrize("sector", SECTORS, ids=lambda s: s.title)
def test_every_floor_can_be_walked(sector):
    for seed in range(60):
        floor = build(sector, random.Random(seed))
        steps = floor.ways_from(floor.entry)
        assert floor.exit in steps and floor.middle in steps
        assert all(token in steps for token in floor.tokens)
        assert len(floor.tokens) == sector.need + sector.extra
        assert len(floor.blocks) == sector.blocks
        assert len(floor.slow) == sector.slow
        assert len(floor.fences) == sector.fences
        assert not floor.tokens & floor.blocks
        assert floor.entry not in floor.blocks
        for column in range(sector.columns):
            assert sum(b[0] == column for b in floor.blocks) <= 2
        # enough time to walk there and back, more than twice
        assert max(steps.values()) * STEP * 4 < sector.seconds


def test_the_same_seed_builds_the_same_floors():
    a, b, c = (Game(Rules(), seed) for seed in (5, 5, 6))
    assert vars(a.floor) == vars(b.floor) and a.waiting == b.waiting
    assert vars(a.floor) != vars(c.floor)


def test_the_window_follows_you():
    game = walk()
    seen = []
    for column in range(game.floor.columns):
        game.you.place = column, 2
        seen.append(game.camera)
        assert game.visible(game.you.place)
    assert seen[0] == 0 and seen[-1] == game.floor.columns - WINDOW
    assert all(b - a in (0, 1) for a, b in zip(seen, seen[1:]))
    game.you.place = 0, 2
    assert game.visible((WINDOW - 1, 0)) and not game.visible((WINDOW, 0))


# ---- walking -------------------------------------------------------------
def test_walking_and_what_stops_you():
    game = walk()
    game.hold(RIGHT)
    game.update(STEP + TICK)
    assert game.you.place == (2, 2)
    game.hold(None)
    game.update(1)
    game.floor.blocks.add((3, 2))
    game.floor.tokens.clear()
    before = game.you.place
    for way, place, why in (
            (RIGHT, (2, 2), "blocker"), (LEFT, (0, 2), "edge"),
            (UP, (2, ROWS - 1), "edge"), (DOWN, (2, 0), "edge")):
        game.you.place = place
        game.update(1)
        game.take_events()
        game.hold(way)
        game.hold(None)
        assert game.you.place == place and ("bump", why) in game.events
    assert before == (2, 2)


def test_what_is_ahead_is_told_one_square_before():
    game = walk()
    game.floor.blocks.add((3, 2))
    game.hold(RIGHT)
    assert "ahead" not in names(game)
    game.update(STEP + TICK)
    assert ("ahead", "blocker") in game.events


def test_slow_squares_take_longer_to_leave():
    game = walk()
    game.floor.slow.add((1, 2))
    game.hold(RIGHT)
    game.update(SLOW_STEP - 2 * TICK)
    assert game.you.place == (1, 2)
    game.update(3 * TICK)
    assert game.you.place == (2, 2)


def test_a_quick_step():
    game = meet()
    game.dash()
    assert game.distance(game.rivals[0]) == 2
    game.dash()
    assert names(game)[-1] == "locked"
    game.update(DASH_WAIT)
    game.held = UP
    game.dash()
    assert game.you.place == (7, 3)


def test_a_fence_opens_and_closes_and_never_closes_on_anyone():
    game = Game(Rules(), 1)
    game.number = 3
    game.enter()
    game.waiting = []
    game.begin()
    game.update(SET_TIME)
    fence = game.floor.fences[0]
    game.floor.blocks.clear()
    changes, was = [], fence.open
    for tick in range(1500):
        game.update(TICK)
        if fence.open != was:
            was = fence.open
            changes.append(tick * TICK)
    spans = [b - a for a, b in zip(changes, changes[1:])]
    assert {round(s, 1) for s in spans} == {OPEN, CLOSED}
    while fence.open:
        game.update(TICK)
    game.you.place = fence.column - 1, 2
    game.update(1)
    if not fence.open:
        game.hold(RIGHT)
        game.hold(None)
        assert ("bump", "fence") in game.events
    while not fence.open:
        game.update(TICK)
    game.you.step_wait = 0
    game.hold(RIGHT)
    game.hold(None)
    assert game.you.place[0] == fence.column
    game.update(6)
    assert fence.open


# ---- tokens and the exit -------------------------------------------------
def test_tokens_open_the_exit():
    game = walk()
    need, floor = game.sector.need, game.floor
    floor.exit = floor.columns - 1, 2
    floor.tokens = {(n + 1, 2) for n in range(need)}
    game.charge = 50.0
    for n in range(need):
        assert not game.exit_open
        game.update(1)
        game.hold(RIGHT)
        game.hold(None)
        assert game.found == n + 1 and game.score == n + 1
    assert game.exit_open and ("exit opens",) in game.events
    assert game.charge > 50 and not floor.tokens


def test_the_closed_exit_stops_you_and_the_open_one_ends_the_sector():
    game = walk()
    end = game.floor.columns - 2, game.floor.exit[1]
    game.you.place = end
    game.hold(RIGHT)
    game.hold(None)
    assert ("bump", "exit") in game.events and game.you.place == end
    game.found = game.sector.need
    game.clock = 47.0
    game.update(1)
    game.hold(RIGHT)
    assert game.number == 1 and game.state == READY
    assert game.score == CLEAR + 4 and game.found == 0
    assert ("sector done", 0, CLEAR + 4) in game.events


def test_the_way_on():
    game = walk()
    game.floor.tokens = {(20, 2)}
    assert game.goal() is None and game.way_on() == 1
    game.you.place = 15, 2
    assert game.goal() == (20, 2) and game.way_on() == 0
    game.floor.tokens = {(3, 2)}
    game.you.place = 20, 2
    assert game.way_on() == -1
    game.found = game.sector.need
    assert game.goal() == game.floor.exit


def test_a_whole_walk_ends():
    game = walk(sectors=2)
    for number in range(2):
        game.floor.blocks.clear()
        game.floor.fences.clear()
        game.waiting, game.found = [], 9
        game.begin()
        game.update(SET_TIME)
        game.you.place = game.floor.columns - 2, game.floor.exit[1]
        game.hold(RIGHT)
        game.hold(None)
    assert game.state == OVER and game.won and game.tally.sectors == 2


# ---- tags ----------------------------------------------------------------
@pytest.mark.parametrize("action", [TAG, PULSE])
def test_the_reach_of_a_tag(action):
    for gap in (1, 2, 3):
        game = meet(gap)
        game.act(game.you, action)
        game.update(game.windup_time(action) + action.active + 3 * TICK)
        assert ("tagged" in names(game)) == (gap <= action.far)
        assert ("miss" in names(game)) == (gap > action.far)
        assert game.score == (action.points if gap <= action.far else 0)


def test_a_challenger_without_sparks_goes_home():
    game = meet(sparks=2)
    for _ in range(2):
        game.act(game.you, TAG)
        game.update(1.5)
    assert not game.rivals and game.tally.sent_home == 1
    assert ("goes home", 0, "Blinker") in game.events


def test_a_tag_goes_to_the_nearest():
    game = meet(2, 1)
    game.act(game.you, PULSE)
    game.update(1.5)
    assert [r.sparks for r in game.rivals] == [3, 1]


def test_two_tags_in_the_same_step_both_count():
    game = meet()
    game.act(game.you, TAG)
    game.act(game.rivals[0], TAG)
    game.update(game.windup_time(TAG) + 3 * TICK)
    assert game.score == 1 and game.charge == FULL - TAG.drain


def test_a_tag_stops_a_windup():
    game = meet()
    game.act(game.you, TAG)
    game.update(0.1)
    game.act(game.rivals[0], PULSE)
    game.update(3)
    assert game.score == 1 and game.charge == FULL


def test_a_guard():
    for early, stops in ((0.3, True), (GUARD_TIME + 0.1, False)):
        game = meet(2, level="easy")
        game.act(game.rivals[0], PULSE)
        game.update(game.windup_time(PULSE) - early)
        game.set_guard(True)
        game.update(early + 5 * TICK)
        assert (game.charge == FULL) == stops
        assert ("blocked", 0) in game.events or not stops
    game.set_guard(True)
    assert game.you.phase != GUARD
    game.update(GUARD_REST + 0.5)
    game.set_guard(True)
    assert game.you.phase == GUARD


def test_after_a_tag_you_are_safe_for_a_moment():
    game = meet(1, 2)
    game.act(game.rivals[0], TAG)
    game.update(game.windup_time(TAG) + 3 * TICK)
    assert game.charge == FULL - TAG.drain
    game.act(game.rivals[1], PULSE)
    game.update(game.windup_time(PULSE) + 3 * TICK)
    assert game.charge == FULL - TAG.drain and SAFE > 1


def test_combos_only_with_the_advanced_moves():
    for advanced, total in ((False, 3), (True, 4)):
        game = meet(sparks=9, advanced=advanced)
        game.act(game.you, TAG)
        game.update(1.5)
        game.act(game.you, TAG)
        game.update(COMBO_TIME + 1.5)        # too long
        game.act(game.you, TAG)
        game.update(1.5)
        assert game.score == total


def test_energy():
    game = meet(3)
    game.you.energy = PULSE.cost - 1
    assert not game.act(game.you, PULSE) and "tired" in names(game)
    assert game.act(game.you, TAG)
    game.update(20)
    assert game.you.energy == FULL


# ---- tries ---------------------------------------------------------------
def test_without_charge_you_lose_a_try():
    for column, half in ((8, False), (15, True)):
        game = meet()
        game.half = half
        game.charge, game.score = TAG.drain, 7
        game.act(game.rivals[0], TAG)
        game.update(1)
        assert game.tries == TRIES - 1 and game.state == SHOW
        assert ("try lost", "charge", TRIES - 1) in game.events
        game.waiting = []
        game.update(SHOW_TIME + SET_TIME)
        assert game.state == LIVE and game.charge == FULL
        assert game.score == 7 and not game.rivals
        assert game.you.place == (game.floor.middle if half
                                  else game.floor.entry)


def test_time_runs_out():
    game = walk()
    game.clock = 0.05
    game.update(0.1)
    assert ("try lost", "time", 2) in game.events
    game.update(SHOW_TIME + SET_TIME)
    assert game.clock > 90
    game = walk(clock=False)
    game.update(200)
    assert game.tries == TRIES and game.clock == game.sector.seconds


def test_the_last_try():
    game = meet()
    game.tries, game.charge = 1, 5.0
    game.act(game.rivals[0], TAG)
    game.update(1)
    assert game.state == OVER and not game.won


# ---- challengers ---------------------------------------------------------
def play(game, seed, seconds):
    """Somebody who walks right and does things at random."""
    dice = random.Random(seed)
    for _ in range(round(seconds / TICK)):
        if game.state == READY:
            game.begin()
        if game.state == LIVE and dice.random() < 0.08:
            what = dice.randrange(12)
            if what < 8:
                game.hold(WAYS[what] if what < 4 else RIGHT)
                game.hold(None)
            elif what < 10:
                game.act(game.you, (TAG, PULSE)[what - 8])
            else:
                game.set_guard(what == 10)
        game.update(TICK)
        yield game


@pytest.mark.parametrize("level", LEVELS)
def test_challengers_keep_the_rules(level):
    """Never two on a square, never two windups, never out of nowhere."""
    did, last_end = set(), -9.0
    for seed in range(4):
        game = Game(Rules(level, 5), seed)
        game.number = seed + 1
        game.enter()
        last_end = -9.0
        for game in play(game, seed, 60):
            places = [a.place for a in (game.you, *game.rivals)]
            assert len(set(places)) == len(places)
            assert all(p not in game.floor.blocks and game.floor.inside(p)
                       for p in places)
            assert len(game.rivals) <= LEVELS[level].rivals
            assert len({r.slot for r in game.rivals}) == len(game.rivals)
            acting = [r for r in game.rivals if r.phase in (WINDUP, STRIKE)]
            assert len(acting) <= 1
            for event in game.take_events():
                did.add(event[0])
                if event[0] == "arrives":
                    new = next(r for r in game.rivals if r.slot == event[1])
                    assert game.distance(new) >= ARRIVE
                    assert game.visible(new.place) and new.think > 1
                if event[0] == "windup" and event[1] >= 0:
                    now = game.ticks * TICK
                    assert now - last_end >= BREATHER - 0.02
                    last_end = now + event[3]
            if game.state == OVER:
                break
    assert {"arrives", "windup", "rival step"} <= did


def test_a_challenger_guards_only_after_its_reaction_time():
    guarded = 0
    for seed in range(60):
        game = walk(seed=seed, level="standard")
        game.you.place = 8, 2
        game.rivals = [Actor((9, 2), 0, STYLES[1], 3, think=99.0)]
        game.act(game.you, PULSE)
        game.update(game.level.react - 2 * TICK)
        assert "guard" not in names(game)
        game.update(0.1)
        guarded += "guard" in names(game)
    assert 10 < guarded < 60


def test_the_same_presses_and_seed_give_the_same_walk():
    logs = []
    for rate in (1, 3):
        game, log = Game(Rules(), 9), []
        for step in range(2500):
            if game.state == READY:
                game.begin()
            if step % 12 == 0:
                game.hold((RIGHT, UP, RIGHT, DOWN)[step // 12 % 4])
                game.hold(None)
            if step % 50 == 0:
                game.act(game.you, TAG)
            for _ in range(3 // rate):
                game.update(TICK * rate)
            log += game.take_events()
        logs.append(log)
    assert logs[0] == logs[1] and len(logs[0]) > 100


def test_an_endless_walk_gets_harder():
    game = Game(Rules(endless=True), 1)
    levels = []
    for number in range(8):
        game.number = number
        game.enter()
        levels.append(game.level_name)
    assert levels == ["easy"] * 2 + ["standard"] * 3 + ["challenging"] * 3


# ---- practice ------------------------------------------------------------
def test_practice_cannot_be_lost():
    for drill, most in (("walk", 0), ("tokens", 0), ("one", 1),
                        ("two", 2), ("windup", 1)):
        game, seen = Game(Rules("easy", drill=drill), 1), 0
        for game in play(game, 1, 100):
            seen = max(seen, len(game.rivals))
            assert game.tries == TRIES and game.state != OVER
        assert seen == most and game.charge >= LOW


def test_the_practice_challenger_is_judged():
    game = Game(Rules("easy", drill="windup"), 1)
    game.begin()
    told = []
    while len(told) < 6:
        game.update(TICK)
        rival = game.rivals[0] if game.rivals else None
        if rival and rival.phase == WINDUP and rival.left < 0.3 \
                and game.trial.count % 2 == 0 and game.you.phase == IDLE:
            game.set_guard(True)
        told += [e[1] for e in game.take_events() if e[0] == "judged"]
    assert told == ["tagged", "guarded"] * 3 and game.trial.good == 3
