# -*- coding: utf-8 -*-
"""11곳 검색용 쇼룸 — 1번 비비드 b15b804606 (36,836) 기준 동기화 (36,838 → 36,836).

저장소 루트에서 실행. 삭제 2건(1030_8·1043_1) · ambiguous 10건 제거(3,609→3,599) ·
meta/deleted/ids/ambiguous 갱신 · 청크(c/n/t/pi) 정리 · s-clothes 정리 ·
build_light.py·build_nav_index.py 재실행 · 정적 /browse/ 카드(li)·JSON-LD 제거 · 건수 토큰 갱신 ·
/p/ 2쪽 제거·관련 목록 갱신 · p/_manifest 정리 · 사이트맵 URL 2개 제거.
보존: 세일 팝업, robots.txt, 사이트 고유 문구/제목/H1, /kakao/, 금지어 규칙.
ATELIER 09(sat)은 kakao/index.html </body> 앞에 방문자 집계 IIFE 한 블록 추가(나머지 바이트 보존).
"""
import os, re, json, zlib, base64, glob, subprocess, sys, shutil, copy, hashlib, html

SPEC = json.loads(zlib.decompress(base64.b64decode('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')).decode('utf-8'))
ROOT = os.getcwd()
D = os.path.join(ROOT, 'data')
KIND = SPEC['kind']
POOL = SPEC['pool']
DEL = SPEC['deleted']
DELSET = set(DEL)
TS = SPEC['ts']
log = []


def L(p):
    return json.load(open(p, encoding='utf-8'))


def is_pretty(path):
    with open(path, 'rb') as f:
        head = f.read(16)
    return head.startswith(b'{\n') or head.startswith(b'{\r\n')


def put_bytes(path, b):
    tmp = path + '.__tmp11'
    open(tmp, 'wb').write(b)
    os.replace(tmp, path)


def put_text(path, s):
    put_bytes(path, s.encode('utf-8'))


def dump_like(path, obj):
    if is_pretty(path):
        b = json.dumps(obj, ensure_ascii=False, indent=1).encode('utf-8')
    else:
        b = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    put_bytes(path, b)


def fix_jsonld(txt, dels):
    """JSON-LD 스크립트에서 삭제 상품 ItemList 항목 제거. (새 텍스트, 제거 수)"""
    removed = 0

    def repl(m):
        nonlocal removed
        t = m.group(1)
        d = json.loads(t)
        compact = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        default = json.dumps(d, ensure_ascii=False)
        stripped = t.strip()
        style = 'c' if stripped == compact else ('d' if stripped == default else 'c')
        lead = t[:len(t) - len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        cnt = 0

        def filt(lst):
            nonlocal cnt
            els = lst.get('itemListElement')
            if not isinstance(els, list):
                return
            keep = []
            for e in els:
                if isinstance(e, dict) and any('/p/%s/' % i in str(e.get('url', e.get('item', ''))) for i in dels):
                    cnt += 1
                    continue
                keep.append(e)
            if len(keep) != len(els):
                if keep and all(isinstance(e, dict) and 'position' in e for e in keep):
                    start = els[0].get('position', 1)
                    for k, e in enumerate(keep):
                        e['position'] = start + k
                if lst.get('numberOfItems') == len(els):
                    lst['numberOfItems'] = len(keep)
                lst['itemListElement'] = keep

        def walk(o):
            if isinstance(o, dict):
                if isinstance(o.get('itemListElement'), list):
                    filt(o)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(d)
        if cnt == 0:
            return m.group(0)
        removed += cnt
        out = json.dumps(d, ensure_ascii=False, separators=(',', ':')) if style == 'c' else json.dumps(d, ensure_ascii=False)
        return '<script type="application/ld+json">' + lead + out + trail + '</script>'

    new = re.sub(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', repl, txt, flags=re.S)
    return new, removed


def strip_div_cards(s, ids):
    """삭제 상품을 링크하는 <div class="card">...</div> 블록 제거 (중첩 div 깊이 계산)."""
    n = 0
    for i in ids:
        while True:
            k = s.find('/p/%s/' % i)
            if k < 0:
                break
            cstart = s.rfind('<div class="card">', 0, k)
            if cstart < 0:
                break
            pos = cstart + len('<div class="card">')
            depth = 1
            while depth > 0:
                nd = s.find('<div', pos)
                nc = s.find('</div>', pos)
                assert nc >= 0, i
                if nd >= 0 and nd < nc:
                    depth += 1
                    pos = nd + 4
                else:
                    depth -= 1
                    pos = nc + 6
            if ('/p/%s/' % i) not in s[cstart:pos]:
                break
            s = s[:cstart] + s[pos:]
            n += 1
    return s, n


def clean_page(s):
    s, n_ld = fix_jsonld(s, DEL)
    n_li = 0
    for i in DEL:
        pat = re.compile(r'<li\b[^>]*>(?:(?!</li>).)*?/p/%s/.*?</li>' % re.escape(i), re.S)
        s, k = pat.subn('', s)
        n_li += k
    s, n_card = strip_div_cards(s, DEL)
    return s, n_li, n_card, n_ld


def main():
    # ---------- 0) 사전 상태 ----------
    meta0 = L(os.path.join(D, 'meta.json'))
    assert meta0['total'] == 36838, meta0['total']
    dlp = os.path.join(D, 'deleted.json')
    dip = os.path.join(D, 'deleted-ids.json')
    amp = os.path.join(D, 'ambiguous.json')
    dl = L(dlp); di = L(dip); am = L(amp)
    assert len(dl['items']) == SPEC['ids_before'], len(dl['items'])
    assert di['count'] == SPEC['ids_before'] and len(di['ids']) == SPEC['ids_before']
    assert len(am['items']) == SPEC['amb_before'], len(am['items'])
    assert not ({x.get('i') for x in dl['items'] if x.get('i')} & DELSET)

    # ---------- 1) 삭제 대상 레코드 확보 ----------
    c_files = sorted(glob.glob(os.path.join(D, 'c', '*.json')))
    recs = {}
    for f in c_files:
        for it in L(f):
            if it['i'] in DELSET:
                assert it['i'] not in recs
                recs[it['i']] = it
    assert set(recs) == DELSET, sorted(recs)
    for i in DEL:
        assert str(recs[i].get('d')) == SPEC['del_d'][i], (i, recs[i].get('d'))
        assert recs[i].get('m'), i
        assert recs[i].get('n') == SPEC['del_n'][i], (i, recs[i].get('n'))

    # ---------- 2) deleted.json ----------
    new_items = []
    for x in SPEC['new_deleted']:
        y = copy.deepcopy(x)
        y['n'] = recs[y['i']]['n']
        new_items.append(y)
    dl['items'] = new_items + dl['items']
    dl['updated'] = TS
    dump_like(dlp, dl)
    log.append('deleted.json %d -> %d' % (SPEC['ids_before'], len(dl['items'])))

    # ---------- 3) deleted-ids.json ----------
    assert not (set(di['ids']) & set(SPEC['ids_head']))
    di['ids'] = list(SPEC['ids_head']) + di['ids']
    di['count'] = len(di['ids'])
    di['updated'] = TS
    dump_like(dip, di)
    log.append('deleted-ids %d -> %d' % (SPEC['ids_before'], di['count']))

    # ---------- 4) ambiguous.json ----------
    rm_ids = SPEC['amb_remove']
    got = [x.get('i') for x in am['items'] if x.get('i') in set(rm_ids)]
    assert sorted(got) == sorted(rm_ids), (len(got), got[:12])
    kept = [x for x in am['items'] if x.get('i') not in set(rm_ids)]
    assert len(am['items']) - len(kept) == len(rm_ids) == 10
    assert len(kept) == 3599, len(kept)
    assert hashlib.sha256(json.dumps(kept, ensure_ascii=False, sort_keys=True).encode()).hexdigest() == SPEC['amb_hash']
    am['items'] = kept
    am['updated'] = TS
    dump_like(amp, am)
    log.append('ambiguous %d -> %d' % (SPEC['amb_before'], len(kept)))

    # ---------- 5) c 청크: 삭제 2건 제거 ----------
    removed_c = 0
    for f in c_files:
        arr = L(f)
        base = os.path.basename(f)
        new = [it for it in arr if it['i'] not in DELSET]
        k = len(arr) - len(new)
        if k:
            assert k == 1 and (base == 'c-chanel-0.json' or base == 'c-hermes-0.json'), base
            removed_c += k
            dump_like(f, new)
    assert removed_c == 2, removed_c
    log.append('c: -2 (c-chanel-0 1030_8 / c-hermes-0 1043_1)')

    # ---------- 6) n 청크 ----------
    removed_n = 0
    for f in sorted(glob.glob(os.path.join(D, 'n', '*.json'))):
        arr = L(f)
        new = [x for x in arr if x['i'] not in DELSET]
        k = len(arr) - len(new)
        if k:
            assert os.path.basename(f) in ('clothes-0.json', 'all-13.json'), os.path.basename(f)
            removed_n += k
            dump_like(f, new)
    assert removed_n == 4, removed_n
    log.append('n -4 (clothes-0·all-13)')

    # ---------- 7) t 청크 ----------
    def tpath(slug):
        return os.path.join(D, 't', slug + '.json')

    tchan = L(tpath('c-chanel-0'))
    assert '1030_8' in tchan
    del tchan['1030_8']
    dump_like(tpath('c-chanel-0'), tchan)
    therm = L(tpath('c-hermes-0'))
    assert '1043_1' in therm
    del therm['1043_1']
    dump_like(tpath('c-hermes-0'), therm)
    log.append('t: c-chanel 1030_8 / c-hermes 1043_1 삭제')

    # ---------- 8) pi 청크 ----------
    removed_pi = 0
    for f in sorted(glob.glob(os.path.join(D, 'pi', '*.json'))):
        d = L(f)
        ch = False
        for i in DEL:
            if i in d:
                del d[i]
                removed_pi += 1
                ch = True
            ck = 'c' + SPEC['del_d'][i]
            if ck in d:
                del d[ck]
                removed_pi += 1
                ch = True
        if ch:
            dump_like(f, d)
    assert removed_pi == 4, removed_pi
    log.append('pi -4 (1030_8·1043_1·c505994·c505894)')

    # ---------- 9) s-clothes 정리 ----------
    s_cl = os.path.join(D, 's-clothes.json')
    rows = L(s_cl)
    new = []
    rm = 0
    for r in rows:
        if r and r[5] in DELSET:
            assert r[3] == SPEC['del_d'][r[5]], r
            rm += 1
            continue
        new.append(r)
    assert rm == 2, rm
    dump_like(s_cl, new)
    log.append('s-clothes -2 (%d rows)' % len(new))

    # ---------- 10) meta.json + build_light.py ----------
    mp = os.path.join(D, 'meta.json')
    m = L(mp)
    assert m['total'] == 36838
    m['total'] = SPEC['meta']['total']
    for g in m.get('groups') or []:
        exp = SPEC['meta_groups'].get(g['key'])
        if exp is not None:
            assert g['count'] == exp[0], (g['key'], g['count'], exp)
            g['count'] = exp[1]
    for c in m.get('categories') or []:
        exp = SPEC['meta_cats'].get(c['slug'])
        if exp is not None:
            assert c['count'] == exp[0], (c['slug'], c['count'], exp)
            c['count'] = exp[1]
    dump_like(mp, m)  # put_bytes로 새 inode → build_light가 덮어써도 hardlink 원본 보호

    r = subprocess.run([sys.executable, 'tools/build_light.py'], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-3000:]); print(r.stderr[-3000:])
        raise SystemExit(1)
    m = L(mp)
    assert m['total'] == 36836, m['total']
    assert m['light']['sub'] == SPEC['light_sub'], json.dumps(m['light']['sub'], ensure_ascii=False)
    season = m.get('season') or {}
    assert season.get('winter', {}).get('count') == SPEC['winter_expected'], (season, SPEC['winter_expected'])
    assert season.get('holiday', {}).get('count') == 24734, season
    assert season.get('week', {}).get('count', 0) > 0, season
    m['updated'] = SPEC['meta']['updated']
    m['light']['tag'] = SPEC['meta']['updated']
    m['season'] = {'week': {'count': 1749, 'cut': SPEC['season_cut']},
                   'winter': {'count': SPEC['winter_expected']}, 'holiday': {'count': 24734}}
    dump_like(mp, m)
    log.append('meta 36836 / light.sub 일치 / winter=%d' % SPEC['winter_expected'])

    # ---------- 11) build_nav_index.py ----------
    nxp = os.path.join(D, 'nx.json')
    navp = os.path.join(ROOT, 'tools', 'build_nav_index.py')
    if os.path.isfile(navp):
        put_bytes(nxp, open(nxp, 'rb').read())  # hardlink 원본 보호
        r = subprocess.run([sys.executable, 'tools/build_nav_index.py'], cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stdout[-2000:]); print(r.stderr[-2000:])
            raise SystemExit(1)
    else:
        import datetime

        def lengths(folder):
            out = {}
            for f in glob.glob(os.path.join(D, folder, '*.json')):
                mo = re.match(r'(.+)-(\d+)\.json$', os.path.basename(f))
                if not mo:
                    continue
                key, k = mo.group(1), int(mo.group(2))
                out.setdefault(key, []).append((k, len(L(f))))
            return {key: [n for _, n in sorted(v)] for key, v in out.items()}
        nx = {'updated': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
              'n': lengths('n'), 'c': lengths('c')}
        dump_like(nxp, nx)
        log.append('build_nav_index.py inline (missing in repo)')
    nx = L(nxp)
    assert hashlib.sha256(json.dumps(nx['n'], sort_keys=True).encode()).hexdigest() == SPEC['nx_hash_n']
    assert hashlib.sha256(json.dumps(nx['c'], sort_keys=True).encode()).hexdigest() == SPEC['nx_hash_c']
    nx['updated'] = SPEC['nx_updated']
    dump_like(nxp, nx)
    log.append('nx n rows=%d c rows=%d updated=%s' % (sum(sum(v) for v in nx['n'].values()), sum(sum(v) for v in nx['c'].values()), nx['updated']))

    # ---------- 12) 정적 페이지: 삭제 카드·문자열 제거 ----------
    html_all = []
    for dp, dn, fn in os.walk(ROOT):
        rel = os.path.relpath(dp, ROOT)
        parts = [] if rel == '.' else rel.split(os.sep)
        if parts and (parts[0] == 'p' or parts[0] == 'data' or parts[0].startswith('.')):
            dn[:] = []
            continue
        for f in fn:
            if f.endswith('.html'):
                html_all.append(os.path.join(dp, f))
    browse_files = [p for p in html_all if os.path.relpath(p, ROOT).startswith('browse' + os.sep)]
    t_li = t_card = t_ld = 0
    changed_pages = []
    for p in sorted(html_all):
        s = open(p, encoding='utf-8').read()
        if not any('/p/%s/' % i in s for i in DEL):
            continue
        s2, n_li, n_card, n_ld = clean_page(s)
        assert n_li + n_card + n_ld > 0, p
        assert not any('/p/%s/' % i in s2 for i in DEL), os.path.relpath(p, ROOT)
        put_text(p, s2)
        t_li += n_li; t_card += n_card; t_ld += n_ld
        changed_pages.append((os.path.relpath(p, ROOT), n_li, n_card, n_ld))
    log.append('static clean: pages=%d li=%d card=%d ld=%d' % (len(changed_pages), t_li, t_card, t_ld))
    ex = SPEC.get('expect')
    if ex:
        assert len(changed_pages) == ex['clean_pages'], (len(changed_pages), ex['clean_pages'], changed_pages)
        assert t_li == ex['clean_li'], (t_li, ex['clean_li'])
        assert t_card == ex['clean_card'], (t_card, ex['clean_card'])
        assert t_ld == ex['clean_ld'], (t_ld, ex['clean_ld'])

    # ---------- 13) 정적 건수 토큰 갱신 ----------
    rep = [tuple(x) for x in SPEC['tokens']]
    counts = {a: 0 for a, _ in rep}
    tok_files = glob.glob(os.path.join(ROOT, '*.html')) + browse_files
    for p in tok_files:
        s = open(p, encoding='utf-8').read()
        o = s
        for a, b in rep:
            c = s.count(a)
            if c:
                counts[a] += c
                s = s.replace(a, b)
        if s != o:
            put_text(p, s)
    log.append('token replace ' + json.dumps(counts, ensure_ascii=False))
    for a, _ in rep:
        assert counts[a] == SPEC['token_expect'][a], (a, counts[a], SPEC['token_expect'][a])
        assert counts[a] > 0, a
    for p in tok_files:
        s = open(p, encoding='utf-8').read()
        for a, _ in rep:
            assert a not in s, (os.path.relpath(p, ROOT), a)

    # ---------- 14) /p/ 관련 상품 목록 갱신 ----------
    items = {}
    for f in c_files:
        for it in L(f):
            items[it['i']] = it
    assert not (set(items) & DELSET)
    if KIND == 's2':
        blk = re.compile(r'(<h2>[^<]* 다른 상품</h2>\s*<ul>)(.*?)(</ul>)', re.S)
        item_re = re.compile(r'<li>.*?</li>', re.S)
    elif KIND == 's3':
        blk = re.compile(r'(<section class="related">.*?<div class="rgrid">)(.*?)(</div>)', re.S)
        item_re = re.compile(r'<a href="/p/[^"]+/">.*?</a>', re.S)
    elif KIND == 's12':
        blk = re.compile(r'(<section class="rel">.*?<div class="rgrid">)(.*?)(</div>)', re.S)
        item_re = re.compile(r'<a href="/p/[^"]+/">.*?</a>', re.S)
    else:
        blk = re.compile(r'(<ul class="rel">)(.*?)(</ul>)', re.S)
        item_re = re.compile(r'<li>.*?</li>', re.S)

    pools = {}
    for f in c_files:
        for it in L(f):
            key = it.get('b') if POOL == 'b' else (it.get('b'), it.get('g'))
            pools.setdefault(key, []).append(it['i'])

    def make_item(cid):
        ci = items[cid]
        n = ci['n']
        d = ci['d']
        if KIND == 's12':
            return '<a href="/p/%s/"><span>%s</span><em>REF. %s</em></a>' % (cid, html.escape(n), d)
        if KIND == 's3':
            return '<a href="/p/%s/"><span>%s</span><span>No.%s</span></a>' % (cid, html.escape(n), d)
        return '<li><a href="/p/%s/">%s <span>No.%s</span></a></li>' % (cid, html.escape(n), d)

    rel_fixed = 0
    rel_added = 0
    for pid in SPEC['p_fix_ids']:
        pp = os.path.join(ROOT, 'p', pid, 'index.html')
        assert os.path.isfile(pp), pid
        s = open(pp, encoding='utf-8').read()
        mo = blk.search(s)
        assert mo, pid
        inner = mo.group(2)
        lis = item_re.findall(inner)
        assert len(lis) == 6, (pid, len(lis))
        joined = ''.join(lis)
        if inner == joined:
            sep = ''
        elif inner == '\n'.join(lis):
            sep = '\n'
        else:
            raise AssertionError((pid, repr(inner[:120])))
        keep = [l for l in lis if not any('/p/%s/' % i in l for i in DEL)]
        refs = [i for i in DEL if any('/p/%s/' % i in l for l in lis)]
        assert refs, pid
        need = 6 - len(keep)
        self_it = items.get(pid)
        assert self_it is not None, pid
        key = self_it.get('b') if POOL == 'b' else (self_it.get('b'), self_it.get('g'))
        pool = pools.get(key)
        assert pool and pid in pool, (pid, key)
        idx = pool.index(pid)
        order = []
        for k in range(1, len(pool)):
            if idx + k < len(pool):
                order.append(pool[idx + k])
            if idx - k >= 0:
                order.append(pool[idx - k])
        taken = set(re.findall(r'/p/([^/]+)/', '\n'.join(keep)))
        taken.add(pid)
        added = []
        for cid in order:
            if len(added) >= need:
                break
            if cid in taken or cid in DELSET:
                continue
            ci = items.get(cid)
            if ci is None or not ci.get('m'):
                continue
            if not os.path.isfile(os.path.join(ROOT, 'p', cid, 'index.html')):
                continue
            if KIND == 'creme':
                tmpl = keep[0] if keep else lis[0]
                li = tmpl
                img = ci['m'][0] + '?imageView2/2/w/800/format/jpg'
                li = re.sub(r'href="/p/[^/]+/"', 'href="/p/%s/"' % cid, li, count=1)
                li = re.sub(r'src="[^"]*"', 'src="%s"' % html.escape(img, quote=True), li, count=1)
                li = re.sub(r'alt="[^"]*"', 'alt="%s"' % html.escape('%s %s 상품 사진' % (ci['n'], ci.get('b', '')), quote=True), li, count=1)
                li = re.sub(r'<span class="rn">[^<]*</span>', '<span class="rn">%s</span>' % html.escape(ci['n']), li, count=1)
                added.append(li)
            else:
                added.append(make_item(cid))
            taken.add(cid)
        assert len(added) == need, (pid, need)
        newinner = sep.join(keep + added)
        s = s[:mo.start(2)] + newinner + s[mo.end(2):]
        assert not any('/p/%s/' % i in s for i in DEL), pid
        assert len(item_re.findall(blk.search(s).group(2))) == 6, pid
        put_text(pp, s)
        rel_fixed += 1
        rel_added += need
    assert rel_fixed == len(SPEC['p_fix_ids']), (rel_fixed, len(SPEC['p_fix_ids']))
    log.append('p rel fixed %d pages (+%d items)' % (rel_fixed, rel_added))

    # ---------- 15) /p/ 삭제 2쪽 제거 ----------
    for i in DEL:
        dd = os.path.join(ROOT, 'p', i)
        assert os.path.isdir(dd), dd
        shutil.rmtree(dd)
    pdirs = [x for x in os.scandir(os.path.join(ROOT, 'p')) if x.is_dir()]
    assert len(pdirs) == SPEC['pdirs_after'], (len(pdirs), SPEC['pdirs_after'])
    manp = os.path.join(ROOT, 'p', '_manifest.json')
    if os.path.isfile(manp):
        man = L(manp)
        rm = [i for i in DEL if i in man]
        for i in rm:
            del man[i]
        if rm:
            dump_like(manp, man)
        log.append('p/_manifest -%d (len %d)' % (len(rm), len(man)))
        assert len(rm) == SPEC['manifest_rm'], (len(rm), SPEC['manifest_rm'])
    log.append('p dirs %d' % len(pdirs))

    # ---------- 16) 사이트맵 URL 2개 제거 ----------
    sm_removed = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'sitemap-*.xml'))):
        s = open(f, encoding='utf-8').read()
        o = s
        for i in DEL:
            pat = re.compile(r'[ \t]*<url><loc>[^<]*/p/%s/</loc>.*?</url>\r?\n?' % re.escape(i))
            s, n = pat.subn('', s)
            sm_removed += n
        if s != o:
            put_text(f, s)
    assert sm_removed == 2, sm_removed
    tot_locs = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'sitemap-*.xml'))):
        s = open(f, encoding='utf-8').read()
        assert not any('/p/%s/' % i in s for i in DEL), f
        tot_locs += s.count('<loc>')
    assert tot_locs == SPEC['sitemap_after'], (tot_locs, SPEC['sitemap_after'])
    log.append('sitemap -2 urls (locs=%d)' % tot_locs)

    # ---------- 17) ATELIER 09 kakao/index.html 추적 스크립트 ----------
    if SPEC.get('kakao'):
        kp = os.path.join(ROOT, 'kakao', 'index.html')
        raw = open(kp, 'rb').read()
        assert hashlib.sha256(raw).hexdigest() == SPEC['kakao_sha_before'], 'kakao pre hash'
        ks = raw.decode('utf-8')
        assert ks.count('</body>') == 1
        block = SPEC['kakao_block']
        assert '6vivid-stat-k91x' in block and 'ig_hayun933' in block
        assert 'window.__VIVID_STAT' not in block
        ins = ks.replace('</body>', block + '\n</body>')
        assert ins.count(block) == 1
        put_text(kp, ins)
        assert hashlib.sha256(open(kp, 'rb').read()).hexdigest() == SPEC['kakao_sha_after']
        log.append('kakao/index.html tracking IIFE inserted (+%d bytes)' % (len(ins.encode()) - len(raw)))

    # ---------- 18) 최종 검증 ----------
    for i in DEL:
        assert not os.path.exists(os.path.join(ROOT, 'p', i))
    bad = []
    for p in html_all:
        s = open(p, encoding='utf-8').read()
        if any('/p/%s/' % i in s for i in DEL):
            bad.append(os.path.relpath(p, ROOT))
    assert not bad, bad[:10]
    m = L(mp)
    assert m['total'] == 36836 and m['light']['tag'] == m['updated'] == SPEC['meta']['updated']
    assert len(L(amp)['items']) == 3599
    for k in SPEC['p_fix_ids']:
        s = open(os.path.join(ROOT, 'p', k, 'index.html'), encoding='utf-8').read()
        assert not any('/p/%s/' % i in s for i in DEL), k
    bh = open(os.path.join(ROOT, 'browse', 'index.html'), encoding='utf-8').read()
    assert '36,836' in bh and '36,838' not in bh, 'browse/index'
    gh = open(os.path.join(ROOT, 'browse', 'g', 'bag', 'index.html'), encoding='utf-8').read()
    assert '15,242' in gh and '"numberOfItems":15242' in gh, 'bag hub'
    ch = open(os.path.join(ROOT, 'browse', 'g', 'clothes', 'index.html'), encoding='utf-8').read()
    assert '5,689' in ch and '5,691' not in ch, 'clothes hub'
    hh = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    assert '1월 9일' in hh and '10%' in hh, 'sale popup'
    print('\n'.join('  - ' + x for x in log))
    print('APPLY OK site=%s total=36836 p=%d' % (SPEC['site'], len(pdirs)))


if __name__ == '__main__':
    main()
