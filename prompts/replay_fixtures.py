#!/usr/bin/env python3
"""Scripted audit helper (added iter #6, claude-sonnet-5.5). Stdlib only.
Recomputes numeric fixtures from the chapters and checks bilingual structure / relative links.
Usage: python3 prompts/replay_fixtures.py   (run from repo root; exit code 0 = all PASS)
Extend this file when a new chapter adds a fixture; never weaken an existing assertion."""
import itertools, os, re, sys
from fractions import Fraction as F

W = dict(v=F(40, 100), f=F(25, 100), t=F(20, 100), s=F(15, 100))

def tsig(t, T1=2, T2=10):
    t = F(str(t)); return F(1) if t <= T1 else F(0) if t >= T2 else 1 - (t - T1) / (T2 - T1)

def score(v, f, t, s): return W['v']*v + W['f']*f + W['t']*tsig(t) + W['s']*s

def base(sc, acc=F(3, 4), rej=F(1, 2)):
    s = sorted(sc); med = s[1]
    if med < rej or sum(x < rej for x in sc) >= 2: return 'reject'
    if med >= acc and sum(x < acc for x in sc) <= 1: return 'accept'
    return 'review'

def counts_only(sc, acc=F(3, 4), rej=F(1, 2)):
    if sum(x < rej for x in sc) >= 2: return 'reject'
    if sum(x >= acc for x in sc) >= 2: return 'accept'
    return 'review'

def hit_aware(sc, hits):
    b = base(sc); return 'review' if b == 'accept' and hits >= 1 else b

def fx(*xs): return tuple(F(str(x)) for x in xs)

def check_numbers():
    # ch13 RBCP
    def rbcp(s):
        d = []
        for ch in s:
            x = 3*{'A': 1, 'B': 2, 'C': 3, 'D': 4}[ch] + 2; d += [x // 4, x % 4]
        return ''.join(map(str, d)) + '-' + str(sum(d) % 5)
    assert rbcp('BCA') == '202311-4' and rbcp('CAD') == '231132-2'
    # ch16 honeypot
    v = [2*{'A': 1, 'B': 2, 'C': 3}[c] + 1 for c in 'BAC']; a = ''.join(map(str, v))
    assert a == '537' and sum(map(int, a)) % 10 == 5
    assert score(1, 1, 1.5, 1) == 1 and score(0, 0, 6, 1) == F(1, 4)
    assert score(1, 0, 45, 1) == F(11, 20) and score(1, 1, 45, 1) == F(4, 5)
    # ch14 time signal
    for t, e in [(1.5, 1), (2.0, 1), (4.0, .75), (6.0, .5), (10.0, 0), (30.0, 0)]: assert tsig(t) == F(str(e))
    # ch15 + equivalence
    for sc, e in [((.85, .70, .80), 'accept'), ((.40, .30, .20), 'reject'), ((.70, .65, .45), 'review'), ((.80, .40, .70), 'review')]:
        assert base(fx(*sc)) == e
    grid = [F(i, 20) for i in range(21)]
    assert all(base(c) == counts_only(c) for c in itertools.product(grid, repeat=3))
    # ch17 sweep and costs
    M = [1.00, .80, .75, .65, .60]; N = [.80, .75, .65, .45, .60]
    for th, fa, fr in [(.80, 1, 3), (.75, 2, 2), (.65, 3, 1)]:
        th = F(str(th))
        assert sum(F(str(x)) >= th for x in N) == fa and sum(F(str(x)) < th for x in M) == fr
    # ch18
    cases = {'V1': ((1, .8, .25), 1, 'accept', 'review'), 'V2': ((1, .85, .8), 0, 'accept', 'accept'),
             'V3': ((.25, .25, .9), 2, 'reject', 'reject'), 'V4': ((.6, .95, .9), 1, 'accept', 'review'),
             'V5': ((.95, .9, .3), 0, 'accept', 'accept')}
    for k, (sc, h, b, ha) in cases.items():
        assert base(fx(*sc)) == b and hit_aware(fx(*sc), h) == ha, k
    assert W['f'] + W['t'] + W['s'] == F(3, 5) and W['t'] + W['s'] == F(7, 20)
    assert F(1, 101) < F(1, 100) and F(100, 101) > F(99, 100)

def check_structure():
    root = '.'
    en = sorted(f for f in os.listdir('en') if f.endswith('.md')); cn = sorted(f for f in os.listdir('cn') if f.endswith('.md'))
    assert en == cn, f'en/cn file mismatch: {set(en) ^ set(cn)}'
    bad = []
    for d in ['.', 'en', 'cn', 'bot', 'prompts']:
        for f in os.listdir(d):
            if not f.endswith('.md'): continue
            p = os.path.join(d, f); txt = open(p, encoding='utf-8').read()
            for link in re.findall(r'\]\(([^)#\s]+\.md)(?:#[^)]*)?\)', txt):
                if link.startswith('http'): continue
                if not os.path.exists(os.path.normpath(os.path.join(d, link))): bad.append((p, link))
    assert not bad, f'broken links: {bad}'
    for lang, other in [('en', 'cn'), ('cn', 'en')]:  # bilingual cross-links point to the mirror file
        for f in en:
            txt = open(f'{lang}/{f}', encoding='utf-8').read()
            assert f'../{other}/{f}' in txt, f'{lang}/{f} lacks link to {other} mirror'

if __name__ == '__main__':
    check_numbers(); check_structure(); print('ALL PASS')
