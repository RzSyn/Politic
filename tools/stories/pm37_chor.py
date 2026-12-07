# -*- coding: utf-8 -*-
"""PM 37: พรรณิการ์ วานิช (ช่อ), ก้าวไกล, ๗ ธ.ค. ๒๗๖๒ – ปัจจุบัน (user's summary, 2026-12-07).

ก้าวไกล chose her as candidate over ต๋อม by 3 votes (นิวตรอน was nominated and passed); election ๒๙ พ.ย. ๒๗๖๒
ก้าวไกล ๓๑๕ (a figure the other chat computed; the user can adjust it); first sitting ๗ ธ.ค. ๒๗๖๒, speaker from
ก้าวไกล, ไทยรักษาชาติ went into opposition, single-party government; the third woman PM (after ศิริกัญญา and รักชนก).
No cabinet line-up yet: the cabinet tab gets a "not recorded" box, no invented names. ภัทร's term ends ๒๗๖๒.
Portrait: images/cab/pannika2.jpg. Both sites. Run once from the repo root."""
import re
import sys

from PIL import Image, ImageFilter

sys.path.insert(0, 'tools')
sys.path.insert(0, 'tools/stories')
import tab_blocks as tb
from story_2742_2753 import both, one, rd, wr, OLD

JS = ("var w=this.closest('[data-cabs]');w.querySelectorAll('[data-cab]').forEach(function(e){e.hidden=e.getAttribute('data-cab')!=='%s'});"
      "w.querySelectorAll('.cab-btn').forEach(function(b){b.setAttribute('aria-pressed',b===this?'true':'false')},this)")


def images():
    src = Image.open('images/cab/pannika2.jpg').convert('RGB')
    for out, (W, H), blur in (('images/pm37.jpg', (800, 1000), None), ('images/hall/p37.jpg', (360, 460), 'images/hall/p37b.jpg')):
        sc = max(W / src.width, H / src.height)
        im = src.resize((round(src.width * sc), round(src.height * sc)), Image.LANCZOS)
        x, y = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((x, y, x + W, y + H))
        im.save(out, quality=92)
        if blur:
            im.filter(ImageFilter.GaussianBlur(7)).save(blur, quality=85)


# ---------------------------------------------------------------- roster
DESC = ('นายกรัฐมนตรีคนที่ ๓๗ (พรรณิการ์ วานิช / พรรคก้าวไกล) (พ.ศ. ๒๗๖๒-ปัจจุบัน) | นายกรัฐมนตรีหญิงคนที่ ๓ และสำเร็จเหมือนคนแรก | '
        'ก้าวไกลเลือกเป็นแคนดิเดตนายกฯ ชนะต๋อมในการลงมติภายในเพียง ๓ คะแนน (นิวตรอนถูกเสนอชื่อแต่ขอผ่านก่อน) | '
        'เลือกตั้ง ๒๙ พ.ย. ๒๗๖๒ ก้าวไกล ๓๑๕ ที่นั่ง &mdash; ๗ ธ.ค. ๒๗๖๒ สภาเลือกประธานสภาจากก้าวไกลและเลือกช่อเป็นนายกฯ '
        'ไทยรักษาชาติถอยเป็นฝ่ายค้าน ก้าวไกลจึงตั้งรัฐบาลพรรคเดียว | ๒๗๖๓–๒๗๖๖ สภาราบรื่น ร่างกฎหมายผ่านเร็ว | '
        'เลือกตั้งกลางเทอม ๒๙ พ.ย. ๒๗๖๖ ภาพรวมเหมือนเดิม ก้าวไกลได้เขตเพิ่มหลายเขต')


def roster(t, site):
    rows = list(re.finditer(r'<tr class="pm-row".*?</tr>', t, re.S))
    phat = rows[-1].group(0)
    assert 'images/pm36.jpg' in phat
    row = re.sub(r'>\s*๓๖\s*</td>', '>๓๗</td>', phat, count=1)
    row = row.replace('images/pm36.jpg', 'images/pm37.jpg').replace('alt="ธีรภัทร วัฒนากร"', 'alt="พรรณิการ์ วานิช"')
    row = row.replace('<strong>ธีรภัทร วัฒนากร (ภัทร)</strong>', '<strong>พรรณิการ์ วานิช (ช่อ)</strong>').replace('Teerapat Wattanakorn', 'Pannika Wanich')
    row = row.replace('๒๗๔๔-ปัจจุบัน', '๒๗๖๒-ปัจจุบัน')
    a = row.index('>', row.rindex('<td')) + 1
    row = row[:a] + DESC + row[row.rindex('</td>'):]
    assert 'ธีรภัทร' not in row and 'พรรณิการ์' in row
    t = t[:rows[-1].start()] + phat.replace('๒๗๔๔-ปัจจุบัน', '๒๗๔๔-๒๗๖๒') + '\n\n' + row + t[rows[-1].end():]
    return one(t, 'ทำเนียบนายกรัฐมนตรีทั้ง ๓๖ คน', 'ทำเนียบนายกรัฐมนตรีทั้ง ๓๗ คน', 'count')


def parties(t, site):
    t = one(t, 'นายกรัฐมนตรีคนปัจจุบัน: ธีรภัทร วัฒนากร (นายกฯ คนที่ ๓๖ · พรรคก้าวไกล)',
            'นายกรัฐมนตรีคนปัจจุบัน: พรรณิการ์ วานิช (นายกฯ คนที่ ๓๗ · พรรคก้าวไกล)', 'parties now')
    return t.replace('และธีรภัทร (ภัทร) นายกฯ คนที่ ๓๖ (พ.ศ. ๒๗๔๔-ปัจจุบัน)',
                     'ธีรภัทร (ภัทร) นายกฯ คนที่ ๓๖ (พ.ศ. ๒๗๔๔-๒๗๖๒) และพรรณิการ์ (ช่อ) นายกฯ คนที่ ๓๗ (พ.ศ. ๒๗๖๒-ปัจจุบัน)')


# ---------------------------------------------------------------- party card (cloned from Rome's, as for ภัทร)
def card_with(t, img):
    i = t.index('src="%s"' % img)
    for m in reversed(list(re.finditer(r'<div\b', t[:i]))):
        e = tb.div_span(t, m.start())
        if e > i and 'นายกรัฐมนตรีคนที่ ๓' in t[m.start():e] and 'สถิติผลเลือกตั้ง' in t[m.start():e]:
            return m.start(), e
    raise ValueError(img)


def bullets(c):
    k = c.index('นายกรัฐมนตรีคนที่ ๓')
    first = c.index('<div>• ', k)
    box = c.rindex('<div', 0, first)
    return first, c.rindex('</div>', 0, tb.div_span(c, box))


ITEMS = [
    '🗳️ แคนดิเดตนายกฯ:</strong> ก้าวไกลเลือกช่อ ผลลงมติภายในสูสีกับต๋อมเพียง ๓ คะแนน &mdash; นิวตรอนถูกเสนอชื่อด้วยแต่ขอผ่านก่อน',
    '🗳️ เลือกตั้ง ๒๙ พ.ย. ๒๗๖๒:</strong> ก้าวไกลได้ ๓๑๕ ที่นั่ง &mdash; กระแสแรงเกือบเท่ายุคพิธาแต่ไม่เท่า',
    '🏛️ ๗ ธ.ค. ๒๗๖๒:</strong> ประชุมสภานัดแรก เลือกประธานสภาจากก้าวไกล แล้วเลือกช่อเป็นนายกรัฐมนตรี ไทยรักษาชาติถอยเป็นฝ่ายค้าน '
    'ก้าวไกลจึงตั้งรัฐบาลพรรคเดียว &mdash; นายกรัฐมนตรีหญิงคนที่ ๓ และสำเร็จเหมือนคนแรก',
    '🎉 ๒๗๖๓–๒๗๖๖:</strong> สภาร่าเริง ฝ่ายค้านไม่มีอะไรวิจารณ์ จัดงานร่วมกันทั้งสภา ร่างกฎหมายผ่านเร็ว ร่างที่ตกก็ส่งกลับไปแก้ '
    'และ ส.ส. ไปกินชาบูด้วยกันหลังประชุม &middot; ทบทวนศาลทหารเดียวและกองบัญชาการร่วมเสร็จ และเลือกคงไว้ตามคำแนะนำของจอมพลคงฤทธิ์',
    '🗳️ เลือกตั้งกลางเทอม ๒๙ พ.ย. ๒๗๖๖:</strong> ภาพรวมเหมือนเดิม ก้าวไกลได้เขตเพิ่มหลายเขต &middot; '
    'ตรวจนับใหม่เขต ๒ กรุงเทพฯ ทำให้ก้าวไกลครองเขตนี้ต่อเนื่อง ๒๐๙ ปี',
]


def chor_card(rome):
    c = rome.replace('images/pm35.jpg', 'images/pm37.jpg').replace('alt="รังสิมันต์ โรม"', 'alt="พรรณิการ์ วานิช"')
    j = c.index('สถิติผลเลือกตั้ง')
    t0 = c.rindex('<div', 0, j)
    box = t0 if '<h5>' in c[t0:j] else c.rindex('<div', 0, t0)
    box_end = tb.div_span(c, box)
    head_end = c.index('<!-- Term 1 -->', box)
    t1 = head_end + len('<!-- Term 1 -->')
    entry = c[c.index('<div', t1):tb.div_span(c, c.index('<div', t1))]
    entry_open = entry[:entry.index('>') + 1]
    title = re.search(r'<h5>[^<]*</h5>|<div[^>]*>[^<]*รัฐบาลชุดที่ ๑[^<]*</div>', entry).group(0)
    big = re.search(r'<div style="[^"]*font-size: ?24px[^"]*">[\d,]+</div>', entry).group(0)
    row_i = entry.index('ส.ส. ในสภา')
    row = entry[entry.rindex('<div', 0, row_i):tb.div_span(entry, entry.rindex('<div', 0, row_i))]
    row = re.sub(r'ส\.ส\. ในสภา \(\d+/500\):', 'ส.ส. ในสภา (315/500):', row)
    row = re.sub(r'>\d+\.\d%<', '>63.0%<', row)
    term = (entry_open + re.sub(r'รัฐบาลชุดที่ ๑ \(พ\.ศ\. ๒๗๓๑\)', 'รัฐบาลชุดที่ ๑ (พ.ศ. ๒๗๖๒)', title) +
            re.sub(r'>[\d,]+<', '>315 ที่นั่ง<', big) + row +
            '<div style="font-size: 11px; opacity: .8; margin-top: 6px; line-height: 1.5">รัฐบาลพรรคเดียว &mdash; ไทยรักษาชาติเป็นฝ่ายค้าน</div></div>')
    head = c[box:head_end].replace('สถิติผลเลือกตั้ง ๓ ครั้ง', 'สถิติผลเลือกตั้ง (ที่นั่ง)')
    foot = re.search(r'<div style="[^"]*">จัดตั้งรัฐบาลสถาปนานายกฯ คนที่ ๓๕ \(รังสิมันต์ โรม\)</div>', c).group(0)
    foot = foot.replace('คนที่ ๓๕ (รังสิมันต์ โรม)', 'คนที่ ๓๗ (พรรณิการ์ วานิช)')
    c = c[:box] + head + term + foot + '</div>' + c[box_end:]
    c = c.replace('นายกรัฐมนตรีคนที่ ๓๕: รังสิมันต์ โรม', 'นายกรัฐมนตรีคนที่ ๓๗: พรรณิการ์ วานิช (ช่อ)')
    c = c.replace('ขั้วส้มแดง · พ.ศ. ๒๗๓๑ – ๒๗๔๔', 'รัฐบาลพรรคเดียว · พ.ศ. ๒๗๖๒ – ปัจจุบัน').replace('⚪ อดีตนายกรัฐมนตรี', '🟢 นายกรัฐมนตรีคนปัจจุบัน')
    first, close = bullets(c)
    item = c[first:tb.div_span(c, first)]
    tmpl = re.sub(r'<strong>.*</div>$', '<strong>{}</div>', item, flags=re.S)
    c = c[:first] + '\n'.join(tmpl.format(x) for x in ITEMS) + '\n' + c[close:]
    assert 'รังสิมันต์' not in c and 'ปัจจุบัน' in c
    return c


def party(t, site):
    a, e = card_with(t, 'images/pm36.jpg')
    phat = t[a:e]
    phat2 = one(phat, '🟢 นายกรัฐมนตรีคนปัจจุบัน', '⚪ อดีตนายกรัฐมนตรี', 'phat badge')
    phat2 = one(phat2, 'พ.ศ. ๒๗๔๔ – ปัจจุบัน', 'พ.ศ. ๒๗๔๔ – ๒๗๖๒', 'phat years')
    ra, re_ = card_with(t, 'images/pm35.jpg')
    chor = chor_card(t[ra:re_])
    t = t[:a] + phat2 + '\n<div style="height: 22px"></div>\n' + chor + t[e:]
    return t.replace('จดหมายเหตุผลงานนายกรัฐมนตรีทั้ง ๙ ท่าน', 'จดหมายเหตุผลงานนายกรัฐมนตรีทั้ง ๑๐ ท่าน')


# ---------------------------------------------------------------- cabinet tab
HEAD_OLD = 'รัฐบาลปัจจุบัน ธีรภัทร วัฒนากร (ภัทร) นายกรัฐมนตรีคนที่ ๓๖ &middot; พรรคก้าวไกล &middot; พ.ศ. ๒๗๔๔ &ndash; ปัจจุบัน'
HEAD_NEW = 'รัฐบาลปัจจุบัน พรรณิการ์ วานิช (ช่อ) นายกรัฐมนตรีคนที่ ๓๗ &middot; พรรคก้าวไกล &middot; พ.ศ. ๒๗๖๒ &ndash; ปัจจุบัน'
NOTE_NEW = ('🆕 <strong>รัฐบาลชุดปัจจุบัน</strong> คือรัฐบาลช่อ &mdash; รัฐบาลพรรคเดียวของก้าวไกล (๓๑๕ ที่นั่ง) หลังเลือกตั้ง ๒๙ พ.ย. ๒๗๖๒ '
            'นำโดย <strong>พรรณิการ์ วานิช</strong> นายกรัฐมนตรีคนที่ ๓๗ &mdash; ยังไม่ได้บันทึกรายชื่อคณะรัฐมนตรีชุดนี้ &mdash; '
            'รัฐบาลภัทร (๒๗๔๔&ndash;๒๗๖๒) รัฐบาลรังสิมันต์ ๑&ndash;๓ และรัฐบาลก่อนหน้ายังเก็บไว้ครบ &mdash; เลือกดูคณะรัฐมนตรีแต่ละรัฐบาลได้จากปุ่มด้านล่าง')
CHOR_SET = ('<div data-cab="chor1"><div style="background: var(--nw-surface-2, rgba(15,18,25,0.6)); border: 1px dashed rgba(251,146,60,0.5); '
            'border-radius: 12px; min-height: 220px; display: flex; align-items: center; justify-content: center; padding: 24px; text-align: center">'
            '<div style="font-size: 13.5px; color: var(--nw-text-2, var(--text-muted)); line-height: 1.9">คณะรัฐมนตรีรัฐบาลช่อ<br>'
            'ยังไม่ได้บันทึกรายชื่อ &mdash; รัฐบาลพรรคเดียวของก้าวไกล นายกรัฐมนตรี พรรณิการ์ วานิช (ช่อ)</div></div></div>')


def cabinet(t, site):
    t = one(t, HEAD_OLD, HEAD_NEW, 'head')
    n0 = t.index('🆕 <strong')
    strong = t[n0 + 2:t.index('>', n0) + 1]
    t = t[:n0] + NOTE_NEW.replace('<strong>รัฐบาลชุดปัจจุบัน', strong + 'รัฐบาลชุดปัจจุบัน', 1) + t[t.index('</', t.index('ยังเก็บไว้ครบ', n0)):]
    t = one(t, '<div data-cab="phat1">', CHOR_SET + '<div data-cab="phat1" hidden>', 'sets')
    t = one(t, '<button type="button" class="cab-btn" aria-pressed="true" onclick="%s">🟠 รัฐบาลภัทร · ๒๗๔๔&ndash;ปัจจุบัน</button>' % (JS % 'phat1'),
            ('<button type="button" class="cab-btn" aria-pressed="true" onclick="%s">🟠 รัฐบาลช่อ · ๒๗๖๒&ndash;ปัจจุบัน</button>' % (JS % 'chor1')) +
            ('<button type="button" class="cab-btn" aria-pressed="false" onclick="%s">🟠 รัฐบาลภัทร · ๒๗๔๔&ndash;๒๗๖๒</button>' % (JS % 'phat1')), 'buttons')
    return t


if __name__ == '__main__':
    images()
    both('pms-tab', roster)
    both('portrait-hall-tab', lambda t, s: one(t, 'ทั้ง ๓๖ คน &mdash;', 'ทั้ง ๓๗ คน &mdash;', 'hall count'))
    for f in ('src/hub.json', OLD, 'src/tabs/pms-tab.html'):
        wr(f, one(rd(f), 'ทำเนียบนายกรัฐมนตรี (๓๖ ท่าน)', 'ทำเนียบนายกรัฐมนตรี (๓๗ ท่าน)', f))
    hd = rd('js/hall-data.js')
    wr('js/hall-data.js', one(hd, "['ธีรภัทร วัฒนากร', '๒๗๔๔ – ปัจจุบัน']",
                              "['ธีรภัทร วัฒนากร', '๒๗๔๔ – ๒๗๖๒'],\n    ['พรรณิการ์ วานิช', '๒๗๖๒ – ปัจจุบัน']", 'hall'))
    for f in ('index.html', OLD, 'tools/site_template.html'):
        wr(f, one(rd(f), 'hall-data.js?v=2753', 'hall-data.js?v=2767', f))
    both('parties-tab', parties)
    both('orange-party-tab', party)
    both('cabinet-tab', cabinet)
    print('PM 37 added')
