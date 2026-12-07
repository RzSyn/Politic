# -*- coding: utf-8 -*-
"""Cabinet tab (2026-12-07, user): รัฐบาลช่อ keeps รัฐบาลภัทร's cabinet exactly, with ช่อ in the PM slot.

So the chor1 set is the phat1 set with: ช่อ as PM (she keeps การท่องเที่ยวและกีฬา and วัฒนธรรม, now "ควบ นายกรัฐมนตรี"),
ภัทร staying at กลาโหม and แรงงานฯ as a former PM (badge "อดีตนายกฯ คนที่ ๓๖"), former PMs in the cabinet ๗ -> ๘,
and ไทยรักษาชาติ in opposition. Replaces the "not recorded yet" box. Both sites. Run once from the repo root."""
import re
import sys

sys.path.insert(0, 'tools')
sys.path.insert(0, 'tools/stories')
import tab_blocks as tb
from story_2742_2753 import both, one

BADGE_OLD_PM = 'อดีตนายกฯ คนที่ ๓๖'


def make(phat):
    r = one(phat, '<div data-cab="phat1" hidden>', '<div data-cab="chor1">', 'attr')
    r = one(r, 'คณะรัฐมนตรีรัฐบาลภัทร &mdash; ก้าวไกล (ไทยรักษาชาติรับตำแหน่งรัฐมนตรีช่วยและผู้ช่วยในทุกกระทรวง)',
            'คณะรัฐมนตรีรัฐบาลช่อ &mdash; ก้าวไกลพรรคเดียว', 'title')
    r = one(r, 'ตามเอกสาร MOP ปี ๒๗๔๔ &mdash; ไทยรักษาชาติไม่ขอเก้าอี้รัฐมนตรีว่าการ แต่ได้ตำแหน่งรัฐมนตรีช่วยและผู้ช่วยที่มีอำนาจเท่ากันในทุกกระทรวง (ยังไม่ได้ระบุรายชื่อ)',
            'คณะรัฐมนตรีชุดเดียวกับรัฐบาลภัทรทุกตำแหน่ง เปลี่ยนเพียงนายกรัฐมนตรี &mdash; ไทยรักษาชาติเป็นฝ่ายค้าน', 'note')
    r = one(r, '>๗ ท่าน</div>', '>๘ ท่าน</div>', 'former PMs')
    # PM card
    r = one(r, 'src="images/pm36.jpg" alt="ธีรภัทร วัฒนากร"', 'src="images/pm37.jpg" alt="พรรณิการ์ วานิช"', 'pm img')
    pm = r.index('src="images/pm37.jpg"')
    p0 = r.rindex('<div style="background', 0, pm)
    p1 = tb.div_span(r, p0)
    pc = one(r[p0:p1], 'ธีรภัทร วัฒนากร (ภัทร)', 'พรรณิการ์ วานิช (ช่อ)', 'pm name')
    m = re.search(r'(line-height: ?1\.75;?">)(นายกรัฐมนตรีคนที่ ๓๖.*?)(</div>)', pc, re.S)
    pc = pc[:m.start(2)] + ('นายกรัฐมนตรีคนที่ ๓๗ ควบรัฐมนตรีว่าการกระทรวงการท่องเที่ยวและกีฬา และกระทรวงวัฒนธรรม &mdash; '
                            'รัฐบาลพรรคเดียวของก้าวไกล ๓๑๕ / ๕๐๐ ที่นั่ง หลังเลือกตั้ง ๒๙ พ.ย. ๒๗๖๒ &middot; ไทยรักษาชาติเป็นฝ่ายค้าน') + pc[m.end(2):]
    r = r[:p0] + pc + r[p1:]
    # ช่อ's two ministries
    r = one(r, '>ควบ วัฒนธรรม</span>', '>ควบ นายกรัฐมนตรี &middot; วัฒนธรรม</span>', 'chor tourism')
    r = one(r, '>ควบ การท่องเที่ยวและกีฬา</span>', '>ควบ นายกรัฐมนตรี &middot; การท่องเที่ยวและกีฬา</span>', 'chor culture')
    # ภัทร stays at กลาโหม and แรงงานฯ, now a former PM
    former = re.search(r'<span style="[^"]*background: #fde68a[^"]*">อดีตนายกฯ คนที่ [๐-๙]+</span>', r).group(0)
    former = re.sub(r'อดีตนายกฯ คนที่ [๐-๙]+', BADGE_OLD_PM, former)
    for old, new in (('ควบ นายกรัฐมนตรี &middot; แรงงานและสวัสดิการสังคม', 'ควบ แรงงานและสวัสดิการสังคม'),
                     ('ควบ นายกรัฐมนตรี &middot; กลาโหม', 'ควบ กลาโหม')):
        k = r.index('>' + old + '</span>')
        s0 = r.rindex('<span', 0, k)
        r = r[:s0] + former + r[s0:k] + '>' + new + '</span>' + r[k + len('>' + old + '</span>'):]
    assert r.count(BADGE_OLD_PM) == 2 and 'alt="ธีรภัทร วัฒนากร"' not in r     # his two minister cards stay; the PM card is ช่อ's
    assert 'ควบ นายกรัฐมนตรี &middot; แรงงาน' not in r and 'ไทยรักษาชาติรับตำแหน่ง' not in r
    return r


def cabinet(t, site):
    s0 = re.search(r'<div data-cab="phat1" hidden>', t).start()
    phat = t[s0:tb.div_span(t, s0)]
    c0 = re.search(r'<div data-cab="chor1">', t).start()
    c1 = tb.div_span(t, c0)
    assert 'ยังไม่ได้บันทึกรายชื่อ' in t[c0:c1]
    t = t[:c0] + make(phat) + t[c1:]
    return one(t, 'นำโดย <strong>พรรณิการ์ วานิช</strong> นายกรัฐมนตรีคนที่ ๓๗ &mdash; ยังไม่ได้บันทึกรายชื่อคณะรัฐมนตรีชุดนี้ &mdash; ',
               'นำโดย <strong>พรรณิการ์ วานิช</strong> นายกรัฐมนตรีคนที่ ๓๗ &mdash; คณะรัฐมนตรีชุดเดียวกับรัฐบาลภัทร เปลี่ยนเพียงนายกรัฐมนตรี &mdash; ', 'top note')


if __name__ == '__main__':
    both('cabinet-tab', cabinet)
    print('รัฐบาลช่อ: ภัทร cabinet with ช่อ as PM')
