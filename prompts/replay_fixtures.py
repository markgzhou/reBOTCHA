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

def check_numbers_iter7():
    """Added iter #7 (claude-sonnet-5.5): ch09-11 back-fill, ch10 probe, ch19, ch20."""
    # ch09
    f = lambda d: (3*d + 1) % 7
    assert [f(d) for d in (4, 1, 6)] == [6, 4, 5] and [f(d) for d in (2, 5, 3)] == [0, 2, 3] and [f(0)]*3 == [1, 1, 1]
    code = lambda s, sh: ''.join(str({'A': 1, 'B': 2, 'C': 3}[c] + sh) for c in s)
    assert (code('CAB', 0), code('CAB', 1), code('ABC', 0)) == ('312', '423', '123')
    # ch10 EC-10-2 / 10-2b: both hypotheses fit the samples; ddddd cannot separate, eee can
    A = lambda s: s[0].upper(); B = lambda s: chr(ord('a') + len(s) - 2).upper()
    assert all(A(x) == B(x) == y for x, y in [('aa', 'A'), ('bbb', 'B'), ('cccc', 'C')])
    assert A('ddddd') == B('ddddd') == 'D' and (A('eee'), B('eee')) == ('E', 'B')
    # ch11
    for sg, sc, d in [((1, 1, 1, 1), 1, 'accept'), ((1, 0, 1, 1), F(3, 4), 'accept'), ((0, 1, 1, 0), F(9, 20), 'reject'), ((1, 1, 0, 0), F(13, 20), 'review')]:
        got = W['v']*sg[0] + W['f']*sg[1] + W['t']*sg[2] + W['s']*sg[3]
        assert got == sc and ('accept' if got >= F(3, 4) else 'review' if got >= F(1, 2) else 'reject') == d
    # ch19
    insts = [(p, a, b, c) for p in itertools.permutations([1, 2, 3, 4]) for a in (2, 3) for b in (2, 3) for c in (5, 7)]
    assert len(insts) == 192 and all(4 <= a*m + b <= 15 for _, a, b, _ in insts for m in range(1, 5))
    S = 192 * 4**3; assert S == 12288
    P = lambda q, S: 1 - (1 - 1/S)**q
    qmax = lambda e, S: next(q for q in itertools.count() if P(q + 1, S) > e)
    assert (qmax(.01, 64), qmax(.05, 64), qmax(.01, 192), qmax(.01, S), qmax(.05, S)) == (0, 3, 1, 123, 630)
    assert round(P(1000, S), 4) == 0.0782 and round(P(3, 64), 4) == 0.0461 and round(P(1, 192), 6) == 0.005208
    # ch20 RP-1
    def rp1(b1, b2, h1, h2):
        r1 = hit_aware(fx(*b1), h1)
        if r1 != 'review': return r1, 3
        r2 = base(fx(*b2)); sticky = h1 + h2 >= 1
        return ('reject' if r2 == 'reject' else 'accept' if r2 == 'accept' and not sticky else 'manual'), 6
    assert rp1((.8, .7, .6), (.9, .85, .8), 0, 0) == ('accept', 6)
    assert rp1((.8, .7, .6), (.3, .4, .7), 0, 0) == ('reject', 6)
    assert rp1((1, .8, .25), (1, .9, .85), 1, 0) == ('manual', 6)
    assert rp1((.7, .65, .45), (.8, .4, .7), 0, 0) == ('manual', 6)
    assert rp1((.85, .7, .8), (0, 0, 0), 0, 0) == ('accept', 3)
    for (a, r, j), exp in [((F('0.90'), F('0.08'), F('0.02')), (F('0.972'), F('0.0216'), F('0.0064'), F('3.24'))),
                           ((F('0.02'), F('0.18'), F('0.80')), (F('0.0236'), F('0.944'), F('0.0324'), F('3.54')))]:
        got = (a + r*a, j + r*j, r*r, 3 + 3*r); assert got == exp and sum(got[:3]) == 1
    assert (F('0.0216') + F('0.0064'), F('0.0236') - F('0.02'), (F('0.0236') - F('0.02'))/F('0.02')) == (F('0.028'), F('0.0036'), F('0.18'))

def check_case_index():
    txt = open('bot/experiment-cases.md', encoding='utf-8').read()
    idx = set(re.findall(r'^\| (EC-\d\d-\d+[a-z]?) \|', txt, re.M)); heads = set(re.findall(r'^## (EC-\d\d-\d+[a-z]?) ', txt, re.M))
    assert idx == heads, f'case index vs headings mismatch: {idx ^ heads}'
    pat = r'^## \d+\.\d+ .*?(EC-\d\d-\d+[a-z]?)'
    ids = {}
    for lang in ('en', 'cn'):
        ids[lang] = set()
        for f in os.listdir(lang):
            if f.endswith('.md'): ids[lang] |= set(re.findall(pat, open(f'{lang}/{f}', encoding='utf-8').read(), re.M))
    assert ids['en'] == ids['cn'], f"en/cn case id mismatch: {ids['en'] ^ ids['cn']}"
    assert ids['en'] <= idx, f"chapter cases missing from bot index: {ids['en'] - idx}"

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
    check_numbers(); check_numbers_iter7(); check_structure(); check_case_index(); print('ALL PASS')
