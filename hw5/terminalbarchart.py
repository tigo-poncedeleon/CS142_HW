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

from rich.console import Console
from rich.table import Table
from barchart import BarChart

class TerminalBarChart(BarChart):

    def __init__(self, data: list, year: int):

        super().__init__(data)
        self.year = year
        self.max_bar_width = 30
        self.console = Console()

    def draw(self):
        deco = "Decorated_Athletes"

        table = Table(title=f"Animated Bar Chart — {self.year}", show_header=True)
        table.add_column("Country", justify="left")
        table.add_column("Decorated Athletes", justify="right")
        
        char = "[red on red]_[/]"

        data = list(self.current_data)
        if not data:
            return table

        data_sorted = sorted(data, key=lambda d: d.get(deco, 0), reverse=True)

        max_val = max(float(d.get(deco, 0)) for d in data_sorted)
        if max_val <= 0:
            max_val = 1.0

        for item in data_sorted:
            noc = str(item.get("NOC", ""))
            val = float(item.get(deco, 0))

            bar_len = int((val / max_val) * self.max_bar_width)
            bar = char * bar_len

            table.add_row(f"{noc} {bar}", f"{val:.1f}")

        return table
