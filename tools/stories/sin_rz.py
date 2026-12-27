# -*- coding: utf-8 -*-
"""สิน, the new RZ and head of the new ศนท. party, is สายสิญจน์ พณิชไพโรจน์ (สิญจน์ / สิน) of figures-tab, maker of SIN ARCHIVE
(user, 2026-12-28). Full name in the party texts, new role on his card. He now heads another party, so his ก้าวไกล
membership becomes past. Both sites. Run once from the repo root."""
import sys

sys.path.insert(0, 'tools')
sys.path.insert(0, 'tools/stories')
import tab_blocks as tb
from story_2742_2753 import both, one, rd, wr

FULL = 'สายสิญจน์ พณิชไพโรจน์ (สิน)'
STAGE = ('หลังพรรคสมาคม ศนท. แพ้เลือกตั้งกลางเทอม ๒๗๗๔ และกลุ่ม ศนท. ปลดภวินท์จากตำแหน่ง RZ กลุ่มได้เชิญสินมารับตำแหน่งแทน '
         'เขาปรากฏตัวในฐานะ <strong>RZ คนใหม่</strong>ใน เม.ย. ๒๗๗๕ และเป็นหัวหน้า<strong>พรรคศูนย์กลางสหภาพนักเรียนนิสิตนักศึกษาแห่งประเทศไทย</strong> '
         'ซึ่งเปิดสมุดงานใน พ.ค. ๒๗๗๕ &mdash; เมื่อเข้าสู่การเมืองเขาออกจาก 1HD เพราะ ม.๗๐๐ ห้ามผู้ดำรงตำแหน่งทางการเมืองเป็นเจ้าของหรือถือหุ้นสื่อ &mdash; ก้าวไกลรู้ว่าเขากับ ดร.ธนานนท์ (9arm) รู้เรื่องลับของ GOC เพราะทั้งคู่ทำงานกับรัฐบาล '
         'แต่สาธารณชน สื่อ และพรรคอื่นไม่รู้ (ดูแถบ &ldquo;📘 พรรค ศนท. ๒๗๖๘–๒๗๗๕&rdquo;)')


def figures(t, site):
    a = t.index('<div class="tri-layout"', t.index('<!-- สายสิญจน์ พณิชไพโรจน์ -->'))
    b = tb.div_span(t, a)
    c = t[a:b]
    c = one(c, 'พนักงานฝ่ายกราฟฟิกแห่ง 1HD, ผู้สร้างช่อง SIN ARCHIVE', 'RZ คนปัจจุบันของกลุ่ม ศนท. และหัวหน้าพรรค ศนท. (๒๗๗๕), ผู้สร้างช่อง SIN ARCHIVE')
    c = one(c, '</strong> พนักงานฝ่ายกราฟฟิกเด็กใหม่ไฟแรงแห่ง 1HD / ผู้ก่อตั้งช่อง SIN ARCHIVE / สมาชิกพรรคก้าวไกล (ไม่ได้เป็น สส.)',
            '</strong> RZ ของกลุ่ม ศนท. และหัวหน้าพรรค ศนท. (๒๗๗๕) / ผู้ก่อตั้งช่อง SIN ARCHIVE / อดีตพนักงานฝ่ายกราฟฟิกแห่ง 1HD / อดีตสมาชิกพรรคก้าวไกล (ไม่ได้เป็น สส.)')
    k = c.index('<div class="tri-bio">') + len('<div class="tri-bio">')
    end = tb.div_span(c, c.index('<div class="tri-bio">')) - len('</div>')
    c = c[:end].rstrip() + ('\n            <div class="tri-stage">\n              <div class="tri-stage-title">📘 RZ คนใหม่ และหัวหน้าพรรค ศนท. (๒๗๗๕)</div>\n'
                            '              <p class="tri-stage-text">%s</p>\n            </div>\n          ' % STAGE) + c[end:]
    assert k < end and tb.balanced(c)
    return t[:a] + c + t[b:]


P1 = ('RZ คนใหม่ และหัวหน้าพรรคใหม่ ๒๗๗๕', 'สายสิญจน์ พณิชไพโรจน์ &middot; RZ คนใหม่ และหัวหน้าพรรคใหม่ ๒๗๗๕')
P2 = ('แล้วเชิญ<strong>สิน</strong>มารับตำแหน่ง', 'แล้วเชิญ<strong>%s</strong> ผู้สร้างช่อง SIN ARCHIVE มารับตำแหน่ง' % FULL)
P3 = ('🔗 จุดกำเนิดของกลุ่มและการชุมนุม ๒๗๓๗', '🔗 ประวัติของสินอยู่ในแถบวีรชน &middot; จุดกำเนิดของกลุ่มและการชุมนุม ๒๗๓๗')


def party(t, site=None):
    for a, b in (P1, P2, P3):
        t = one(t, a, b, 'party')
    return t


if __name__ == '__main__':
    both('figures-tab', figures)
    both('nsct-party-tab', party)
    both('parties-tab', lambda t, s: one(t, 'สิน (RZ คนปัจจุบันของกลุ่ม ศนท.)', FULL + ' &mdash; RZ คนปัจจุบันของกลุ่ม ศนท.'))
    both('nsct-tab', lambda t, s: one(t, 'เชิญสินมารับตำแหน่ง', 'เชิญ%s มารับตำแหน่ง' % FULL))
    f = 'tools/stories/story_2767_2775.py'
    wr(f, party(rd(f)).replace("'สิน (RZ คนปัจจุบันของกลุ่ม ศนท.)'", "'%s &mdash; RZ คนปัจจุบันของกลุ่ม ศนท.'" % FULL).replace('เชิญสินมารับตำแหน่ง', 'เชิญ%s มารับตำแหน่ง' % FULL))
    print('ok')
