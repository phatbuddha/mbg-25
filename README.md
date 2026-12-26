# B(25) = 39

> Draft result, December 2026. Not peer reviewed.

A message starts at one vertex of a graph. In each round, every vertex informed at the start of the round can pass it to one neighbour. The broadcast function B(n) is the smallest number of edges in an n-vertex graph where every vertex can reach all the others in ⌈log₂ n⌉ rounds. For n = 25, that is five rounds.

The published bounds we know of are 38 ≤ B(25) ≤ 40 [1, 2]. We prove that **B(25) = 39**.

## Lower bound: 38 edges are not enough

Suppose a 38-edge graph works. Every vertex must have degree at least 2. Let H be the set of vertices of degree 4 or more.

- **Degree-2 vertices have no slack.** As a source, such a vertex reaches at most 1 + 16 + 8 = 25 vertices. So both its neighbours are in H, one of them has degree at least 5, and round 5 matches every other degree-2 vertex to its own neighbour in H.
- **Neither do degree-3 vertices whose neighbours all have degree 3.** They reach at most 1 + 13 + 7 + 4 = 25. So one of their neighbours is adjacent to H, and the graph has at most |H| degree-2 vertices.

Let c be the number of degree-3 vertices, and b the number of edges between them and H. The second fact gives c ≤ 3b, and c ≤ b if every degree-3 vertex has a neighbour in H. Let q be the sum of (deg v − 4) over H. Counting edges leaves three cases, all impossible.

Let k be the number of degree-2 vertices and h = |H|. Counting degrees gives k = h + q − 1. If k > 0, the first fact gives 1 ≤ q ≤ 2, since k − 1 ≤ h. Each degree-2 vertex can be assigned to its first callee, which has degree d ≥ 5 and at least two neighbours of degree ≥ 3. Since d − 2 ≤ 3(d − 4), we obtain k ≤ 3q. Moreover, the first callee must call another vertex in H in round 2, so b ≤ 4h + q − 2k − 2 = 2h − q.

| Case | c | b | Contradicts |
|---|---|---|---|
| No degree-2 vertices | 24 | ≤ 4 | c ≤ 3b |
| Some degree-2 vertices, q = 1 | ≥ 19 | ≤ 5 | c ≤ 3b |
| Some degree-2 vertices, q = 2 | ≥ 14 | ≤ 8 | c ≤ b |

In the last case there are more than |H| degree-2 vertices, so every degree-3 vertex must have a neighbour in H.

Adding edges cannot destroy the broadcast property, so its enough to rule out exactly 38 edges.

## Upper bound: a graph with 39 edges

With vertices A to Y:

```
AH AQ AU BI BO BY CG CM DG DT DY EL ES
EV FH FN FO GJ GS GW HJ HK IL IW KW LU
MQ MU MX NS NT OX PW PX QR QV RW TX VY
```

`check.py` replays a five-round schedule from each of the 25 sources (600 calls in total). It can also be independently checked via its JSON certificate in this repo.
Removing any one edge breaks the graph. It is not the only one with 39 edges (for instance, replacing CM and QV with AC and RV gives another MBG that is not isomorphic to this one)

## References

1. G. Barsky, H. Grigoryan, H. A. Harutyunyan, *Tight lower bounds on broadcast function for n = 24 and 25*, Discrete Applied Mathematics 175 (2014). [doi](https://doi.org/10.1016/j.dam.2014.05.018)
2. J.-C. Bermond, P. Hell, A. L. Liestman, J. G. Peters, *Sparse broadcast graphs*, Discrete Applied Mathematics 36 (1992). [doi](https://doi.org/10.1016/0166-218X(92)90226-Z)
