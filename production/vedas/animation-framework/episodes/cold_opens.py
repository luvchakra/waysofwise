"""Cold open, cliffhanger and the storyteller's last words for the Vedas episodes written before those rules
(the founder, 2026-12-19: "always give a good cliffhanger before intro drops in"; a heart-to-heart line to end on).
  python3 episodes/cold_opens.py            puts them into episodes/<id>.json (safe to run again)
Every place and prop here is one the episode already has. TITLES are the fun titles (docs/fun-titles.md)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
L = lambda x, s=0.95, e='smile', **k: {'x': x, 's': s, 'expr': e, **k}
n = lambda say, mood, **k: {'who': 'narr', 'say': say, 'mood': mood, **k}
w = lambda who, say, mood, **k: {'who': who, 'say': say, 'mood': mood, **k}
TITLES = {'s5e02': ('The Fish That Grew', 'Who Let a Fish in the Bathtub?'),
          's5e04': ('Graduation Day', 'Uh-Oh! Baby Has to Give a Speech'),
          's5e06': ('Lead Me From Fake to Real', 'Did Bhulu Bite Somebody?'),
          's5e07': ('The Cow Prize Debate', 'Who Won a Thousand Cows?'),
          's5e08': ('Da Da Da', 'What Did the Thunder Say?'),
          's5e09': ('The Boy Who Argued With Death', 'Where Is Bhulu?'),
          's6e02': ('Family Group Chat Peace Treaty', 'Who Started the Fish Fight?'),
          's6e03': ('Varuna Is the Third Person in the Room', "Who Broke Ma's Money Plant?"),
          's6e04': ('The Plant Doctors', 'Achoo! Call the Plant Doctor'),
          's6e05': ('What Is Time?', 'Can I Have Five More Minutes?'),
          's6e06': ('Truth Alone Wins', 'Crash! Who Hit the Window?')}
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
    's5e06': ([('s5e06_chat', 'mystic', {}, [
                  n('One evening, every phone in the building buzzed. Look at this! A dog has bitten somebody!', 'mystery', sfx='pop'),
                  n('It was a brown dog. And everybody knew a brown dog.', 'whisper', pause=0.6)]),
               ('stairs', 'mystic', {'bhulu': L(0.5, 1.0, 'neutral')}, [
                  n('This is Bhulu. He was asleep.', 'tease', sfx='boing', pause=0.6),
                  w('baby', 'It was not him! And I can prove it!', 'upset', sfx='sting', pause=1.0)])],
              "And little one, when somebody tells you something bad about a friend, stop. Look twice. Your friend would do it for you."),
    's5e07': ([('s5e07_cows', 'mystic', {}, [
                  n('Once, a king tied gold to the horns of a thousand cows. Then he said: whoever is the wisest, take them all home.', 'wonder', sfx='twinkle', pause=0.4),
                  n('Nobody moved. Not one person.', 'whisper', pause=0.6)]),
               ('s5e07_arrows', 'mystic', {}, [
                  n('Except for a man who wanted cows. And a woman with two questions as sharp as arrows.', 'mystery', sfx='gong'),
                  w('baby', 'Ooh. Who won?', 'curious', pause=1.0)])],
              "What do you wonder about, little one? Ask it out loud. Even if nobody knows the answer. Those are the best ones."),
    's5e08': ([('s5e08_storm', 'mystic', {}, [
                  n('The sky went dark. The wind took a bedsheet. And then, a very big voice spoke over the city.', 'mystery', pause=0.3),
                  n('Da. Da. Da.', 'whisper', sfx='gong', pause=0.8)]),
               ('s5e08_stairs', 'mystic', {'baby': L(0.5, 1.1, 'scared')}, [
                  w('baby', 'Baba? Did the thunder just say something?', 'small', pause=0.4),
                  n('It did. And everybody who heard it, heard something different. What did you hear?', 'whisper', sfx='twinkle', pause=1.2)])],
              "Are you a little bit scared of thunder, little one? So is Baby. Come inside, sit close to somebody, and count the rasgullas."),
    's5e09': ([('s5e09_gate_day', 'mystic', {}, [
                  n('Every evening, Bhulu the dog waited at the gate for his dinner. One ear up, one ear down.', 'warm', pause=0.4),
                  n('But this evening, his bowl was still full.', 'small', pause=0.8)]),
               ('s5e09_gate', 'mystic', {'baby': L(0.5, 1.0, 'sad')}, [
                  w('baby', 'Bhulu? Biscuits!', 'sad', pause=0.8),
                  n('Nobody came. So Baby sat down at the gate, to wait. And to ask a very big question.', 'warm', pause=1.0)])],
              "When you miss somebody, little one, say it out loud. I miss you. It makes a little more room inside."),
    's6e01': ([('s6e01_mud', 'mystic', {}, [
                  n('In a forest where the trees breathe through straws, there was a line of footprints in the mud.', 'mystery', sfx='twinkle'),
                  n('Round ones. Bigger than your hand. And very, very new.', 'whisper', pause=0.6)]),
               ('s6e01_boat', 'mystic', {'baby': L(0.5, 1.0, 'surprised')}, [
                  w('baby', "Um. Whose house is this?", 'small', sfx='sting', pause=0.4),
                  n('Somebody was home. And somebody had left a mess on the floor.', 'tease', pause=1.0)])],
              "Put your hand on the ground, little one. Hello, Earth. She has been holding you up all day."),
    's6e02': ([('s6e02_chat', 'fun', {}, [
                  n('Somebody said fish. Somebody said goat. And then two hundred and twelve messages came.', 'tease', sfx='boing'),
                  n('Then came the quietest message of all. Grandma has left the group.', 'small', pause=0.8)]),
               ('s6e02_wall', 'fun', {'baby': L(0.5, 1.0, 'think')}, [
                  w('baby', 'Somebody started this. And I will find out who.', 'sure', sfx='sting', pause=0.4),
                  n('She had red wool, a torch, and one clumsy helper.', 'tease', pause=1.0)])],
              "Is there somebody you're cross with, little one? You can go first. Just say: come and sit next to me."),
    's6e03': ([('s6e03_landing', 'fun', {'twins': L(0.5, 1.0, 'shock')}, [
                  n('Thwack. Bonk.', 'whisper', pause=0.2),
                  n('Crash!', 'shocked', sfx='sting', pause=0.6),
                  w('twins', 'Nobody saw. Nobody will ever know.', 'whisper')]),
               ('stairs', 'mystic', {'twins': L(0.3, 0.9, 'scared'), 'bhulu': L(0.72, 0.9, 'neutral')}, [
                  n('There were two of them on the stairs. And yet, somebody else was there too. Somebody you can not see.', 'mystery', sfx='gong', pause=0.4),
                  w('twins', 'Is it... Bhulu?', 'small', pause=1.0)])],
              "If your tummy feels weird about a secret, little one, tell somebody who loves you. It gets lighter straight away."),
    's6e04': ([('lane_flood', 'fun', {}, [
                  n('It had rained for nine days. And the whole building went...', 'tease', pause=0.3),
                  n('Ah... ah... choo!', 'laugh', sfx='boing', pause=0.6)]),
               ('stairs', 'fun', {'baby': L(0.5, 1.1, 'grin')}, [
                  w('baby', "Don't worry, everybody. I'm a plant doctor!", 'proud', sfx='pop', pause=0.4),
                  n('There was only one problem. She did not have any plants.', 'tease', pause=1.0)])],
              "When you are poorly, little one, let people look after you. That's a medicine too."),
    's6e05': ([('bedroom', 'fun', {'baby': L(0.5, 1.1, 'think')}, [
                  w('baby', 'Five more minutes? Please?', 'whine', pause=0.3),
                  n('Have you ever said that? Baby said it to Ma. She said it to Baba. She even said it to her phone.', 'warm', sfx='boing', pause=0.6)]),
               ('s6e05_kala', 'mystic', {}, [
                  n('But who really has the minutes? Somebody with seven reins, a thousand eyes... and no pause button.', 'mystery', sfx='gong', pause=1.0)])],
              "And little one, thank you for spending these minutes with me. I will remember them."),
    's6e06': ([('s6e06_court_cricket', 'fun', {'baby': L(0.3, 0.95, 'grin'), 'rohan': L(0.73, 0.95, 'smile')}, [
                  n('Last ball. Baby swung with everything she had. Up it went. High. Far. And then...', 'excited', sfx='whoosh', pause=0.3),
                  n('Crash!', 'shocked', sfx='sting', pause=0.6)]),
               ('s6e06_court_broken', 'mystic', {'baby': L(0.5, 1.0, 'scared')}, [
                  w('rohan', 'Nobody saw.', 'whisper', pause=0.4),
                  n('Baby put her hand in her pocket. And there, on a tiny coin, were three words.', 'mystery', sfx='twinkle', pause=1.0)])],
              "Everybody breaks something one day, little one. Go and knock on the door. I'll be right behind you."),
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
                t = re.sub(r'(?<!posted the )' + re.escape(old), lambda m: json.dumps(new, ensure_ascii=False)[1:-1], s).replace('?."', '?"')
                if t != s:
                    open(f'{HERE}/{f}', 'w', encoding='utf-8').write(t)
    for i in OPEN:
        put(i)
