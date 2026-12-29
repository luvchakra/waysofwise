"""The Ways of Numbers, Intermediate, Episode 5: The Sneaky 50% Sale (percentages)."""
from num.lesson import *

# id='num15', tts='eleven' (series-rerender.yml finds the story by these words)
EP = episode('num15', 'The Sneaky 50% Sale',
             "50% off, then 50% off again. So it's free... right?",
             "Percent means out of a hundred. 50% is half. The second 50% is taken from what is left, so ₹200 becomes ₹100, then ₹50.",
             [("Class 8 Maths · Ganita Prakash, Part 2", "Fractions in Disguise")])

lines(EP, [
    ('a1', 'narrator', 'kind', "A new shop opened across the lane, with a very big yellow sign."),
    ('a2', 'babloo', '!excited', "Fifty percent off! And then another fifty percent off! Fifty and fifty is a hundred. It's free!"),
    ('a3', 'dadi_n', 'curious', "Free? Take some money with you, beta."),
    ('c1', 'babloo', 'smug', "No need, Dadi! I've already told all my friends to come and take free cricket balls!"),
    ('c2', 'noor', '!worried', "All of them? Babloo, what if it isn't free?"),
    ('t1', 'shunya', 'sure', "Percent means out of a hundred. Fifty out of a hundred is half."),
    ('q1', 'narrator', 'curious', "The ball costs two hundred rupees. What is it after fifty percent off?"),
    ('w1', 'noor', 'happy', "Half of two hundred. One hundred rupees!"),
    ('t2', 'shunya', 'kind', "Now slowly. The second fifty percent is taken from what is left, not from the start."),
    ('q2', 'narrator', 'curious', "One hundred is left. Take another fifty percent off. What must Babloo pay?"),
    ('w2', 'babloo', 'shock', "Half of a hundred is fifty. So it's not free. It's fifty rupees!"),
    ('t3', 'gilli', 'smug', "I'm having a sale too. Ten percent off my peanuts."),
    ('q3', 'narrator', 'curious', "Gilli's big sack costs three hundred rupees. How much is ten percent of it?"),
    ('w3', 'noor', 'thinking', "Ten out of every hundred. Three hundreds, so thirty rupees."),
    ('e1', 'babloo', 'sad', "Everyone's waiting outside, and I promised them free balls."),
    ('e2', 'noor', 'kind', "Then tell them the truth. We'll each put in ten rupees and share one ball."),
    ('e3', 'babloo', '!happy', "One ball, five friends. That's a better deal anyway!"),
    ('h', 'narrator', 'kind', "Little one, when something sounds too good to be true, stop and do the sum. Then decide."),
    ('z', 'shunya', 'sure', "Always ask: percent of what?"),
])
# the longer website story (the founder, 2026-12-23: "don't shrink the episodes"); the 2:59 Reel copy leaves these shots out
lines(EP, [
    ('m1', 'babloo', 'small', "But the sign said fifty and fifty. I'm sure I added it right."),
    ('m2', 'shunya', 'kind', "You did. But they weren't fifty of the same thing. The first was half of two hundred. The second was half of one hundred."),
    ('m3', 'dadi_n', 'smug', "The sign didn't lie, beta. It only hoped you wouldn't look closely."),
    ('n1', 'noor', 'curious', "So what was the real discount, all together?"),
    ('q4', 'narrator', 'curious', "The ball was two hundred rupees, and he pays fifty. How many percent off is that?"),
    ('w4', 'shunya', 'happy', "He saves one hundred and fifty out of two hundred. That's seventy five out of every hundred. Seventy five percent!"),
    ('n2', 'babloo', 'thinking', "So it's still a good sale. It's just not a free one."),
    ('r1', 'gilli', 'proud', "So my sack is two hundred and seventy rupees today. Who wants one?"),
    ('r2', 'dadi_n', 'curious', "And how much was it yesterday, Gilli?"),
    ('r3', 'gilli', 'small', "Two hundred and fifty. I'll change the sign."),
])
SG = ('sale', 760, 1400, 1.0)
S = lambda *r: ('strips', dict(rows=r))
scene(EP, 'open', ['a1', 'a2'], 'babloo', 'lane', music='playful', props=[SG], at={'babloo': 300}, jump='babloo')
scene(EP, 'free', ['a3'], 'babloo dadi', 'shop', reel=False)
cliffhanger(EP, ['c1', 'c2'], 'noor babloo', 'lane', props=[('sale', 800, 1330, 0.8)], at={'noor': 250, 'babloo': 530})
teach(EP, 't1s', ['t1'], [('t1', 0.1, S((1, '100', '')), None), ('t1', 0.5, S((0.5, '50', '50')), '50% = half')], 'shunya')
sum_(EP, 1, 'q1', 'A ball costs ₹200. What is it after 50% off?', ['₹50', '₹100', '₹150'], 1, pic=[('ball', 1), '₹200', '−', '50%'])
teach(EP, 'w1s', ['w1', 't2'], [('w1', 0.0, S((1, '₹200', '')), None), ('w1', 0.4, S((1, '₹200', ''), (0.5, '₹100', 'half off')), None)], 'noor shunya')
sum_(EP, 2, 'q2', '₹100 is left. Take another 50% off. What must he pay?', ['₹0', '₹25', '₹50'], 2, pic=['₹100', '−', '50%', '=', '?'])
teach(EP, 'w2s', ['w2'], [('w2', 0.0, S((1, '₹200', ''), (0.5, '₹100', 'half off'), (0.25, '₹50', 'half again')), None),
      ('w2', 0.6, None, 'not free: ₹50')], 'shunya babloo')
scene(EP, 'closely', ['m1', 'm2', 'm3'], 'babloo shunya dadi', 'shop', reel=False)
scene(EP, 'real', ['n1'], 'noor babloo', 'shop', reel=False)
sum_(EP, 0, 'q4', 'The ball was ₹200. He pays ₹50. How much is off?', ['50%', '75%', '100%'], 1, pic=['₹50', 'of', '₹200'], reel=False)
teach(EP, 'w4s', ['w4', 'n2'], [('w4', 0.0, S((1, '₹200', ''), (0.25, '₹50', 'to pay')), None), ('w4', 0.35, None, '150 of 200 = 75 of 100'), ('w4', 0.85, None, '75% off')], 'shunya babloo', reel=False)
scene(EP, 'peanutsale', ['t3'], 'gilli noor', 'lane', reel=False)
sum_(EP, 3, 'q3', 'The sack costs ₹300. How much is 10% of it?', ['₹10', '₹30', '₹290'], 1, pic=[('bag', 1), '₹300'])
teach(EP, 'w3s', ['w3'], [('w3', 0.0, ('words', dict(rows=['₹100 : ₹10 off', '₹100 : ₹10 off', '₹100 : ₹10 off'])), None), ('w3', 0.6, None, '10% of ₹300 = ₹30')], 'noor gilli')
scene(EP, 'warm', ['r1', 'r2', 'r3'], 'gilli dadi', 'lane', reel=False)
finish(EP, ['e1', 'e2', 'e3'], 'h', 'z', 'noor babloo', 'lane')
