# -*- coding: utf-8 -*-
"""พรรค ศนท. card (user, 2026-12-28): the group's motto as its slogan and the group's own anthem as its song. The motto also
goes on the group's nsct-tab. The song box is copied from the ก้าวไกล card. Both sites. Run once from the repo root."""
import re
import sys

sys.path.insert(0, 'tools')
sys.path.insert(0, 'tools/stories')
import tab_blocks as tb
from story_2742_2753 import both, one
from story_2767_2775 import card_of

MOTTO = 'เรียนให้สนุกและมีความรู้ ก้าวสู่อนาคตที่ดี ประชาธิปไตยนี้ยั่งยืน'
LYRICS = 'ศูนย์กลางสหภาพนักเรียน นิสิต นักศึกษา<br>ร่วมรักษาประชาธิปไตยให้มั่นคง<br>ศนท. ก้าวไปด้วยใจซื่อตรง<br>เพื่อบ้านเมืองที่ทุกคนมีส่วนร่วม'


def parties(t, site):
    a, b = card_of(t, 'Move Forward Party (MFP)')
    mf = t[a:b]
    # slogan block, without the political analysis under it
    k = mf.index('สโลแกน: ')
    s0 = mf.rindex('<div', 0, k)
    slogan = mf[s0:tb.div_span(mf, s0)]
    slogan = slogan[:slogan.index('</em>') + 5] + '\n              </div>'
    slogan = re.sub(r'(<em[^>]*>).*?(</em>)', lambda m: m.group(1) + '"%s"' % MOTTO + m.group(2), slogan, flags=re.S)
    slogan = re.sub(r'(<strong style="color: ?)#[0-9a-f]{6}', r'\g<1>#38bdf8', slogan)
    # song box
    c = mf.index('<!-- กล่องเพลง')
    d = mf.index('<div', c)
    song = mf[c:tb.div_span(mf, d)]
    song = one(song, 'เพลง "ก้าวไกลก้าวหน้า"', 'เพลง "พลังแห่งนักเรียนนิสิตนักศึกษา" (เพลงเดียวกับกลุ่ม ศนท.)')
    assert song.count('audio/mfp_kaoklai.mp3') == 3
    song = song.replace('audio/mfp_kaoklai.mp3', 'audio/nsct_anthem.mp3')
    song, n = re.subn(r'(<div style="[^"]*font-style: ?italic;?">).*?(</div>)', lambda m: m.group(1) + LYRICS + m.group(2), song, flags=re.S)
    assert n == 1 and 'ก้าวไกล' not in slogan + song
    add = '\n              ' + slogan + '\n              ' + song
    assert tb.balanced(add)
    a, b = card_of(t, 'NSCT Party')
    card = t[a:b]
    assert 'สโลแกน' not in card
    p = card.index('ตั้งขึ้นใน ๒๗๗๕ โดยอดีต')
    e = card.index('</div>', p) + 6
    return t[:a] + card[:e] + add + card[e:] + t[b:]


def nsct(t, site):
    """A คำขวัญ row before เพลงประจำกลุ่ม: <dt>/<dd> on the new site, a flex row on the old one."""
    if site == 'new':
        return one(t, '<dt>เพลงประจำกลุ่ม</dt>', '<dt>คำขวัญ</dt><dd>&ldquo;%s&rdquo;</dd><dt>เพลงประจำกลุ่ม</dt>' % MOTTO)
    k = t.index('>เพลงประจำกลุ่ม</div>')
    a = t.rindex('<div', 0, t.rindex('<div', 0, k))
    row = t[a:tb.div_span(t, a)]
    new = one(row, 'เพลงประจำกลุ่ม', 'คำขวัญ')
    v = new.rindex('">', 0, new.index('NSCT Music')) + 2
    return t[:a] + new[:v] + '&ldquo;%s&rdquo;' % MOTTO + new[new.index('</div>', v):] + t[a:]


if __name__ == '__main__':
    both('parties-tab', parties)
    both('nsct-tab', nsct)
    print('ok')
