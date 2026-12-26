"""The Ways of Money, Intermediate, Episode 10: Dheeru Doubles Up (how long money takes to double, the rule of 72, and
"double in seven days" schemes). Sums: 72 / 6 = 12 years, 72 / 8 = 9 years; doubling 1,000 gives 2,000, 4,000, 8,000 in
12, 24, 36 years. The scheme: 2 people are paid with 4 new people's money, then 8, then 16..."""
from mon.lesson import *

EP = episode('mon20', 'Dheeru Doubles Up', "Double in seven days? Dheeru nearly fell off his pot!",
             'Real money doubles in years, not days. If a promise sounds too fast, walk away slowly.',
             [('Class 8 Maths', 'compound interest and growth'), ('Class 9 Social Science', 'Personal finance: investments')])
EP.season_thanks = 'Thank you for saving, planning and asking good questions with Chavanni, Ira and Monty.'
lines(EP, [
    ('a1', 'narrator', '!excited', "A shiny poster went up at the haat. Double your money in seven days! Bring your friends!"),
    ('a2', 'monty', '!excited', "I have five hundred rupees. Next week, a thousand. Then two thousand! Then four!"),
    ('a3', 'kulfi', '!excited', "It's true, Monty! I gave a thousand last week. Today they gave me two thousand!"),
    ('a4', 'dheeru', '!worried', "Mine... doubles... too. In... twelve... years."),
    ('a5', 'monty', '!smug', "Twelve years? Sorry, Dheeru. I'm going with the poster!"),
    ('a6', 'narrator', '!tense', "Seven days, or twelve years? Monty had his savings in his hand. And the man with the poster was smiling."),
    ('i1', 'ira', '!curious', "Today's riddle. A bank gives six percent every year, and the interest earns too. How long until your money doubles?"),
    ('c1', 'chavanni', '!shock', "Seven days? In seven days, I couldn't even get my face polished! Monty, put that money back in your pocket."),
    ('c2', 'chavanni', 'kind', "Here's a magic number. Seventy-two. Divide it by the interest, and you get the years it takes to double."),
    ('b1', 'ira', 'thinking', "Seventy-two divided by six is twelve. Twelve years! Dheeru was right!"),
    ('d1', 'dheeru', '!proud', "I... checked... it. Twice."),
    ('b2', 'monty', 'curious', "And at eight percent?"),
    ('b3', 'ira', 'happy', "Seventy-two by eight. Nine years. A little faster."),
    ('c3', 'chavanni', 'smug', "Now try the poster. Nobody honest can grow money that fast. So where does it come from?"),
    ('b4', 'monty', 'worried', "But Kulfi Wala Bhaiya really got two thousand!"),
    ('c4', 'chavanni', 'sure', "Yes. From the next person's pocket! The first ones are paid with money from the new ones. So they need more people, and more, and more."),
    ('b5', 'ira', '!worried', "And one day, there's nobody new."),
    ('c5', 'chavanni', 'sad', "Then the poster comes down, the smiling man is gone, and so is everybody's money."),
    ('n1', 'narrator', '!worried', "Monty ran to the haat as fast as he could."),
    ('b6', 'monty', '!scared', "Bhaiya! Don't give them your two thousand again! Take it and stop!"),
    ('k1', 'kulfi', '!surprised', "I was standing in the line, Monty! One more minute, and it was gone."),
    ('n2', 'narrator', 'small', "By Sunday, the poster was gone. The shiny man was gone too. And Papa and the neighbours went to the police, to tell them everything."),
    ('b7', 'monty', '!kind', "Dheeru, will you teach me to be slow?"),
    ('d2', 'dheeru', '!joy', "Sit... down. Lesson... one... takes... a... week."),
    ('h1', 'narrator', '!kind', "Little one, quick promises are very loud, and slow ones are very quiet. When someone says, hurry, everybody's doing it, think of a small snail on a tulsi pot. He's never in a hurry, and he's never been fooled."),
    ('w1', 'chavanni', 'kind', "Money Words! Rule of seventy-two: a quick way to guess doubling time. Scheme: a plan, and sometimes a trick. Risk: the chance of losing money."),
    ('t1', 'ira', '!excited', "Fold a paper in half, again and again. One, two, four, eight! How many folds can you do before it won't bend?"),
    ('z1', 'chavanni', 'sure', "Slow and true beats fast and gone."),
])
scene(EP, 'poster', ['a1', 'a2'], 'monty ira', 'haat', hold={'monty': 'note500'}, music='playful', props=(('poster', 850, 1500, 1.0),), at={'monty': 270, 'ira': 540}, jump='monty')
scene(EP, 'true', ['a3'], 'kulfi monty', 'haat', hold={'kulfi': 'notes'}, reel=False)
scene(EP, 'mine', ['a4', 'a5'], 'monty dheeru', hold={'monty': 'note500'})
cliffhanger(EP, ['a6'], 'monty', 'haat', hold={'monty': 'note500'}, props=(('poster', 800, 1500, 1.0),), at={'monty': 380})
paheli(EP, 'i1', ['6% every year.', 'Interest earns too.', 'How long until', 'it doubles?'])
wakes(EP, 'c1')
teach(EP, 'rule', ['c2', 'b1'], [('c2', 'Seventy-two', ('row', dict(items=[(('big', dict(txt='72')), 'magic number'), (('big', dict(txt='6%')), 'interest'), (('big', dict(txt='12')), 'years')], op=['÷', '='], shown=0)), None, 7.0), ('b1', 'Twelve years', None, '72 ÷ 6 = 12 years')], who='chavanni ira', music='wise')
scene(EP, 'twice', ['d1'], 'dheeru', reel=False)
teach(EP, 'grow', ['b2', 'b3'], [('b2', 0.0, ('bars', dict(vals=[1000, 2000, 4000, 8000], names=['now', '12 years', '24 years', '36 years'], note='1,000 at 6%')), None, 3.0), ('b3', 'Nine years', None, '72 ÷ 8 = 9 years')], who='monty ira', reel=False)
P = lambda n: (('face', dict(name=n)))
teach(EP, 'trick', ['c3', 'b4', 'c4', 'b5', 'c5'], [('c3', 0.2, ('row', dict(items=[(('big', dict(txt='7 days?')), '')])), None), ('c4', 'first ones', ('many', dict(icon='note', n=2, cap='2 people are paid...')), None), ('c4', 'new ones', ('many', dict(icon='note', n=6, cap='...with money from 4 new ones')), None),
      ('c4', 'more, and more', ('many', dict(icon='note', n=30, per=8, cap='...then 8, then 16...')), None), ('b5', 'nobody new', ('many', dict(icon='note', n=30, per=8, cross=30, cap='and then nobody new comes')), None), ('c5', 0.6, None, 'All gone')], who='chavanni monty ira')
scene(EP, 'run', ['n1', 'b6', 'k1'], 'monty kulfi', 'haat', music='twist', hold={'kulfi': 'notes'}, jump='monty')
scene(EP, 'gone', ['n2'], 'papa ira', 'haat', tod='dusk', hold={'papa': 'phone'})
scene(EP, 'slow', ['b7', 'd2'], 'monty dheeru', music='finale')
finish(EP, 'h1', ('w1', [('RULE OF 72', 'a quick guess at doubling time'), ('SCHEME', 'a plan, and sometimes a trick'), ('RISK', 'the chance of losing money')]), 't1', 'z1', who='chavanni ira monty dheeru', heart_hold={'ira': 'diary'})
