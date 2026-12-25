"""Draws the floor that can be seen, the challengers and the meters."""
import pygame

from game import (FULL, GUARD, GUARD_TIME, IDLE, RECOVERY, ROWS, STRIKE,
                  WINDOW, WINDUP)
from panel import BLACK, RED, WHITE, YELLOW, Panel

BLUE, GREEN, LINE = (90, 170, 255), (90, 230, 130), (90, 120, 160)
VIOLET, STALL = (225, 130, 255), (120, 110, 100)
CELL, LEFT_EDGE, BOTTOM = 74, 193, 480


class Street(Panel):
    CASE, TRIM = (32, 40, 84), (255, 150, 200)

    def spot(self, game, place: tuple) -> tuple[int, int]:
        return (LEFT_EDGE + (place[0] - game.camera) * CELL,
                BOTTOM - place[1] * CELL)

    def draw(self, surface, game, names=()) -> None:
        self.window(surface, (170, 24), "SCORE", f"{game.score:3d}", 28)
        left = min(int(game.clock + 0.99), 999)
        self.window(surface, (440, 24), "TIME", f"{left:3d}", 28)
        self.window(surface, (640, 24), "SECTOR", f"{game.number + 1:2d}",
                    28)
        self.window(surface, (830, 24), "TOKENS",
                    f"{game.found}-{game.sector.need}", 28)
        self.window(surface, (1030, 24), "TRIES", str(game.tries), 28)
        self.floor(surface, game)
        for rival in game.rivals:
            if game.visible(rival.place):
                self.actor(surface, game, rival)
        self.actor(surface, game, game.you)
        self.map(surface, game)
        self.meters(surface, game)

    def floor(self, surface, game) -> None:
        floor = game.floor
        white = WHITE if self.contrast else LINE
        box = pygame.Rect(LEFT_EDGE - 40, BOTTOM - 4 * CELL - 40,
                          WINDOW * CELL + 6, ROWS * CELL + 6)
        pygame.draw.rect(surface, white, box, 4, border_radius=8)
        for column in range(game.camera, game.camera + WINDOW):
            fence = game.fence_at(column)
            for row in range(ROWS):
                place = column, row
                x, y = self.spot(game, place)
                cell = pygame.Rect(x - 30, y - 30, 60, 60)
                if place in floor.blocks:
                    pygame.draw.rect(surface, STALL, cell, border_radius=6)
                    pygame.draw.line(surface, BLACK, cell.topleft,
                                     cell.bottomright, 5)
                    pygame.draw.line(surface, BLACK, cell.topright,
                                     cell.bottomleft, 5)
                elif place in floor.slow:
                    for n in range(3):       # waves
                        points = [(x - 24 + k * 12, y - 14 + n * 14
                                   + (4 if k % 2 else -4)) for k in range(5)]
                        pygame.draw.lines(surface, BLUE, False, points, 3)
                else:
                    self.light(surface, (x, y), "off")
                if place in floor.tokens:
                    self.light(surface, (x, y), "diamond", YELLOW, 17)
                if place == floor.exit:
                    self.exit(surface, cell, game.exit_open)
            if fence:
                x, _ = self.spot(game, (column, 0))
                top, end = BOTTOM - 4 * CELL - 34, BOTTOM + 34
                if fence.open:               # only its posts
                    for y in (top, end - 14):
                        pygame.draw.rect(surface, GREEN, (x - 7, y, 14, 14))
                else:
                    for shift in (-9, 0, 9):
                        pygame.draw.line(surface, VIOLET, (x + shift, top),
                                         (x + shift, end), 4)
        way = game.way_on()
        if way:                              # nothing in sight: go on
            x = 600 + way * 490
            pygame.draw.polygon(surface, YELLOW, [
                (x + way * 34, 332), (x - way * 14, 292),
                (x - way * 14, 372)])

    def exit(self, surface, cell, is_open: bool) -> None:
        color = GREEN if is_open else WHITE
        pygame.draw.rect(surface, color, cell, 5)
        if is_open:
            self.text(surface, "EXIT", cell.center, 22, color)
        else:
            for n in range(1, 4):
                x = cell.x + n * 15
                pygame.draw.line(surface, color, (x, cell.y),
                                 (x, cell.bottom), 4)

    def actor(self, surface, game, actor) -> None:
        place = self.spot(game, actor.place)
        mine = actor is game.you
        if mine and actor.safe > 0 and round(actor.safe * 10) % 2:
            return                           # it blinks for a moment
        shape, color = (("dot", RED) if mine else ("square", BLUE)
                        if actor.slot == 0 else ("up", VIOLET))
        self.light(surface, place, shape, color, 20)
        if not mine:
            self.text(surface, str(actor.slot + 1), place, 26, BLACK)
            for n in range(actor.sparks if actor.sparks < 6 else 0):
                pygame.draw.circle(surface, YELLOW, (
                    place[0] - 14 + n * 14, place[1] + 31), 5)
        if actor.phase == WINDUP:
            part = actor.left / game.windup_time(actor.action)
            pygame.draw.circle(surface, YELLOW, place, round(27 + 24 * part),
                               5)
        elif actor.phase == STRIKE:
            self.light(surface, place, "cross", YELLOW, 32)
        elif actor.phase == GUARD:
            box = pygame.Rect(0, 0, 62, 62)
            box.center = place
            pygame.draw.rect(surface, WHITE if self.contrast else GREEN, box,
                             5)
        elif actor.phase == RECOVERY:
            self.text(surface, "...", (place[0], place[1] - 34), 30)

    def map(self, surface, game) -> None:
        """The whole sector as a thin line: where you are, and the window."""
        scale = 880 / game.floor.columns
        box = pygame.Rect(160, 540, 880, 14)
        pygame.draw.rect(surface, (46, 46, 52), box)
        pygame.draw.rect(surface, WHITE, (
            round(160 + game.camera * scale), 538, round(WINDOW * scale),
            18), 2)
        x = round(160 + (game.you.place[0] + 0.5) * scale)
        pygame.draw.circle(surface, RED, (x, 547), 9)

    def meters(self, surface, game) -> None:
        you = game.you
        for y, label, value, color in ((590, "CHARGE", game.charge, RED),
                                       (630, "ENERGY", you.energy, GREEN)):
            self.text(surface, label, (150, y), 22)
            box = pygame.Rect(210, y - 11, 330, 22)
            pygame.draw.rect(surface, (46, 46, 52), box)
            pygame.draw.rect(surface, color, (
                box.x, box.y, round(box.w * value / FULL), box.h))
            pygame.draw.rect(surface, WHITE, box, 2)
        x = 570
        for actor, name in ((you, "YOU"), *((r, f"{r.slot + 1}")
                                            for r in game.rivals)):
            if actor is not you and not game.visible(actor.place):
                continue
            y = {-1: 580, 0: 610, 1: 640}[actor.slot]
            word, part = "", 0.0
            if actor.phase in (WINDUP, STRIKE):
                word = actor.action.name.upper()
                part = 1.0 if actor.phase == STRIKE else 1 - (
                    actor.left / game.windup_time(actor.action))
            elif actor.phase == GUARD:
                word, part = "GUARD", actor.left / GUARD_TIME
            elif actor.phase == RECOVERY:
                word = "RECOVERING"
            self.text(surface, name, (x + 30, y), 22)
            box = pygame.Rect(x + 70, y - 9, 220, 18)
            pygame.draw.rect(surface, (46, 46, 52), box)
            pygame.draw.rect(surface, YELLOW, (
                box.x, box.y, round(box.w * part), box.h))
            pygame.draw.rect(surface, WHITE, box, 2)
            if actor.phase != IDLE:
                self.text(surface, word, (x + 385, y), 22, YELLOW)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (32, 40, 84), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=80)
    pygame.draw.rect(big, STALL, (180, 180, 200, 200))
    pygame.draw.polygon(big, YELLOW, [(740, 170), (850, 290), (740, 410),
                                      (630, 290)])
    pygame.draw.circle(big, RED, (330, 680), 120)
    pygame.draw.polygon(big, VIOLET, [(700, 540), (840, 800), (560, 800)])
