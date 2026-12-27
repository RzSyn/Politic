# -*- coding: utf-8 -*-
"""2026-12-27 (user): the present year moves from ๒๗๖๗ to ๒๗๗๕ (end of ส.ค.), still ช่อ (PM 37).

dynasty ๕๔๓ ปี · reign ๓๗๔ ปี (crowned ๙ มิ.ย. ๒๔๐๑) · สัปปายะ ๓๙๕ ปี · มหาราช ๑๑๒ + ๓๗๔ = ๔๘๖ of ๕๔๓ = 89.5% -> ๙๐%.
Rama IX was born ๕ ธ.ค. ๒๓๗๐: ๔๐๔ พรรษา now, ๔๐๕ on ๕ ธ.ค. ๒๗๗๕. The ๒๗๖๒ sweep had added 10 instead of 9, so
๒๗๖๒ and ๒๗๖๗ said one year too many (๓๙๗/๓๙๘ instead of ๓๙๖/๓๙๗); this puts it right. Run once from the repo root."""
import io
import sys

sys.path.insert(0, 'tools')
import tab_blocks as tb


def rd(p): return io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8', newline='').write(s)


def one(s, a, b, tag=''):
    assert s.count(a) == 1, (tag, a[:60], s.count(a))
    return s.replace(a, b)


YEAR_TABS = ['chakri', 'maharaj', 'national-days', 'rama9', 'sappaya', 'siam-medicine']
TOKENS = [('๒๗๖๗', '๒๗๗๕'), ('๓๙๘ พรรษา', '๔๐๕ พรรษา'), ('๓๙๗ พรรษา', '๔๐๔ พรรษา'), ('๓๖๖ ปี', '๓๗๔ ปี'),
          ('๓๘๗ ปี', '๓๙๕ ปี'), ('๕๓๕ ปี', '๕๔๓ ปี'), ('flex: 366 1 0', 'flex: 374 1 0'), ('flex:366 1 0', 'flex:374 1 0'),
          ('๔๗๘ / ๕๔๓ ปี', '๔๘๖ / ๕๔๓ ปี'), ('๘๙% ของอายุราชวงศ์', '๙๐% ของอายุราชวงศ์')]
LEFT = ['๓๙๗ พรรษา', '๓๙๘ พรรษา', '๓๖๖ ปี', '๓๘๗ ปี', '๕๓๕ ปี', '๔๗๘', '๒๗๖๗', '๘๙%']


def sweep(s, tag):
    for a, b in TOKENS:
        s = s.replace(a, b)
    for x in LEFT:
        assert x not in s, (tag, x)
    return s


INDEX = [
    ('<div class="intro-year">๒๓๗๕ — ๒๗๖๗</div>', '<div class="intro-year">๒๓๗๕ — ๒๗๗๕</div>'),
    ('ปัจจุบัน พ.ศ. ๒๗๖๗</span>', 'ปัจจุบัน พ.ศ. ๒๗๗๕</span>'),
    ('<h2 class="h2">สยาม ณ พ.ศ. ๒๗๖๗</h2>', '<h2 class="h2">สยาม ณ พ.ศ. ๒๗๗๕</h2>'),
    ('<div class="big">๓๖๖<small>ปีแห่งการครองราชย์</small></div>', '<div class="big">๓๗๔<small>ปีแห่งการครองราชย์</small></div>'),
    ('พระชนมพรรษา ๓๙๗ พรรษา ด้วยวิทยาการแพทย์ไทย', 'พระชนมพรรษา ๔๐๔ พรรษา ด้วยวิทยาการแพทย์ไทย'),
    ('<div class="big">๓๑๕<small>ที่นั่งก้าวไกล</small></div>', '<div class="big">๓๙๙<small>ที่นั่งก้าวไกล</small></div>'),
    ('<div class="big">๓๘๗<small>ปี</small></div>', '<div class="big">๓๙๕<small>ปี</small></div>'),
    ('หลังเลือกตั้ง ๒๙ พ.ย. ๒๗๖๒ (ก้าวไกล ๓๑๕ ที่นั่ง) และเลือกตั้งกลางเทอม ๒๙ พ.ย. ๒๗๖๖ ที่ภาพรวมยังเหมือนเดิม</p>',
     'ชนะเลือกตั้งใหญ่ ๒๗๗๐ (๒๘๘ ที่นั่ง) และเลือกตั้งกลางเทอม ๑๘ พ.ย. ๒๗๗๔ (๓๙๙ ที่นั่ง)</p>'),
]


def row(yr, small, h, p, hot=False):
    return ('        <div class="tl-row %srv"><div class="yr">%s%s</div><div><h4>%s</h4><p>%s</p></div></div>'
            % ('hot ' if hot else '', yr, '<small>%s</small>' % small if small else '', h, p))


TL_OLD = ('        <div class="tl-row hot rv"><div class="yr">๒๗๖๗<small>ปัจจุบัน</small></div><div><h4>รัฐบาลช่อ ปีที่ ๕</h4>'
          '<p>สภาราบรื่น &mdash; รัฐธรรมนูญ ๑,๑๖๐ มาตรา ๓๘ หมวด ยังคงเป็นกติกาสูงสุดของแผ่นดิน</p></div></div>')
TL_NEW = '\n'.join([
    row('๒๗๖๘', '', 'ยุบพรรคร่วมพัฒนาแผ่นดิน', 'ทุจริตโควตาส่งออกยางพารา &mdash; เลือกตั้งซ่อม ๕๐ ที่นั่ง พรรคสมาคม ศนท. ชนะ ๔๘ ที่นั่ง'),
    row('๒๗๗๐', '', 'เลือกตั้งใหญ่', 'ก้าวไกล ๒๘๘ · สมาคม ศนท. ๑๒๖ &mdash; ก้าวไกลยังตั้งรัฐบาลพรรคเดียวได้'),
    row('๒๗๗๔', '๑๘ พ.ย.', 'เลือกตั้งกลางเทอม', 'ก้าวไกล ๓๙๙ ที่นั่ง &mdash; สมาคม ศนท. ลดจาก ๑๒๖ เหลือ ๑๖ หลังดีเบตของภวินท์'),
    row('๒๗๗๕', 'ปัจจุบัน', 'รัฐบาลช่อ ปีที่ ๑๓', 'สินนำพรรค ศนท. ใหม่ &middot; ก่อตั้งบริษัท ฟอร์เวิร์ด โซลูชั่นส์ (FS) &mdash; รัฐธรรมนูญ ๑,๑๖๐ มาตรา '
        '๓๘ หมวด ยังคงเป็นกติกาสูงสุดของแผ่นดิน', hot=True)])

if __name__ == '__main__':
    out = {}
    for t in YEAR_TABS:
        f = 'src/tabs/%s-tab.html' % t
        out[f] = sweep(rd(f), f)
    s = rd('index.html')
    for a, b in INDEX:
        s = one(s, a, b, 'index')
    out['index.html'] = one(s, TL_OLD, TL_NEW, 'timeline')
    f = 'website_constitution.html'
    s = rd(f)
    for t in YEAR_TABS:
        p0 = s.index('<div id="%s-tab"' % t)
        p1 = tb.div_span(s, p0)
        s = s[:p0] + sweep(s[p0:p1], 'old ' + t) + s[p1:]
    out[f] = s
    for f, s in out.items():
        wr(f, s)
    print('year moved to ๒๗๗๕')
