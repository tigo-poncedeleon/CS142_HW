"""
CMSC 14200, Winter 2026
Homework #4

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""
import sys
import pygame
import pygame.gfxdraw
from typing import List, Optional 

from weightedgraph import WeightedGraph, Metric, Vertex, Edge 
from dijkstra import dijkstra

BACKGROUND = (128, 128, 128)

VERTEX_RADIUS = 8
VERTEX_FILL = (255, 255, 255)
VERTEX_SELECTED = (255, 255, 0)
VERTEX_BORDER = (0, 0, 0)

EDGE_COLOR = (0, 0, 0)
PATH_EDGE_COLOR = (0, 0, 255)

WIDTH = 1000
HEIGHT = 500
BORDER = 60

CITIES_FILE = "cities"
ROADS_FILE = "roads"

def mode_name(m: Metric) -> str:
    if m == Metric.Distance:
        return "distance"
    if m == Metric.Time:
        return "travel time"
    if m == Metric.Toll:
        return "toll"
    return "ugliness"


class DrawGraph:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("DrawGraph")
        self.surface = pygame.display.set_mode((WIDTH + 2 * BORDER, HEIGHT + 2 * BORDER))
        self.clock = pygame.time.Clock()

        self.g = WeightedGraph(CITIES_FILE, ROADS_FILE)

        self.edges: List[Edge] = []
        seen = set()
        for v in self.g.vertices.values():
            for e in v.edges:
                if id(e) not in seen:
                    seen.add(id(e))
                    self.edges.append(e)

        self.mode = Metric.Distance
        self.selected: Optional[Vertex] = None         
        self.path_edges: List[Edge] = []    

        print("Mode:", mode_name(self.mode))

        self.event_loop()

    def pos(self, v: Vertex) -> tuple[int, int]:
        return (int(v.x + BORDER), int(v.y + BORDER))


    def vertex_clicked(self, mx: int, my: int) -> Optional[Vertex]:
        for v in self.g.vertices.values():
            x, y = self.pos(v)
            dx = mx - x
            dy = my - y
            if dx * dx + dy * dy <= VERTEX_RADIUS * VERTEX_RADIUS:
                return v
        return None

    def edge_thickness(self, e: Edge) -> int:
        if self.mode == Metric.Distance:
            return 1

        if self.mode == Metric.Time:
            value = e.speed
            return 1 + value // 10

        if self.mode == Metric.Toll:
            value = e.toll
            return 1 + value

        value = e.ugly
        return 1 + value

    def draw(self) -> None:
        self.surface.fill(BACKGROUND)

        for e in self.edges:
            p1 = self.pos(e.a)
            p2 = self.pos(e.b)

            if e in self.path_edges:
                color = PATH_EDGE_COLOR
            else:
                color = EDGE_COLOR

            w = self.edge_thickness(e)
            if w <= 1:
                pygame.draw.aaline(self.surface, color, p1, p2)
            else:
                if w > 12:
                    w = 12
                pygame.draw.line(self.surface, color, p1, p2, w)

        for v in self.g.vertices.values():
            x, y = self.pos(v)
            fill = VERTEX_SELECTED if (v == self.selected) else VERTEX_FILL
            pygame.gfxdraw.filled_circle(self.surface, x, y, VERTEX_RADIUS, fill)
            pygame.gfxdraw.aacircle(self.surface, x, y, VERTEX_RADIUS, VERTEX_BORDER)

    def print_path(self, src: Vertex, edges: List[Edge]) -> None:
        total = 0.0
        for e in edges:
            total += e.weight(self.mode)

        names = [src.name]
        cur = src
        for e in edges:
            if e.a == cur:
                cur = e.b
            else:
                cur = e.a
            names.append(cur.name)

        print("Path", mode_name(self.mode), "=", round(total, 4))
        print(" -> ".join(names))

    def handle_click(self, v: Vertex) -> None:
        print(v.name)

        if self.selected == v:
            self.selected = None
            return

        if self.selected is None:
            self.selected = v
            return

        src = self.selected
        dst = v

        self.path_edges = dijkstra(self.g, src, dst, self.mode)

        if not self.path_edges:
            print("No path found.")
        else:
            self.print_path(src, self.path_edges)

        self.selected = None

    def handle_key(self, key: int) -> None:
        if key == pygame.K_d:
            self.mode = Metric.Distance
            print("Mode:", mode_name(self.mode))
        elif key == pygame.K_m:
            self.mode = Metric.Time
            print("Mode:", mode_name(self.mode))
        elif key == pygame.K_4:
            self.mode = Metric.Toll
            print("Mode:", mode_name(self.mode))
        elif key == pygame.K_u:
            self.mode = Metric.Ugly
            print("Mode:", mode_name(self.mode))

    def event_loop(self) -> None:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()
                    self.handle_key(event.key)

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mx, my = event.pos
                    v = self.vertex_clicked(mx, my)
                    if v is not None:
                        self.handle_click(v)

            self.draw()
            pygame.display.update()
            self.clock.tick(24)


if __name__ == "__main__":
    DrawGraph()
