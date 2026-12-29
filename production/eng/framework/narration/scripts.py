"""Storybook narration for The Ways of English, Season 1 (scripts only: nothing voiced or rendered yet).

The founder, 2026-12-19: "write narration scripts for all the episodes in each series" and "ensure this give a child
story feel, heart to heart talk with children". Same shape as Ways of Science ep 2 (sci02_plate.py): about ten
short storyteller lines through the episode, plus a cold open that ends on a small cliffhanger before the series
intro. Here the cliffhanger is Myna Ma'am, heard but not yet seen (she lands in the very next scene).

Each line says where it goes:
  shot=<name>      said over that shot (most are shots with no dialogue; lengthen the shot to fit)
  before=<line id> said just before that character line, in the same shot
  after=<line id>  said just after that line (used for the cliffhanger: the end of the cold open)
Ids: nr1..nr10 for the narrator (n1.. is Nanu), m0 for Myna's cliffhanger. Mood tags use eng/voices.py moods.

    python3 narration/scripts.py     # writes narration/engNN.json and narration/README.md
"""
import json
import os
import re

N = 'narrator'
EPS = {
 'eng01': ('All Aboard the Sentence Express', [
  ('nr1', N, "[kind]Once upon a sleepy morning, at a tiny hill station called Shabdpur Junction, the nine fifteen train was late. Again.", 'shot=open'),
  ('nr2', N, "[curious]And while nobody was looking, a small white goat called Chompu found her favourite breakfast. The station notice.", 'shot=nibble'),
  ('m0', 'myna', "[sarcastic]No full stops? On MY platform? [smug]Hmm. Somebody here is about to get a lesson.", 'after=r1'),
  ('nr3', N, "[kind]High on the clock tower lived someone who had read every book in the old Reading Room. And she could not bear a messy sentence.", 'before=m1'),
  ('nr4', N, "[thinking]Bittu's little toy train rolled onto the platform. And slowly, a sentence began to take shape.", 'before=m5'),
  ('nr5', N, "[kind]The words were in order now. But every train needs something big at the front, and something at the back.", 'before=m10'),
  ('nr6', N, "[joy]Rumi picked up the chalk, and gave every sentence back its engine and its guard's van.", 'shot=fix_notice'),
  ('nr7', N, "[excited]Toot toot! At last, the nine fifteen came puffing into the station. And Nanu had a surprise for Bittu.", 'shot=train_in'),
  ('nr8', N, "[smug]Now, when Bittu gets excited, his words run faster than any train. And Bittu was very, very excited.", 'shot=nibble2'),
  ('nr9', N, "[kind]Before the day was done, Myna Ma'am gave Rumi three little tickets. Three new words to keep.", 'shot=ticket_words'),
  ('nr10', N, "[kind]You know, every time you talk, you are building little trains of words. Shall we build one together, at home?", 'before=r9'),
 ]),
 'eng02': ('Chompu Ate the Naming Words', [
  ('nr1', N, "[kind]Rumi had been up since sunrise. She had made a big, bright welcome poster for every passenger at Shabdpur Junction.", 'before=r1'),
  ('nr2', N, "[curious]But Chompu the goat was hungry again. And today, she was a very fussy eater.", 'shot=nibble'),
  ('m0', 'myna', "[sarcastic]Only the naming words? [smug]Hmm. That goat has excellent taste. And these children have a lot to learn.", 'after=r2'),
  ('nr3', N, "[kind]Down from the clock tower, in a flutter of black feathers, came Myna Ma'am. She knew the name of everything on the platform.", 'before=m1'),
  ('nr4', N, "[excited]And so began the great Noun Hunt. Rumi and Bittu looked up, and down, and all around.", 'before=b4'),
  ('nr5', N, "[thinking]Then Myna Ma'am looked straight at Chompu. There are lots of goats in the world. But is there anyone quite like her?", 'shot=common'),
  ('nr6', N, "[joy]Rumi took her chalk, and filled every blank on the poster, one naming word at a time.", 'shot=fill_in'),
  ('nr7', N, "[smug]Now Bittu was feeling very clever. A little bit too clever.", 'before=b11'),
  ('nr8', N, "[surprised]Meanwhile, Chompu had found something new to nibble. A little card with her very own name on it.", 'shot=name_tag'),
  ('nr9', N, "[kind]As the sun climbed over the hills, Myna Ma'am handed out three new tickets.", 'shot=ticket_words'),
  ('nr10', N, "[kind]Look around you right now. Everything you can see has a name. Even you. And your name is the most special noun of all.", 'before=r11'),
 ]),
 'eng03': ("The Train That Wouldn't Go", [
  ('nr1', N, "[kind]It was a busy morning at Shabdpur Junction. Bittu stood tall on the platform. Today, he was sure, his announcement would be perfect.", 'shot=open'),
  ('m0', 'myna', "[smug]The train, the time, the place... [curious]and not one word about what it is doing. Hmm. I know what's missing.", 'after=n1'),
  ('nr2', N, "[kind]On top of Flippy the arrivals board, someone cleared her throat. Myna Ma'am had been listening all along.", 'before=m1'),
  ('nr3', N, "[curious]Flippy clattered, and a sentence appeared with a gap in the middle. The train... what?", 'shot=gap'),
  ('nr4', N, "[joy]So Rumi and Bittu ran, and hopped, and waved, all along the platform, laughing.", 'shot=run'),
  ('nr5', N, "[kind]And suddenly, Rumi could see verbs everywhere she looked.", 'before=r5'),
  ('nr6', N, "[curious]Then Myna Ma'am leaned in close. She had a secret to share.", 'shot=secret'),
  ('nr7', N, "[sure]Bittu took a deep breath, puffed out his chest, and tried his announcement one more time.", 'before=b10'),
  ('nr8', N, "[excited]Chug, chug, chug! The nine fifteen rolled in, right on... well, nearly on time.", 'shot=train_in'),
  ('nr9', N, "[surprised]But where was the green flag? Somebody small and woolly was chewing on it.", 'shot=flag_gone'),
  ('nr10', N, "[kind]You do so many verbs every day. You wake, you stretch, you giggle, you hug. Tonight, before you sleep, count how many you did.", 'before=r9'),
 ]),
 'eng04': ('One Goat, Two Goats, Three Sheeps?', [
  ('nr1', N, "[kind]Shabdpur Junction had a brand new poster. A green hill, two goats, and three fluffy sheep. And Bittu was very proud of it.", 'shot=open'),
  ('m0', 'myna', "[smug]Three sheeps? [curious]Oh dear. English has a few surprises for that boy.", 'after=b2'),
  ('nr2', N, "[kind]Up on Flippy, Myna Ma'am fluffed her feathers. She loved a sensible mistake. It meant someone was really trying.", 'before=m1'),
  ('nr3', N, "[thinking]One little thing, all by itself. Or lots of them, all together. Words change, depending on how many.", 'shot=singular'),
  ('nr4', N, "[curious]Adding an s was easy. But some words were not so easy to say.", 'before=m5'),
  ('nr5', N, "[kind]Rumi found a slip of paper in her word wallet. It held her very favourite kind of word.", 'before=r5'),
  ('nr6', N, "[smug]And then came the troublemakers. Words that don't follow any rule at all.", 'shot=odd_ones'),
  ('nr7', N, "[kind]The train was late, as usual. So Nanu gave the children a little job.", 'before=n4'),
  ('nr8', N, "[surprised]But somebody else was busy with the sheep too. Not counting them. Eating them.", 'before=r10'),
  ('nr9', N, "[joy]One very full goat. And three new tickets for the word wallet.", 'shot=ticket_words'),
  ('nr10', N, "[kind]If you ever say sheeps, or foots, don't worry. It means you are thinking. That is how every great talker begins.", 'before=r12'),
 ]),
 'eng05': ('Bittu, Bittu, Bittu!', [
  ('nr1', N, "[kind]Bittu had a biscuit, a big station cap, and a very loud voice. This morning, he used all three.", 'shot=open'),
  ('m0', 'myna', "[sarcastic]Bittu, Bittu, Bittu! [smug]My poor ears. Somebody please give that name a rest.", 'after=n1'),
  ('nr2', N, "[kind]On top of Flippy, Myna Ma'am covered her ears with her wings. Then she fluttered down to help.", 'before=m1'),
  ('nr3', N, "[curious]Have you ever seen a tired guard step off a train, and a fresh one hop on? Words can do that too.", 'shot=relief_guard'),
  ('nr4', N, "[excited]Flippy clattered, and seven little words lined up, ready to help.", 'shot=pns_flippy'),
  ('nr5', N, "[joy]Bittu picked up his notice, and crossed out all the extra Bittus. All except one.", 'shot=rewrite'),
  ('nr6', N, "[excited]Chug, chug! Here came the nine fifteen, puffing into the station.", 'shot=train_in'),
  ('nr7', N, "[smug]Bittu loved his new little words. Maybe he loved them a little too much.", 'shot=card'),
  ('nr8', N, "[thinking]Bittu took a breath. Name first. Then the little helper words.", 'before=b14'),
  ('nr9', N, "[kind]The train pulled away. Chompu stayed behind. And Myna Ma'am had three tickets ready.", 'shot=ticket_words'),
  ('nr10', N, "[kind]Your name is precious. Say it proudly, once. Then let I and me, he and she, take turns carrying it for you.", 'before=r10'),
 ]),
 'eng06': ('The Tiny, Tired, Terribly Late Train', [
  ('nr1', N, "[kind]At Shabdpur Junction, everybody was waiting. Waiting, and waiting, and waiting some more.", 'shot=open'),
  ('m0', 'myna', "[curious]Old. Tired. Tiny. [smug]Now those are words you can see. Somebody tell these children what they are.", 'after=n1'),
  ('nr2', N, "[kind]Myna Ma'am hopped to the very edge of Flippy. She had been waiting for this lesson all week.", 'before=m1'),
  ('nr3', N, "[curious]Flippy showed a train. Just a train. No colour, no size. Can you picture it? It's hard, isn't it?", 'shot=a_train'),
  ('nr4', N, "[joy]Everybody looked around the platform. And of course, there she was.", 'shot=spy_chompu'),
  ('nr5', N, "[excited]And then, at long last, the tiny, tired train came puffing into the station.", 'shot=train_in'),
  ('nr6', N, "[surprised]Two new travellers stepped down. A girl with a notebook, and a sleek black cat.", 'shot=guests'),
  ('nr7', N, "[kind]Soon the engine had rested, and it was time to climb aboard.", 'shot=boarding'),
  ('nr8', N, "[smug]But while everyone was busy talking about luck, Chompu found Tara's notebook.", 'shot=nibble'),
  ('nr9', N, "[kind]Off went the little train, slow and steady, towards the blue hills.", 'shot=train_out'),
  ('nr10', N, "[kind]Close your eyes, and think of someone you love. Which words would you use for them? Kind? Funny? Warm? Those are describing words too.", 'before=r9'),
 ]),
 'eng07': ('A Umbrella? An Umbrella!', [
  ('nr1', N, "[kind]Pitter, patter. The monsoon had come to Shabdpur Junction. And tucked away in a dusty corner, Bittu found a treasure.", 'shot=open'),
  ('nr2', N, "[curious]Even Chompu came over for a sniff. Was this thing good to eat?", 'shot=sniff'),
  ('m0', 'myna', "[sarcastic]A umbrella? [smug]Those two words are bumping like coaches. Somebody fetch me the vowels.", 'after=b2'),
  ('nr3', N, "[kind]Myna Ma'am shook the raindrops from her wings, and swooped down from the clock tower.", 'before=m1'),
  ('nr4', N, "[thinking]Five special letters appeared on Flippy. Little letters, with very big jobs.", 'shot=vowels'),
  ('nr5', N, "[worried]Just then, Nanu came back, his umbrella dripping. He had news about the train.", 'before=n1'),
  ('nr6', N, "[curious]Some letters like to hide. You can see them, but you can't hear them at all.", 'shot=silent_h'),
  ('nr7', N, "[joy]Rumi rubbed out one small word on the notice, and wrote a better one.", 'shot=fix_notice'),
  ('nr8', N, "[surprised]But across the platform, somebody's eyes went very wide.", 'before=a4'),
  ('nr9', N, "[smug]And the notice? Well. Somebody was hungry.", 'shot=eat_notice'),
  ('nr10', N, "[kind]When you are not sure, say the words out loud, softly, just to yourself. Your ears are cleverer than you think.", 'before=r10'),
 ]),
 'eng08': ('Yesterday, Today, Tomorrow', [
  ('nr1', N, "[kind]Every morning, the big clock at Shabdpur Junction went tick, tock, tick. It always knew exactly what time it was. Bittu did not.", 'shot=open'),
  ('m0', 'myna', "[curious]Arrived yesterday, and will arrive tomorrow? [smug]That boy has mixed up all his clocks. Time for a lesson.", 'after=r1'),
  ('nr2', N, "[kind]Up on the clock tower, Myna Ma'am was laughing so hard, she nearly toppled off her ledge.", 'before=m1'),
  ('nr3', N, "[thinking]Think of time like a railway track. Behind you is yesterday. Under your feet is today. And ahead of you is tomorrow.", 'shot=present'),
  ('nr4', N, "[excited]Bittu was so excited, he could not keep still.", 'before=b5'),
  ('nr5', N, "[curious]Some verbs are shape-shifters. When they go into the past, they turn into a whole new word.", 'shot=shape'),
  ('nr6', N, "[kind]Myna Ma'am smiled. The secret was simple. Listen for the time words.", 'shot=remember'),
  ('nr7', N, "[excited]And then, right on cue, the nine fifteen came chugging round the bend.", 'shot=train_in'),
  ('nr8', N, "[kind]Five minutes later, with a toot and a puff, off it went again.", 'shot=train_out'),
  ('nr9', N, "[surprised]Crunch, crunch. Somebody had not waited for tomorrow.", 'shot=crunch'),
  ('nr10', N, "[kind]Yesterday is a story you remember. Today is the one you are living. And tomorrow? That's the one you get to dream about.", 'before=r10'),
 ]),
 'eng09': ("Let's Eat, Nanu!", [
  ('nr1', N, "[kind]It was lunchtime at Shabdpur Junction. The tiffin was packed, the dal was warm, and everybody was hungry. Especially one goat.", 'shot=open'),
  ('m0', 'myna', "[surprised]Eat Nanu? [smug]One tiny missing mark, and look what happens. I'd better fly down.", 'after=r2'),
  ('nr2', N, "[kind]Myna Ma'am swooped down so fast, all her feathers ruffled.", 'before=m1'),
  ('nr3', N, "[curious]Flippy showed the card again. And this time, a tiny little mark crept back in.", 'shot=comma_in'),
  ('nr4', N, "[kind]A comma is like a little breath between friends. Roti, breathe. Dal, breathe. Rice, breathe. And pickle.", 'shot=list'),
  ('nr5', N, "[surprised]Just then, Suitcase Aunty's samosa slipped right out of her fingers.", 'before=a2'),
  ('nr6', N, "[joy]Rumi picked up the chalk, and drew the smallest, most important little mark on the card.", 'shot=draw_comma'),
  ('nr7', N, "[kind]So everyone sat down to eat together. Everyone except one sad little goat.", 'shot=lunch'),
  ('nr8', N, "[surprised]So Chompu came to lunch. And she was very, very hungry.", 'shot=plate_gone'),
  ('nr9', N, "[smug]And for dessert? A lunch card, with a comma on top.", 'shot=card_gone'),
  ('nr10', N, "[kind]Next time you write a note to someone you love, look for the little pauses. They make your words gentle, and they keep everyone safe.", 'before=r9'),
 ]),
 'eng10': ('Rhyme Time on Platform One', [
  ('nr1', N, "[kind]The sun was going down over Shabdpur Junction. The sky turned pink and gold. And Bittu had written his very first poem.", 'shot=open'),
  ('m0', 'myna', "[curious]A poem that sounds like a timetable? [smug]Not for long. Not on my platform.", 'after=r1'),
  ('nr2', N, "[kind]Myna Ma'am fluttered down as if it were the best day of her life. Poems were her favourite thing in the whole world.", 'before=m1'),
  ('nr3', N, "[curious]Close your eyes, and listen to the very end of each word. That is where the magic hides.", 'shot=rhyme1'),
  ('nr4', N, "[joy]Rumi rolled out a big sheet of chart paper. It was time to write a real poem, for the evening train.", 'shot=chart_out'),
  ('nr5', N, "[thinking]Can you hear it? Every train has a beat. Clackety-clack, clackety-clack. Poems have one too.", 'shot=rhythm'),
  ('nr6', N, "[joy]At last, the poem was finished. Rumi held it up, proud and happy.", 'shot=finished'),
  ('nr7', N, "[surprised]Then came a sound everyone at the station knew. Chomp. Chomp. Chomp.", 'before=r7'),
  ('nr8', N, "[kind]The whistle blew. The children took a deep breath, and began.", 'before=p1'),
  ('nr9', N, "[curious]As the last word floated away, a little cat stepped softly off the train.", 'shot=whisker_steps'),
  ('nr10', N, "[kind]You don't need a pen to make a poem. Just your voice, a beat, and someone you love to listen. Why not make one tonight?", 'before=r8'),
  ('nr11', N, "[kind]And so the last train of the season rolled away into the hills. Thank you for riding with us, little traveller. See you on the platform again.", 'before=b13'),
 ]),
}

HERE = os.path.dirname(os.path.abspath(__file__))
STORIES = os.path.join(HERE, '..', 'stories')


def check(eid, lines):
    """Every anchor must name a real shot or line in stories/<eid>.py."""
    src = open(os.path.join(STORIES, eid + '.py')).read()
    shots = set(re.findall(r"EP\.shot\('(\w+)'", src)) | set(re.findall(r"^\w+\('(\w+)'", src, re.M))
    ids = set(re.findall(r"^\s*\('(\w+)', '\w+', \"", src, re.M))
    for lid, role, text, where in lines:
        assert lid not in ids, (eid, lid, 'id already used by a character line')
        kind, ref = where.split('=')
        ok = ref in shots if kind == 'shot' else ref in ids
        assert ok, (eid, lid, where)


def plain(t):
    return re.sub(r'\[\w+\]', '', t).strip()


def main():
    md = ['# The Ways of English, Season 1: storybook narration', '',
          'Scripts only (not voiced or rendered). Generated by `scripts.py`; edit there, then re-run.', '',
          'Each episode: a storyteller who talks gently to the child watching, about ten short lines, and a cold open',
          "that ends on a cliffhanger from Myna Ma'am (heard, not yet seen) before the series intro.", '']
    for eid, (title, lines) in EPS.items():
        check(eid, lines)
        out = [dict(episode=eid, line=l, role=r, text=t, place=w) for l, r, t, w in lines]
        json.dump(out, open(os.path.join(HERE, eid + '.json'), 'w'), indent=1, ensure_ascii=False)
        md += [f'## {eid}: {title}', '']
        for l, r, t, w in lines:
            who = 'Narrator' if r == N else "Myna Ma'am (cliffhanger, end of cold open)"
            md.append(f'- **{l}** ({who}, {w}): {plain(t)}')
        md.append('')
    open(os.path.join(HERE, 'README.md'), 'w').write('\n'.join(md))
    print('ok', sum(len(v[1]) for v in EPS.values()), 'lines')


if __name__ == '__main__':
    main()
