"""Check the parts of the B(25) = 39 proof that come down to counting.

  1. Upper bound: replay all 25 schedules (600 calls) on the 39-edge graph.
  2. Timing: confirm which rounds a source of degree two, or of degree three
     with three degree-three neighbours, is forced to call in.
  3. Lower bound arithmetic: list every degree profile that satisfies the
     inequalities of the proof. None exists with 38 or fewer edges.

The script does not prove the inequalities themselves. Those are Lemmas 2 to 4
and Section 3 of paper/b25.pdf.

Needs Python 3.6 or later and nothing else. Exits with status 1 on any failure.
"""
import string
import sys
from itertools import combinations

N, ROUNDS = 25, 5
V = string.ascii_uppercase[:N]

EDGES = """
AH AQ AU BI BO BY CG CM DG DT DY EL ES
EV FH FN FO GJ GS GW HJ HK IL IW KW LU
MQ MU MX NS NT OX PW PX QR QV RW TX VY
""".split()

# source | round 1 | round 2 | round 3 | round 4 | round 5, where UV: U calls V
SCHEDULES = """
A | AH | AQ HF | AU FN HJ QM | FO HK JG MX NS QV UL | GD KW LI MC NT OB QR SE VY XP
B | BI | BO IW | BY IL OF WG | FH GC LE OX WR YD | CM DT ES FN GJ HA LU RQ WK XP YV
C | CG | CM GW | GD MX WI | DY GS IL MQ WK XO | DT GJ IB KH LE MU OF QA SN WR XP YV
D | DG | DT GJ | DY GW JH TX | GS HA TN WI XM YB | AQ BO GC HK IL MU NF SE WR XP YV
E | ES | EL SG | EV GW LU SN | GJ LI NF UM VQ WP | FO GD IB JH MC NT PX QR UA VY WK
F | FH | FO HA | AQ FN HJ OB | AU BI HK JG NT OX QV | BY GC IL KW NS QR TD UM VE XP
G | GC | CM GW | GD MX WI | DY GS IL MQ WK XO | DT GJ IB KH LE MU OF QA SN WR XP YV
H | HA | AQ HF | AU FN HJ QM | FO HK JG MX NS QV UL | GD KW LI MC NT OB QR SE VY XP
I | IB | BO IW | BY IL OF WG | FH GC LE OX WR YD | CM DT ES FN GJ HA LU RQ WK XP YV
J | JG | GW JH | GD HA WI | AQ DT GC HF IL WP | AU CM DY FO GS HK IB LE PX QV TN WR
K | KW | KH WG | GD HA WI | AQ DT GC HF IL WP | AU CM DY FO GS HJ IB LE PX QV TN WR
L | LI | IW LU | IB LE UA WG | AH BO ES GD UM WP | AQ BY DT EV GJ HK MC OF PX SN WR
M | MQ | MX QA | AH MC QV XO | AU CG HF OB QR VE XT | BI ES FN GJ HK RW TD UL VY XP
N | NS | NF SG | FH GW NT SE | EL FO GC HA TD WR | AU CM DY EV GJ HK LI OB RQ TX WP
O | OF | FH OB | BI FN HA OX | AQ BY HJ IL NT XM | AU HK IW JG LE MC NS QR TD XP YV
P | PW | PX WG | GS WI XM | GJ IB MU SE WR XO | BY EV GD IL JH MC OF RQ SN UA WK XT
Q | QA | AH QM | AU HF MX QV | FN HJ MC QR UL VY XT | CG FO HK LI NS RW TD VE XP YB
R | RW | RQ WG | GD QA WI | AH DT GS IB QM WP | AU BO DY GJ HF IL MC PX QV SE TN WK
S | SE | EL SG | EV GW LU SN | GJ LI NF UM VQ WP | FO GD IB JH MC NT PX QR UA VY WK
T | TX | TD XM | DG MQ TN XO | DY GW MU NS OB QA XP | AH BI GJ MC NF QR SE UL WK YV
U | UA | AH UM | AQ HF MX UL | FN HK LI MC QV XT | CG FO HJ IB KW LE NS QR TD VY XP
V | VQ | QA VE | AH ES QM VY | AU EL HF MX QR SG YD | DT FO GJ HK LI MC RW SN XP YB
W | WG | GC WI | CM GD IB WK | BO DT GJ IL KH MQ WP | BY GS HA LE MU OF PX QV TN WR
X | XM | MC XO | CG MQ OB XP | BI GJ MU OF PW QV XT | BY FN GS IL JH QR TD UA VE WK
Y | YD | DG YV | DT GW VE YB | BO EL GC TX VQ WK | BI CM ES GJ KH LU OF QA TN WR XP
""".strip().splitlines()


def read_graph(pairs):
    """Return the edge set, or raise if a pair is malformed or repeated."""
    edges = set()
    for p in pairs:
        if len(p) != 2 or p[0] == p[1] or not set(p) <= set(V):
            raise ValueError("bad edge " + p)
        e = frozenset(p)
        if e in edges:
            raise ValueError("repeated edge " + p)
        edges.add(e)
    return edges


def replay(line, edges):
    """Replay one schedule. Return (source, number of calls, problems)."""
    source, *rounds = [part.split() for part in line.split("|")]
    source = source[0]
    problems = []
    if len(rounds) != ROUNDS:
        problems.append("has %d rounds" % len(rounds))
    informed = {source}
    calls = 0
    for r, calls_in_round in enumerate(rounds, 1):
        busy, new = set(), set()
        for call in calls_in_round:
            a, b = call
            where = "round %d, %s: " % (r, call)
            if frozenset(call) not in edges:
                problems.append(where + "not an edge")
            if a not in informed:
                problems.append(where + "caller does not have the message")
            if b in informed or b in new:
                problems.append(where + "receiver already has the message")
            if a in busy or b in busy:
                problems.append(where + "vertex used twice in one round")
            busy |= {a, b}
            new.add(b)
            calls += 1
        informed |= new
    if informed != set(V):
        problems.append("misses " + " ".join(sorted(set(V) - informed)))
    return source, calls, problems


def profile(edges):
    """Return (k, c, h, q): numbers of vertices of degree 2, 3 and >= 4, and
    the sum of deg - 4 over the last group."""
    deg = [sum(v in e for e in edges) for v in V]
    high = [d for d in deg if d >= 4]
    return deg.count(2), deg.count(3), len(high), sum(high) - 4 * len(high)


def best_subtree(r, max_calls):
    """Largest subtree of a vertex informed in round r that makes at most
    max_calls calls, with the sets of rounds that attain it."""
    later = range(r + 1, ROUNDS + 1)
    size = {rs: 1 + sum(2 ** (ROUNDS - t) for t in rs)
            for m in range(max_calls + 1) for rs in combinations(later, m)}
    top = max(size.values())
    return top, [rs for rs, s in size.items() if s == top]


def forced_rounds(degree, child_calls):
    """Rounds in which a source of this degree can call and still reach all 25
    vertices, if each vertex it calls makes at most child_calls calls."""
    good = []
    for m in range(degree + 1):
        for rs in combinations(range(1, ROUNDS + 1), m):
            if 1 + sum(best_subtree(r, child_calls)[0] for r in rs) >= N:
                good.append(rs)
    return good


def profiles_allowed(m):
    """All (k, c, h, q) with m edges that satisfy the proof's inequalities."""
    allowed = []
    for h in range(N + 1):
        for k in range(N + 1 - h):
            c = N - k - h
            q = 2 * m - (2 * k + 3 * c + 4 * h)
            if q < 0 or (h == 0 and q > 0):
                continue
            b_max = 4 * h + q - 2 * k
            if k > 0:
                if q < 1 or k - 1 > h or k > 3 * q:
                    continue
                b_max -= 2              # an edge inside H
            if b_max < 0 or c > 3 * b_max:
                continue
            if k > h and c > b_max:     # Lemma 3(b), then Lemma 4
                continue
            allowed.append((k, c, h, q))
    return allowed


def main():
    failures = []

    def report(ok, text):
        print(("ok    " if ok else "FAIL  ") + text)
        if not ok:
            failures.append(text)

    print("Upper bound")
    edges = read_graph(EDGES)
    report(len(edges) == 39, "graph has %d edges on 25 vertices" % len(edges))
    sources, total = [], 0
    for line in SCHEDULES:
        source, calls, problems = replay(line, edges)
        sources.append(source)
        total += calls
        for p in problems:
            report(False, "source %s, %s" % (source, p))
    report(sorted(sources) == list(V) and total == 600 and not failures,
           "%d schedules, %d calls, every vertex reached" % (len(sources), total))

    print("Timing")
    report(forced_rounds(1, ROUNDS) == [], "a source of degree 1 cannot reach 25")
    report(forced_rounds(2, ROUNDS) == [(1, 2)],
           "a source of degree 2 must call in rounds 1 and 2")
    report(forced_rounds(3, 2) == [(1, 2, 3)],
           "a degree-3 source with degree-3 neighbours must call in rounds 1, 2, 3")
    report([best_subtree(r, 2) for r in (1, 2, 3)]
           == [(13, [(2, 3)]), (7, [(3, 4)]), (4, [(4, 5)])],
           "those neighbours must call in rounds (2,3), (3,4), (4,5)")

    print("Lower bound arithmetic")
    report(not any(profiles_allowed(m) for m in range(39)),
           "no degree profile with 38 or fewer edges")
    at39 = profiles_allowed(39)
    report(profile(edges) in at39,
           "%d profiles at 39 edges, including this graph's (k,c,h,q) = %s"
           % (len(at39), profile(edges)))

    print("\n%s" % ("%d check(s) failed" % len(failures) if failures
                    else "All checks passed."))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
