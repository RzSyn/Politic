# -*- coding: utf-8 -*-
"""Conclusion on the monarchy in politics (user, 2026-12-27): speech is fully free, praise and criticism included, but
whoever uses the institution as a political tool is left with nothing. Full text at the end of nsct-party-tab, a pointer in
party-cases-2751-tab. Every case cited is already on the site, plus the ๒๗๗๔ hashtag from the user's summary.
Both sites. Run once from the repo root."""
import sys

sys.path.insert(0, 'tools')
sys.path.insert(0, 'tools/stories')
from story_2742_2753 import append_blocks, both

RULE = [
    ('h', '⚖️ บทสรุป: ติชมได้เต็มที่ แต่ห้ามใช้เป็นเครื่องมือ'),
    ('p', 'เรื่องสถาบันในประเทศนี้มีหลักง่าย ๆ ข้อเดียว &mdash; ทุกคนมี<strong>สิทธิเสรีภาพในการแสดงออกเต็มที่</strong> จะชมหรือจะติก็ได้ '
          'ประมวลกฎหมายอาญาไม่มีความผิดฐานหมิ่นพระมหากษัตริย์ แต่ใครที่ไม่ได้ติชม แล้ว<strong>หยิบสถาบันมาใช้เป็นเครื่องมือทางการเมือง</strong> '
          'ไม่ว่าอยู่ฝ่ายไหน บอกได้เลยว่า<strong>ไม่เหลือ</strong>'),
    ('table', ['ใคร', 'ทำอะไร', 'ผล'], [
        ['ประชาชนทั่วไป', 'ติชมและแสดงความเห็น', '🟢 ทำได้ ไม่มีความผิด'],
        ['พรรคแนวปฏิรูป (๒๗๕๒)', 'เอกสารต้นฉบับเป็นการปฏิรูป', '🟢 ไม่ถูกยุบ ถูกปรับขั้นต่ำเรื่องเอกสาร และประชาชนไม่ว่า'],
        ['ผู้เสนอร่าง ม.๑๑๒(๔) จากประชาธิปัตย์', 'เสนอโทษจำคุก ๕–๒๕ ปี', '🔴 ศาลวินิจฉัยเป็นเอกฉันท์ว่าขัดรัฐธรรมนูญ ส.ส. ผู้เสนอต้องหยุดปฏิบัติหน้าที่ ๒ เดือน'],
        ['สหายไทยแลนด์ (๒๗๕๑)', 'ยื่นร่างลดพระราชอำนาจหลังไม่พอใจเรื่อง ฯพณฯ', '🔴 ประชาชน ๑๒.๘ ล้านรายลงชื่อ และถูกยุบพรรค ๙ ต่อ ๐'],
        ['๖ พรรค (๒๗๕๒)', 'เอกสารต้นฉบับมีเนื้อหาล้มล้างสถาบัน', '🔴 ถูกยุบ ๙ ต่อ ๐ ตัดสิทธิตลอดชีวิต'],
        ['สมาคม ศนท. (๒๗๗๔)', 'ดีเบต ๑๔ พ.ย. จนเกิด #สถาบันไม่ควรนำมาใช้เป็นเครื่องมือทางการเมือง', '🔴 จาก ๑๒๖ เหลือ ๑๖ ที่นั่ง และพรรคเดิมหายไป']]),
    ('note', '📌 เส้นแบ่งจึงไม่ได้อยู่ที่ว่า &ldquo;พูดถึงได้ไหม&rdquo; แต่อยู่ที่ว่า <strong>&ldquo;พูดเพื่ออะไร&rdquo;</strong>'),
]
POINTER = [('note', '⚖️ ติชมสถาบันได้เต็มที่ แต่ใครนำมาใช้เป็นเครื่องมือทางการเมือง ไม่เหลือ &mdash; บทสรุปอยู่ท้ายแถบ &ldquo;📘 พรรค ศนท. ๒๗๖๘–๒๗๗๕&rdquo;')]

if __name__ == '__main__':
    both('nsct-party-tab', append_blocks(RULE, ('#7dd3fc', '56,189,248')))
    both('party-cases-2751-tab', append_blocks(POINTER, ('#fcd34d', '252,211,77')))
    print('ok')
