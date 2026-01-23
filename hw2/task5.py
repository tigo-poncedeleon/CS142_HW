"""
CMSC 14200, Winter 2026
Homework 2, Task 5

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""

# Note: task5.py starts off as a copy of the Quitter from Discussion 2.
# Modify it to build the app described in the homework description.

import sys
import pygame

DEFAULT_BGCOLOR = (0,0,100)
DEFAULT_WIDTH   = 809
DEFAULT_HEIGHT  = 500
DOT_RADIUS = 8
DOT_COLOR = (255, 255, 255)
LINE_COLOR = (200, 200, 200)

# type synonym for convenience
rgb = tuple[int,int,int]

class Quitter:

    bgcolor : rgb
    width   : int
    height  : int
    surface : pygame.Surface
    clock   : pygame.time.Clock

    def __init__(self,
                 bgcolor : rgb = DEFAULT_BGCOLOR,
                 width   : int = DEFAULT_WIDTH,
                 height  : int = DEFAULT_HEIGHT) -> None:
        self.bgcolor = bgcolor if bgcolor else DEFAULT_BGCOLOR
        self.width   = width if width else DEFAULT_WIDTH
        self.height  = height if height else DEFAULT_HEIGHT
        self.dots = []
        self.mode = "null"

    def run_app(self) -> None:
        pygame.init()
        pygame.display.set_caption("Quitter")
        self.surface = pygame.display.set_mode((self.width,self.height))
        self.clock = pygame.time.Clock()
        self.run_event_loop()

    def quit_app(self) -> None:
        pygame.quit()
        sys.exit()
    
    def get_distances(self, p_1, p_2):
        dx = p_1[0] - p_2[0]
        dy = p_1[1] - p_2[1]
        return ((dx * dx) + (dy * dy)) ** 0.5
    
    def find_extremes(self):
        if not self.dots:
            return None

        north = self.dots[0]
        south = self.dots[0]
        east = self.dots[0]
        west = self.dots[0]

        for dot in self.dots:
            if dot[1] < north[1]: 
                north = dot
            if dot[1] > south[1]: 
                south = dot
            if dot[0] > east[0]:
                east = dot 
            if dot[0] < west[0]:
                west = dot
        
        return [north, east, south, west]

    def on_click(self, mouse_pos):
        clicked_dot_index = -1

        for i in range(len(self.dots)):
            dist = self.get_distances(mouse_pos, self.dots[i])
            if dist <= DOT_RADIUS:
                clicked_dot_index = i
                break
                
        if clicked_dot_index != -1:
            self.dots.pop(clicked_dot_index)
        else:
            self.dots.append(mouse_pos)


    def draw_window(self) -> None:
        self.surface.fill(self.bgcolor)
        pygame.display.update()

        if self.mode == "all":
            for i in range(len(self.dots)):
                for j in range(i + 1, len(self.dots)):
                    pygame.draw.line(self.surface, LINE_COLOR, self.dots[i], \
                    self.dots[j], 1)
        
        elif self.mode == "quad" and len(self.dots) >= 4:
            points = self.find_extremes()
            pygame.draw.lines(self.surface, LINE_COLOR, True, points, 1)

        for dot in self.dots:
            pygame.draw.circle(self.surface, DOT_COLOR, dot, DOT_RADIUS)

        pygame.display.update()

    def run_event_loop(self) -> None:
        while True:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.quit_app()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.on_click(event.pos)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        self.quit_app()
                    elif event.key == pygame.K_a:
                        self.mode = "all"
                    elif event.key == pygame.K_4:
                        self.mode = "quad"
                    elif event.key == pygame.K_n:
                        self.mode = "null"
                    elif event.key == pygame.K_z:
                        if len(self.dots) > 0:
                            self.dots.pop()
                    elif event.key == pygame.K_ESCAPE:
                        self.dots = []
                        self.mode = "null"

            self.draw_window()
            self.clock.tick(24) # throttle redrawing the window at 24fps (24 frames per second)

# ========

if __name__ == "__main__":
    q = Quitter()
    q.run_app()

