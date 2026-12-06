# GPT 이미지 작업 꾸러미(jobs.jsonl + refs/) 생성 — engine/gpt 폴더에서 python3 make_jobs.py
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import illus
from topics import T
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.makedirs('refs', exist_ok=True)
EXM = json.load(open(R + '/engine/expression_map.json'))
BASE = {'doc': 'doc_front', 'asst': 'asst_smile', 'fly': 'fly_point', 'robo': 'robo_smile', 'sia': 'sia_smile', 'moa': 'moa_smile', 'x1': 'x1_hint', 'x2': 'x2_hint', 'x3': 'x3_hint'}
for w, k in BASE.items():
    im = Image.open('%s/engine/sprites/%s/%s.webp' % (R, w, EXM[k]['key'])).convert('RGBA').resize((768, 768), Image.NEAREST)
    bg = Image.new('RGB', im.size, 'white'); bg.paste(im, (0, 0), im); bg.save('refs/%s_sprite.png' % w)
LOOK = {
 'doc': 'the Professor: an adult man in his forties, spiky black hair with a white streak at the front, rectangular glasses, white lab coat over a black vest and dark tie',
 'asst': 'Haru: a woman in her twenties, pink hair tied in two buns with a navy-blue streak in the middle of her bangs, long hair down the back, lavender hoodie',
 'fly': 'the Fruit-Fly Researcher: an anthropomorphic fruit fly scientist with big red compound eyes, a glossy dark-blue head, thin antennae, translucent wings and a white lab coat, adult-sized and friendly',
 'robo': 'Abacus-Bot: a boxy beige retro-computer robot with a green screen face showing simple pixel eyes, a small antenna, flexible gray hose arms, always carrying a wooden abacus',
 'sia': 'Sia: a woman in her twenties, long straight black hair, a black office dress with a white collar and a small gray ribbon tie',
 'moa': 'Moa: a woman in her twenties, long light-brown hair, a white frilled headband with a white ribbon above her left ear, camel cardigan over a white blouse',
 'x1': 'X1: a mysterious all-black shadow-silhouette person with a ponytail and a pink bow, only small pink cheeks visible',
 'x2': 'X2: a mysterious all-black shadow-silhouette person wearing a beret and round teal glasses that reflect light',
 'x3': 'X3: a mysterious all-black shadow-silhouette person in a cat-eared hood with two small golden toggles',
}
ACT = {'front': 'smiling with eyes closed and an open hand gesture', 'board': 'raising an index finger to explain', 'judge': 'winking with a thumbs-up', 'verdict': 'arms crossed with a firm look', 'think': 'thinking with a hand on the chin', 'magic': 'presenting with a flourish',
 'smile': 'smiling', 'firm': 'clenching a fist with determination', 'report': 'raising an index finger to present a number', 'spark': 'eyes sparkling with excitement', 'shock': 'looking shocked', 'sigh': 'sighing', 'proud': 'looking proud',
 'clip': 'writing on a clipboard', 'point': 'pointing at the board', 'arms': 'arms crossed confidently', 'coffee': 'holding a coffee mug', 'cry': 'teary-eyed in a comical way', 'type': 'typing on a laptop', 'magnify': 'peering through a magnifying glass',
 'coin': 'proudly shaking the abacus', 'chart': 'pointing at a rising bar chart', 'happy': 'happy with a big smile on its screen', 'meh': 'with a skeptical face on its screen', 'wow': 'with surprised wide eyes on its screen', 'blush': 'blushing pixels on its screen', 'calc': 'busily calculating on the abacus',
 'signal': 'winking with a thumbs-up', 'explain': 'explaining step by step with a raised finger', 'guide': 'guiding with an open palm', 'doze': 'dozing off', 'stop': 'raising a palm to say stop', 'angry': 'pouting',
 'tea': 'holding a teacup with both hands', 'cheer': 'cheering with a fist', 'plant': 'watering a small plant', 'ok': 'making an OK sign', 'sparkle': 'with sparkling eyes',
 'hint': 'peeking in curiously'}
BG = {'factory': 'a bright, clean Ulsan injection-molding factory floor with a conveyor belt carrying plastic parts, machines with indicator lamps and a pressure gauge',
 'office': 'a bright back-office room with desks, a monitor, a potted plant and a window showing an industrial city skyline',
 'class': 'a bright training classroom with desks, a wall clock and a whiteboard',
 'stage': 'a small presentation stage with a podium, warm spotlight and an audience seen from behind',
 'cafe': 'a cozy cafe counter with a chalk menu board and coffee cups',
 'studio': 'a creative studio with an easel, speakers and floating musical notes',
 'news': 'a morning briefing desk with stacks of newspapers and a globe',
 'night': 'an evening lab room with a moonlit window and warm desk lamps'}
def board(b):
    k, t, d = b
    if k in ('bars',): return 'a large board showing a simple bar chart with %d bars, the tallest bar in coral and the rest in teal' % len(d)
    if k == 'pareto': return 'a large board showing a Pareto chart: %d bars sorted from tall to short with a golden cumulative curve rising above them' % len(d)
    if k == 'line': return 'a large board showing a teal line chart' + (' with a sudden spike circled in red' if d[1] is not None else ' that wiggles but slowly trends upward')
    if k == 'flow': return 'a large board showing %d rounded boxes connected left to right by arrows, the last box highlighted in coral' % len(d)
    if k == 'list': return 'a big clipboard checklist with %d lines, mostly green check marks%s' % (len(d), ' and one red cross' if any(x.startswith('✗') for x in d) else '')
    if k == 'gauge': return 'a large semicircular gauge dial filled about %d%% in teal' % d
    if k == 'table': return 'a large board showing a small grid table with %d rows, one cell highlighted in coral' % len(d)
    if k == 'news': return 'a one-page news briefing sheet pinned on a board, with a headline area and three short bullet blocks drawn as lines'
    if k == 'chat': return 'a giant smartphone screen showing three chat bubbles going back and forth'
    if k == 'tokens': return 'a row of colorful word blocks like toy bricks being lined up one after another, the last block a question mark shape'
    if k == 'slides': return 'a row of %d presentation slide thumbnails on a big screen' % len(d)
    if k == 'cal': return 'a big wall calendar grid of %d days, the finished days filled in teal and today marked with a coral dot' % d[0]
    if k == 'music': return 'a big musical staff with bouncing notes'
    if k == 'poster': return 'an event poster on an easel in navy and coral with bold geometric shapes'
    if k == 'vs': return 'a board split into two contrasting panels, coral on the left and teal on the right, with a lightning-bolt divider'
    if k == 'clock': return 'a big round wall clock with a stopwatch'
    return 'a large whiteboard with simple diagrams'
SITE = {'manufacturing': ('mf', 'a manufacturing DX instructor training course in Ulsan'), 'management': ('mg', 'a back-office AI instructor training course'), 'common': ('cm', 'a generative-AI basics course')}
SAFE = ('All characters are adults (women in their twenties unless stated; the Professor is an adult man), adult proportions of about 7 heads tall, with adult cues (horizontally longer eyes, a defined nose). The robot, the fruit fly and the shadow-silhouette characters keep their non-human or silhouette designs.\n'
 'No nudity, no underwear, no see-through clothing, no emphasis on or size comparison of specific body parts.\nNo school uniforms or school clothing.\n'
 'Not resembling any real person or famous character; no text, letters, numbers or logos in the image.')
jobs = []
for w in BASE:
    jobs.append(dict(key='ref_%s_sheet' % w, size='1536x1024', refs=['refs/%s_sprite.png' % w], page='(설정 시트)', part='인물 설정 시트', alt='%s 설정 시트' % illus.NAMES[w],
      prompt='Character reference sheet, wide 16:9.\nStyle: soft, warm anime illustration with clean lines and gentle cel shading, bright pastel palette, humorous and friendly.\nRedesign the attached small pixel sprite as a full character at adult proportions, keeping its colors and signature features.\nCharacter: %s.\nShow three poses side by side: front view standing, three-quarter view, and a cheerful explaining pose. Plain white background.\n%s' % (LOOK[w], SAFE)))
for site, (pre, course) in SITE.items():
    D = {}; exec(open('%s/%s/src/illus.py' % (R, site), encoding='utf-8').read(), {'ILLUS': D, 'Sc': illus.Sc})
    for num in sorted(D):
        for k, sc in enumerate(D[num]):
            cast = [(c.split(':', 1)[0].split('.'), c.split(':', 1)[1]) for c in sc['cast']]
            people = '\n'.join('Person %d — %s, %s.' % (i + 1, LOOK[w], ACT.get(m, 'smiling')) for i, ((w, m), _) in enumerate(cast))
            names = ', '.join(illus.NAMES[w] for (w, m), _ in cast)
            jobs.append(dict(key='il_%s_%s_%d' % (pre, num, k), size='1536x1024', refs=['out:ref_%s_sheet' % w for (w, m), _ in cast],
              page='%s ch%s' % (site, num), part='쉬어 가는 그림 %d' % (k + 1), alt='%s — %s' % (sc['cap'], names),
              prompt=('Illustration, wide 16:9.\nStyle: soft, warm anime illustration with clean lines and gentle cel shading, bright pastel palette, light comedic mood, same character designs as the attached reference sheets.\n'
                      'Context: a lesson scene from %s about %s.\n'
                      'Layout: the characters stand in the lower left and lower right thirds, leaving the center for the board; keep faces clear of the board; leave a little empty space at the top.\n%s\n'
                      'Center: %s. The board uses only shapes, bars, lines, icons and colors — no writing.\nThe characters react to the board in a fun, lively way, as if talking to each other.\nBackground: %s, bright and uncluttered.\n%s') % (course, T[pre][num], people, board(sc['board']), BG[sc['bg']], SAFE)))
with open('jobs.jsonl', 'w', encoding='utf-8') as f:
    for j in jobs: f.write(json.dumps(j, ensure_ascii=False) + '\n')
print(len(jobs))
