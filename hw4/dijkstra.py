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
from typing import List
import heapq
from weightedgraph import Vertex, Edge, WeightedGraph, Metric

def dijkstra(graph: WeightedGraph,
             src: Vertex, dst: Vertex, m: Metric) -> List[Edge]:
    """Find the best path in graph 'graph' between src and dst.
       Use metric m as the quantity to minimize.
       Return empty list if no path exists."""
       
    dist: dict[Vertex, float] = {src: 0.0}
    prev_edge: dict[Vertex, Edge] = {}

    pq: list[tuple[float, int, Vertex]] = []
    tie: int = 0

    heapq.heappush(pq, (0.0, tie, src))
    tie += 1

    visited: set[Vertex] = set()

    while pq:
        current_dist, _, u = heapq.heappop(pq)

        if u in visited:
            continue
        visited.add(u)

        if u == dst:
            break

        for edge in u.edges:
            v = edge.b if edge.a == u else edge.a

            if v in visited:
                continue

            weight = edge.weight(m)
            new_dist = current_dist + weight

            if v not in dist or new_dist < dist[v]:
                dist[v] = new_dist
                prev_edge[v] = edge
                heapq.heappush(pq, (new_dist, tie, v))
                tie += 1

    if src == dst:
        return []

    if dst not in prev_edge:
        return []

    path: list[Edge] = []
    current = dst
    while current != src:
        edge = prev_edge[current]
        path.append(edge)
        current = edge.b if edge.a == current else edge.a

    path.reverse()
    return path
