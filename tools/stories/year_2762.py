# -*- coding: utf-8 -*-
"""2026-11-30 (user): the present year moves from ๒๗๕๓ to ๒๗๖๒, the last year of ภัทร's 18 years
(two 8-year terms from ๒๗๔๔ plus 2 years carried over by the war).

Canon arithmetic (dynasty from ๒๒๓๒, Rama IX born 5 Dec ๒๓๗๐ and crowned 9 Jun ๒๔๐๑, สัปปายะ from ๒๓๘๐):
dynasty ๕๓๐ ปี · Rama IX ๓๙๒ พรรษา, ๓๙๓ on 5 Dec ๒๗๖๒ · reign ๓๖๑ ปี · สัปปายะ ๓๘๒ ปี ·
มหาราช ๑๑๒ + ๓๖๑ = ๔๗๓ of ๕๓๐ = 89.2% -> ๘๙% (unchanged).
Same tabs as year_2753.py. Run once from the repo root."""
import io
import sys

sys.path.insert(0, 'tools')
import tab_blocks as tb


def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='').write(s)


def one(s, a, b, tag):
    assert s.count(a) == 1, (tag, a[:60], s.count(a))
    return s.replace(a, b)


YEAR_TABS = ['chakri', 'maharaj', 'national-days', 'rama9', 'sappaya', 'siam-medicine']
TOKENS = [('๒๗๕๓', '๒๗๖๒'), ('๓๘๓ พรรษา', '๓๙๓ พรรษา'), ('๓๘๒ พรรษา', '๓๙๒ พรรษา'), ('๓๕๒ ปี', '๓๖๑ ปี'),
          ('๓๗๓ ปี', '๓๘๒ ปี'), ('๕๒๑ ปี', '๕๓๐ ปี'), ('flex: 352 1 0', 'flex: 361 1 0'), ('flex:352 1 0', 'flex:361 1 0'),
          ('๔๖๔ / ๕๓๐ ปี', '๔๗๓ / ๕๓๐ ปี')]
LEFT = ['๓๘๒ พรรษา', '๓๘๓ พรรษา', '๓๕๒ ปี', '๓๗๓ ปี', '๕๒๑ ปี', '๔๖๔', '๒๗๕๓']


def sweep(s, tag):
    for a, b in TOKENS:
        s = s.replace(a, b)
    for x in LEFT:
        assert x not in s, (tag, x)
    return s


INDEX = [
    ('<div class="intro-year">๒๓๗๕ — ๒๗๕๓</div>', '<div class="intro-year">๒๓๗๕ — ๒๗๖๒</div>'),
    ('ปัจจุบัน พ.ศ. ๒๗๕๓</span>', 'ปัจจุบัน พ.ศ. ๒๗๖๒</span>'),
    ('<h2 class="h2">สยาม ณ พ.ศ. ๒๗๕๓</h2>', '<h2 class="h2">สยาม ณ พ.ศ. ๒๗๖๒</h2>'),
    ('<div class="big">๓๕๒<small>ปีแห่งการครองราชย์</small></div>', '<div class="big">๓๖๑<small>ปีแห่งการครองราชย์</small></div>'),
    ('พระชนมพรรษา ๓๘๒ พรรษา ด้วยวิทยาการแพทย์ไทย', 'พระชนมพรรษา ๓๙๒ พรรษา ด้วยวิทยาการแพทย์ไทย'),
    ('<div class="big">๓๘๕<small>เสียงฝ่ายรัฐบาล</small></div>', '<div class="big">๑๘<small>ปีในตำแหน่ง</small></div>'),
    ('<div class="big">๓๗๓<small>ปี</small></div>', '<div class="big">๓๘๒<small>ปี</small></div>'),
]
GOV_P_START = '<p>ธีรภัทร วัฒนากร (พรรคก้าวไกล) · รัฐบาลภัทร'
GOV_P_NEW = ('<p>ธีรภัทร วัฒนากร (พรรคก้าวไกล) · นายกรัฐมนตรีตั้งแต่ ๒๗๔๔ สองวาระ วาระละ ๘ ปี และอีก ๒ ปีที่เลยมาเพราะสงคราม '
             '&mdash; ๑ เม.ย. ๒๗๖๒ ปลดกฎอัยการศึก และกำหนดเลือกตั้งทั่วไป ๒๙ พ.ย. ๒๗๖๒</p>')
TL_OLD_HOT = '<div class="tl-row hot rv"><div class="yr">๒๗๕๓<small>ปัจจุบัน</small></div>'
TL_ADD = (
    '        <div class="tl-row rv"><div class="yr">๒๗๕๖</div><div><h4>จอมพลคงฤทธิ์วางมือ</h4>'
    '<p>เม.ย. ยึดกองบัญชาการทหารบก ภัทรขอให้ชะลอการวางมือไว้ก่อน &middot; พ.ค. วางมือจริงหลังได้ผู้บัญชาการครบทั้ง ๓ เหล่า</p></div></div>\n'
    '        <div class="tl-row rv"><div class="yr">๒๗๕๙–๒๗๖๐</div><div><h4>ชนะสงครามกับสามประเทศฝั่งยุโรป</h4>'
    '<p>คว่ำบาตรเต็มรูปแบบครั้งแรก &middot; เชิญคงฤทธิ์กลับเป็นผู้บัญชาการชั่วคราว &middot; ปลาย ๒๗๖๐ ร่วมกับรัสเซียและสวีเดนเข้ายึดลาว</p></div></div>\n'
    '        <div class="tl-row hot rv"><div class="yr">๒๗๖๒<small>ปัจจุบัน</small></div><div><h4>ปิดวาระภัทร ๑๘ ปี</h4>'
    '<p>๑ เม.ย. ปลดกฎอัยการศึก &middot; เลือกตั้งทั่วไป ๒๙ พ.ย. ๒๗๖๒ &mdash; รัฐธรรมนูญ ๑,๑๖๐ มาตรา ๓๘ หมวด ยังคงเป็นกติกาสูงสุดของแผ่นดิน</p></div></div>')

if __name__ == '__main__':
    for t in YEAR_TABS:
        f = 'src/tabs/%s-tab.html' % t
        wr(f, sweep(rd(f), f))
    s = rd('index.html')
    for a, b in INDEX:
        s = one(s, a, b, 'index')
    p0 = s.index(GOV_P_START)
    s = s[:p0] + GOV_P_NEW + s[s.index('</p>', p0) + 4:]
    s = one(s, TL_OLD_HOT, '<div class="tl-row rv"><div class="yr">๒๗๕๓</div>', 'tl hot')
    a = s.index('<div class="tl-row rv"><div class="yr">๒๗๕๓</div>')
    e = s.index('</div></div>', a) + len('</div></div>')
    s = s[:e] + '\n' + TL_ADD + s[e:]
    wr('index.html', s)
    f = 'website_constitution.html'
    s = rd(f)
    for t in YEAR_TABS:
        p0 = s.index('<div id="%s-tab"' % t)
        p1 = tb.div_span(s, p0)
        s = s[:p0] + sweep(s[p0:p1], 'old ' + t) + s[p1:]
    wr(f, s)
    print('year moved to ๒๗๖๒')
