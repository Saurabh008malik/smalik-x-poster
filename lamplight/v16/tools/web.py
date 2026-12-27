"""World English Bible (public domain) verse extractor from open-bibles eng-web.usfx.xml.
passage('1KI', '18:36-39') -> text; Yahweh rendered 'the Lord'."""
import re
SRC = '/home/claude/w/open-bibles/eng-web.usfx.xml'
BOOK = {}
def load(code):
    t = open(SRC, encoding='utf-8').read()
    m = re.search(r'<book id="%s">(.*?)</book>' % code, t, re.S); b = m.group(1)
    b = re.sub(r'<f [^>]*>.*?</f>', '', b, flags=re.S); b = re.sub(r'<x [^>]*>.*?</x>', '', b, flags=re.S)
    b = re.sub(r'<w [^>]*>(.*?)</w>', r'\1', b, flags=re.S)
    b = re.sub(r'<(s|d|h|toc|id|ide)\b[^>]*>.*?</\1>', '', b, flags=re.S)
    vs = {}; c = 0; cur = None
    for tok in re.split(r'(<c id="\d+"\s*/>|<v id="\d+"\s*/>|<ve\s*/>)', b):
        m = re.match(r'<c id="(\d+)"', tok)
        if m: c = int(m.group(1)); cur = None; continue
        m = re.match(r'<v id="(\d+)"', tok)
        if m: cur = (c, int(m.group(1))); vs[cur] = ''; continue
        if tok.startswith('<ve'): cur = None; continue
        if cur: vs[cur] += tok
    for k, v in vs.items():
        v = re.sub(r'<[^>]+>', ' ', v); v = re.sub(r'\s+', ' ', v).strip()
        v = v.replace('the Lord Yahweh', 'the Lord God').replace('Lord Yahweh', 'Lord God')
        v = v.replace('Yahweh’s', 'the Lord’s').replace('Yahweh', 'the Lord')
        vs[k] = v
    return vs
def passage(code, ref):
    if code not in BOOK: BOOK[code] = load(code)
    VS = BOOK[code]
    a, b = ref.split('-') if '-' in ref else (ref, ref)
    c1, v1 = map(int, a.split(':'))
    c2, v2 = map(int, b.split(':')) if ':' in b else (c1, int(b))
    out = ' '.join(v for (c, n), v in sorted(VS.items()) if (c1, v1) <= (c, n) <= (c2, v2))
    assert out, (code, ref); return out
if __name__ == '__main__':
    import sys
    for r in sys.argv[2:]: print(r, '|', passage(sys.argv[1], r)); print()
