"""
CMSC 14200, Winter 2026
Homework 5

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""

import pygame
import sys
import os
from barchart import BarChart
from typing import Optional, Dict

class GraphicalBarChart(BarChart):

    def __init__(self, surface: pygame.Surface, x: int, y: int, width: int, 
                 height: int, data: list):
        super().__init__(data)

        self.surface = surface
        self.rect = pygame.Rect(x, y, width, height)

        self.current_data = list(data) # make a copy
        self.target_data = list(data) # make a copy

        self.animation_speed = 0.1

        self._flag_cache: Dict[str, Optional[pygame.Surface]] = {}
        self._font = pygame.font.SysFont(None, 22)

    def _load_flag(self, filename: str) -> Optional[pygame.Surface]:
        if not isinstance(filename, str) or filename.strip() == "":
            return None

        if filename in self._flag_cache:
            return self._flag_cache[filename]

        path = os.path.join("..", "resources", "images", "flags", filename)
        try:
            img = pygame.image.load(path).convert_alpha()
            self._flag_cache[filename] = img
            return img
        except Exception:
            self._flag_cache[filename] = None
            return None


    def draw(self) -> None:
        """
        Draw a bar chart representing data from a single olympic
        year. You will need to:
        
            - draw a bar for each quantity of decorated athletes
            - determine a layout for the bars in the chart
            - label the bars in the chart using the provided flag images

        """
        pygame.draw.rect(self.surface, (200, 200, 200), self.rect, 2)

        data = list(self.current_data)
        if not data:
            return

        deco = "Decorated_Athletes"
        data_sorted = sorted(data, key=lambda d: d.get(deco, 0), reverse=True)

        max_val = max(d.get(deco, 0) for d in data_sorted)
        if max_val <= 0:
            max_val = 1

        pad = 12
        row_h = (self.rect.height - 2 * pad) / len(data_sorted)
        flag_size = int(row_h * 0.75)
        label_w = flag_size + 10
        bar_left = self.rect.x + pad + label_w
        bar_right = self.rect.right - pad
        bar_max_w = max(10, bar_right - bar_left)

        for i, item in enumerate(data_sorted):
            val = float(item.get(deco, 0))
            noc = str(item.get("NOC", ""))
            flag_file = item.get("Flag", "")

            y_top = self.rect.y + pad + int(i * row_h)
            bar_h = max(6, int(row_h * 0.65))
            bar_y = y_top + int((row_h - bar_h) / 2)

            flag_img = self._load_flag(flag_file)
            if flag_img is not None:
                flag_scaled = pygame.transform.smoothscale(flag_img, (flag_size, flag_size))
                self.surface.blit(flag_scaled, (self.rect.x + pad, y_top + int((row_h - flag_size) / 2)))
            else:
                pygame.draw.rect(
                    self.surface, (120, 120, 120),
                    pygame.Rect(self.rect.x + pad, y_top + int((row_h - flag_size) / 2), flag_size, flag_size),
                    1
                )

            bar_w = int((val / max_val) * bar_max_w)
            bar_rect = pygame.Rect(bar_left, bar_y, bar_w, bar_h)
            pygame.draw.rect(self.surface, (80, 160, 240), bar_rect, border_radius=6)

            label = f"{noc}  {val:.0f}"
            text_surf = self._font.render(label, True, (240, 240, 240))
            self.surface.blit(text_surf, (bar_left + 8, bar_y + (bar_h - text_surf.get_height()) // 2))
