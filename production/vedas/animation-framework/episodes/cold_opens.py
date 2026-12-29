"""Cold open, cliffhanger and the storyteller's last words for the Vedas episodes written before those rules
(Kunal, 2026-12-19: "always give a good cliffhanger before intro drops in"; a heart-to-heart line to end on).
  python3 episodes/cold_opens.py            puts them into episodes/<id>.json (safe to run again)
Every place and prop here is one the episode already has. TITLES are the fun titles (docs/fun-titles.md)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
L = lambda x, s=0.95, e='smile', **k: {'x': x, 's': s, 'expr': e, **k}
n = lambda say, mood, **k: {'who': 'narr', 'say': say, 'mood': mood, **k}
w = lambda who, say, mood, **k: {'who': who, 'say': say, 'mood': mood, **k}
TITLES = {'s5e02': ('The Fish That Grew', 'Who Let a Fish in the Bathtub?'),
          's5e04': ('Graduation Day', 'Uh-Oh! Baby Has to Give a Speech')}
# id: (cold open shots, the last one is the cliffhanger; the last words)
OPEN = {
    's5e01': ([('s5e01_ashram', 'mystic', {}, [
                  n('Long, long ago, a teacher shouted at his very best student. Give back everything I taught you!', 'mystery', sfx='gong'),
                  n('So the boy opened his mouth. And out fell every single lesson. Plop. All over the ground.', 'tease', sfx='boing', pause=0.6)]),
               ('s5e01_partridges', 'mystic', {}, [
                  n('And then came a funny little sound. Peck. Peck. Peck.', 'whisper', pause=0.4),
                  w('baby', 'Are those birds eating the homework?!', 'shocked', sfx='sting', pause=1.0)])],
              "And you, little one? If your way is different from your friend's way, that's all right. There's room for both."),
    's5e02': ([('s5e02_bath', 'fun', {}, [
                  n('One evening, Ma went in to wash her hair. And somebody was already in the bathtub.', 'mystery', pause=0.4),
                  n('Somebody with fins.', 'whisper', sfx='sting', pause=0.8)]),
               ('bedroom', 'fun', {'baby': L(0.5, 1.1, 'shock')}, [
                  w('baby', 'But he was this small on Monday!', 'whine', sfx='boing'),
                  n("And he was still growing. Where do you put a fish who just won't stop?", 'mystery', pause=1.0)])],
              "Is there somebody small near you, little one? Be kind to them today. They'll remember."),
    's5e03': ([('s5e03_lobby', 'fun', {'tublu': L(0.3, 0.85, 'grin')}, [
                  n('On a table in the lobby stood three big trays of sweets. And one little sign. Take some.', 'warm'),
                  w('tublu', 'This is some.', 'sure', sfx='pop'),
                  n('It was eleven.', 'tease', sfx='boing', pause=0.8)]),
               ('s5e03_lobby_empty', 'mystic', {}, [
                  w('twins', "Oh. There's none left.", 'small', pause=0.4),
                  n('Have you ever come last, when everything was gone? So had somebody else. And tonight was Diwali.', 'warm', pause=1.0)])],
              'And little one, when something lovely comes to you, enjoy it. And then see whose face you can light up with it.'),
    's5e04': ([('s5e04_hall', 'fun', {}, [
                  n('The whole school was waiting. The microphone was on. And Baby had a piece of paper with nothing on it.', 'mystery', sfx='sting', pause=0.6)]),
               ('rooftop_eve', 'mystic', {'baby': L(0.5, 1.1, 'scared')}, [
                  w('baby', 'What do I even say?', 'small', pause=0.4),
                  n('She did not know it yet, but somebody had already written her speech. More than two thousand years ago.', 'whisper', sfx='twinkle', pause=1.0)])],
              "Who taught you something good, little one? Tell them tonight. They'll keep it for a long, long time."),
    's5e05': ([('s5e05_sickroom', 'mystic', {'baby': L(0.29, 0.92, 'sad'), 'ma': L(0.73, 0.95, 'smile')}, [
                  n('Baby was hot, and sad, and very, very bored. Then Ma came in, with a tower of five steel boxes.', 'warm', sfx='pop'),
                  w('ma', 'This tiffin is you.', 'tease'),
                  w('baby', "I'm a... lunch box?", 'curious', sfx='boing', set={'baby': {'expr': 'confused'}}, pause=0.6)]),
               ('s5e05_tiffin5', 'mystic', {}, [
                  n('Box one had soup in it. But the last box, the very last one, was empty. Or was it?', 'whisper', sfx='twinkle', pause=1.0)])],
              "And little one, on a day when you feel like nothing, let somebody hug you. You're all still in there."),
}


def put(i):
    p = f'{HERE}/{i}.json'
    s = open(p, encoding='utf-8').read()
    d = json.loads(s)
    shots = [x for x in d['shots'] if not x.get('cold')]
    new, heart = OPEN[i]
    cold = [{'bg': b, 'music': m, 'cam': [[1.0, 0.5, 0.5], [1.05, 0.5, 0.52]], **({'lead': 0.6} if k == 0 else {}),
             **({'cast': c} if c else {}), 'cap_box': True, 'cold': 'cliffhanger' if k == len(new) - 1 else 'open', 'beats': beats}
            for k, (b, m, c, beats) in enumerate(new)]
    last = shots[-1]['beats']
    last[:] = [b for b in last if not b.get('heart')] + [{**n(heart, 'warm'), 'heart': True, 'pause': 1.6}]
    d['shots'] = cold + shots
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')


if __name__ == '__main__':
    for old, new in TITLES.values():         # the episode's own title, "Next: ..." cards and callbacks
        for f in os.listdir(HERE):
            if re.fullmatch(r's[56]e\d\d\.json', f):
                s = open(f'{HERE}/{f}', encoding='utf-8').read()
                t = s.replace(old, json.dumps(new, ensure_ascii=False)[1:-1]).replace('?."', '?"')
                if t != s:
                    open(f'{HERE}/{f}', 'w', encoding='utf-8').write(t)
    for i in OPEN:
        put(i)
