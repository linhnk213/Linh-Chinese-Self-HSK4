#!/usr/bin/env python3
"""Tạo dict/000.json … dict/255.json từ CVDICT.u8 (https://github.com/ph0ngp/CVDICT).
Chạy:  python3 dict/build.py đường-dẫn/CVDICT.u8
Mỗi file: {"từ giản thể": [["pinyin", ["nghĩa", …]], …]}; file số = mã Unicode chữ đầu % 256."""
import json, os, re, sys

MARK = {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}

def syl(s):
    s = s.lower().replace('u:', 'ü')
    m = re.fullmatch(r'([a-zü]+)([1-5])', s)
    if not m: return s
    b, t = m[1], int(m[2])
    if b == 'r' and t == 5: return 'r'
    if t == 5: return b
    for v in ('a', 'e', 'ou'):
        if v in b: i = b.index(v); break
    else:
        vs = [k for k, c in enumerate(b) if c in 'iouü']
        if not vs: return b          # m, ng, hm…
        i = vs[-1]
    return b[:i] + MARK[b[i]][t - 1] + b[i + 1:]

def pinyin(p):
    out = ''
    for s in p.split():
        x = syl(s)
        if x in (',', '·'): out += ', ' if x == ',' else ' '; continue
        if out and out[-1] != ' ' and x[0] in 'aāáǎàeēéěèoōóǒò': out += '’'
        out += x
    return out

def clean(d):
    d = re.sub(r'([^\s|/\[\]();,，]+)\|([^\s|/\[\]();,，]+)', r'\2', d)   # phồn|giản → giản
    d = re.sub(r'\[([^\[\]]*[1-5])\]', lambda m: ' (' + pinyin(m[1]) + ')', d)
    d = re.sub(r'^LT:', 'lượng từ: ', d)
    return re.sub(r'\s+', ' ', d.replace(',', ', ') if d.startswith('lượng từ') else d).strip()

def main(src):
    words = {}
    for l in open(src, encoding='utf-8'):
        m = re.match(r'(\S+) (\S+) \[([^\]]*)\] /(.*)/\s*$', l)
        if not m or not re.match(r'[一-鿿]', m[2]): continue
        defs = [clean(d) for d in m[4].split('/') if d.strip()]
        rank = 2 if all('biến thể' in d for d in defs) else 1 if m[3][:1].isupper() else 0
        words.setdefault(m[2], []).append((rank, pinyin(m[3]), defs))
    shards = [{} for _ in range(256)]
    for w, es in words.items():
        es.sort(key=lambda e: e[0])
        if es[0][0] < 2: es = [e for e in es if e[0] < 2]
        by = {}
        for _, p, d in es:
            by.setdefault(p, []).extend(x for x in d if x not in by.get(p, []))
        shards[ord(w[0]) % 256][w] = [[p, d] for p, d in by.items()]
    here = os.path.dirname(os.path.abspath(__file__))
    for i, s in enumerate(shards):
        with open(os.path.join(here, f'{i:03d}.json'), 'w', encoding='utf-8') as f:
            json.dump(s, f, ensure_ascii=False, separators=(',', ':'))
    print(len(words), 'từ')

main(sys.argv[1])
