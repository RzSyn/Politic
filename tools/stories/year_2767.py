# -*- coding: utf-8 -*-
"""2026-12-07 (user): the present year moves from ๒๗๖๒ to ๒๗๖๗ (ม.ค. ๒๗๖๗), the fifth year of ช่อ (PM 37).

Canon arithmetic, same convention as before (year minus base year):
dynasty ๕๓๕ ปี · Rama IX ๓๙๗ พรรษา, ๓๙๘ on 5 Dec ๒๗๖๗ · reign ๓๖๖ ปี · สัปปายะ ๓๘๗ ปี ·
มหาราช ๑๑๒ + ๓๖๖ = ๔๗๘ of ๕๓๕ = 89.3% -> ๘๙% (unchanged). Same tabs as year_2762.py. Run once from the repo root."""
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
TOKENS = [('๒๗๖๒', '๒๗๖๗'), ('๓๙๓ พรรษา', '๓๙๘ พรรษา'), ('๓๙๒ พรรษา', '๓๙๗ พรรษา'), ('๓๖๑ ปี', '๓๖๖ ปี'),
          ('๓๘๒ ปี', '๓๘๗ ปี'), ('๕๓๐ ปี', '๕๓๕ ปี'), ('flex: 361 1 0', 'flex: 366 1 0'), ('flex:361 1 0', 'flex:366 1 0'),
          ('๔๗๓ / ๕๓๕ ปี', '๔๗๘ / ๕๓๕ ปี')]
LEFT = ['๓๙๒ พรรษา', '๓๙๓ พรรษา', '๓๖๑ ปี', '๓๘๒ ปี', '๕๓๐ ปี', '๔๗๓', '๒๗๖๒']


def sweep(s, tag):
    for a, b in TOKENS:
        s = s.replace(a, b)
    for x in LEFT:
        assert x not in s, (tag, x)
    return s


INDEX = [
    ('<div class="intro-year">๒๓๗๕ — ๒๗๖๒</div>', '<div class="intro-year">๒๓๗๕ — ๒๗๖๗</div>'),
    ('ปัจจุบัน พ.ศ. ๒๗๖๒</span>', 'ปัจจุบัน พ.ศ. ๒๗๖๗</span>'),
    ('<h2 class="h2">สยาม ณ พ.ศ. ๒๗๖๒</h2>', '<h2 class="h2">สยาม ณ พ.ศ. ๒๗๖๗</h2>'),
    ('<div class="big">๓๖๑<small>ปีแห่งการครองราชย์</small></div>', '<div class="big">๓๖๖<small>ปีแห่งการครองราชย์</small></div>'),
    ('พระชนมพรรษา ๓๙๒ พรรษา ด้วยวิทยาการแพทย์ไทย', 'พระชนมพรรษา ๓๙๗ พรรษา ด้วยวิทยาการแพทย์ไทย'),
    ('<h3>นายกรัฐมนตรีคนที่ ๓๖ · &ldquo;ภัทร&rdquo;</h3>', '<h3>นายกรัฐมนตรีคนที่ ๓๗ · &ldquo;ช่อ&rdquo;</h3>'),
    ('<div class="big">๑๘<small>ปีในตำแหน่ง</small></div>', '<div class="big">๓๑๕<small>ที่นั่งก้าวไกล</small></div>'),
    ('<div class="big">๓๘๒<small>ปี</small></div>', '<div class="big">๓๘๗<small>ปี</small></div>'),
]
GOV_P_START = '<p>ธีรภัทร วัฒนากร (พรรคก้าวไกล) · นายกรัฐมนตรีตั้งแต่ ๒๗๔๔'
GOV_P_NEW = ('<p>พรรณิการ์ วานิช (พรรคก้าวไกล) · นายกรัฐมนตรีหญิงคนที่ ๓ ตั้งแต่ ๗ ธ.ค. ๒๗๖๒ &mdash; รัฐบาลพรรคเดียว '
             'หลังเลือกตั้ง ๒๙ พ.ย. ๒๗๖๒ (ก้าวไกล ๓๑๕ ที่นั่ง) และเลือกตั้งกลางเทอม ๒๙ พ.ย. ๒๗๖๖ ที่ภาพรวมยังเหมือนเดิม</p>')
TL_OLD_HOT = '<div class="tl-row hot rv"><div class="yr">๒๗๖๒<small>ปัจจุบัน</small></div>'
TL_ADD = (
    '        <div class="tl-row rv"><div class="yr">๒๗๖๒<small>๗ ธ.ค.</small></div><div><h4>ช่อ นายกฯ คนที่ ๓๗</h4>'
    '<p>นายกรัฐมนตรีหญิงคนที่ ๓ &mdash; ก้าวไกลตั้งรัฐบาลพรรคเดียว ไทยรักษาชาติเป็นฝ่ายค้าน</p></div></div>\n'
    '        <div class="tl-row rv"><div class="yr">๒๗๖๖<small>๒๙ พ.ย.</small></div><div><h4>เลือกตั้งกลางเทอม</h4>'
    '<p>ภาพรวมเหมือนเดิม ก้าวไกลได้เขตเพิ่มหลายเขต &middot; ตรวจนับใหม่เขต ๒ กรุงเทพฯ ก้าวไกลครองเขตต่อเนื่อง ๒๐๙ ปี</p></div></div>\n'
    '        <div class="tl-row hot rv"><div class="yr">๒๗๖๗<small>ปัจจุบัน</small></div><div><h4>รัฐบาลช่อ ปีที่ ๕</h4>'
    '<p>สภาราบรื่น &mdash; รัฐธรรมนูญ ๑,๑๖๐ มาตรา ๓๘ หมวด ยังคงเป็นกติกาสูงสุดของแผ่นดิน</p></div></div>')

if __name__ == '__main__':
    for t in YEAR_TABS:
        f = 'src/tabs/%s-tab.html' % t
        wr(f, sweep(rd(f), f))
    s = rd('index.html')
    for a, b in INDEX:
        s = one(s, a, b, 'index')
    p0 = s.index(GOV_P_START)
    s = s[:p0] + GOV_P_NEW + s[s.index('</p>', p0) + 4:]
    s = one(s, TL_OLD_HOT, '<div class="tl-row rv"><div class="yr">๒๗๖๒</div>', 'tl hot')
    a = s.index('<div class="tl-row rv"><div class="yr">๒๗๖๒</div>')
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
    print('year moved to ๒๗๖๗')
