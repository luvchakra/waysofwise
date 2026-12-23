"""The Ways of Money, Intermediate, Episode 9: The OTP Trap (never share an OTP, PIN or password; hang up and tell a
grown-up; you never need a PIN or OTP to receive money; the cyber fraud helpline 1930)."""
from mon.lesson import *

EP = episode('mon19', 'The OTP Trap', "OTP? Sure! O... T... P! Bye-bye, uncle!",
             'Never tell anyone an OTP or a PIN. Not even the bank. Hang up, tell a grown-up, call 1930.',
             [('SCO International Finance Olympiad, Grade 6', 'digital payments'), ('Class 9 Social Science', 'Personal finance: safe digital payments')])
lines(EP, [
    ('a1', 'narrator', '!kind', "Mumma was stirring the dal. Her phone rang. And Monty got there first."),
    ('a2', 'narrator', 'smug', "Hello, hello, said a voice as sweet as jalebi. I'm calling from your bank. Your mother's card will stop working in five minutes!"),
    ('a3', 'monty', '!scared', "Five minutes? Oh no! What do I do?"),
    ('a4', 'narrator', 'smug', "Don't worry, said the voice. A number just came on this phone. Four little digits. Read them to me. Quickly, quickly!"),
    ('a5', 'monty', '!worried', "It says four, eight..."),
    ('a6', 'narrator', '!tense', "Two digits were gone. Two were left. Would Monty say the rest?"),
    ('i1', 'ira', '!curious', "Today's riddle. It's a key made of numbers. It works only once. And if you give it away, you lose what's inside. What is it?"),
    ('b1', 'ira', '!upset', "Monty, stop! Don't say one more number! Hang up!"),
    ('c1', 'chavanni', '!shock', "Hang up, hang up, hang up! Phew. I haven't rolled that fast since nineteen ninety-four."),
    ('c2', 'chavanni', 'kind', "Those digits are an O, T, P. A one time password. It's like a key that opens Mumma's account just once."),
    ('b2', 'monty', 'question', "But he said he was the bank!"),
    ('c3', 'chavanni', 'sure', "The bank already has its own keys. A real bank never, ever asks for yours."),
    ('b3', 'ira', 'thinking', "And why was he in such a hurry?"),
    ('c4', 'chavanni', 'smug', "Because if you stop to think, the trick breaks. Look for three signs. He scares you. He hurries you. He asks for a secret."),
    ('m1', 'mumma', '!kind', "You both did right. Now I'll call my bank myself, on the number printed on my card. And if money is ever stolen, we call one nine three zero, at once."),
    ('b4', 'monty', '!sad', "I'm sorry, Mumma. I nearly gave him the key."),
    ('m2', 'mumma', '!kind', "Nearly is fine. You told me the truth. That's the bravest part."),
    ('n1', 'narrator', '!tense', "The next evening, the phone rang again. The very same jalebi voice. Beta, I'm sending you a prize! Just tell me the O, T, P."),
    ('b5', 'monty', '!smug', "O, T, P? Sure, uncle! Are you writing? O. T. P. Bye-bye!"),
    ('b6', 'ira', '!joy', "Monty! That was perfect!"),
    ('c5', 'chavanni', 'sure', "And remember this one too. To get money, you never need a PIN, or an O, T, P. You only need them to send it."),
    ('d1', 'dheeru', '!smug', "Nobody... can... hurry... me."),
    ('h1', 'narrator', '!kind', "Little one, if a call makes your tummy feel tight, you're allowed to hang up. It isn't rude. Then find a grown-up and tell them everything. Nobody who loves you will be angry."),
    ('w1', 'chavanni', 'kind', "Money Words! O, T, P: a secret number that works once. Fraud: a trick to take your money. Helpline: a number to call for help."),
    ('t1', 'ira', '!excited', "Play the phone game! One person is the trickster, one is you. Practise saying, no, and goodbye. And write one nine three zero near the phone."),
    ('z1', 'chavanni', 'sure', "Scared? Hurried? Asked for a secret? Hang up!"),
])
scene(EP, 'ring', ['a1', 'a2', 'a3'], 'monty mumma', 'kitchen', hold={'monty': 'phone_call'}, music='playful', at={'monty': 300, 'mumma': 700}, sfx=[(1.5, 'ting'), (2.3, 'ting')])
scene(EP, 'digits', ['a4', 'a5'], 'monty', 'kitchen', hold={'monty': 'phone_otp'}, music='twist')
cliffhanger(EP, ['a6'], 'monty', 'kitchen', hold={'monty': 'phone_otp'})
paheli(EP, 'i1', ['A key of numbers.', 'Works only once.', 'Give it away and', 'you lose. What?'])
scene(EP, 'stop', ['b1'], 'ira monty', 'kitchen', hold={'monty': 'phone_otp'})
wakes(EP, 'c1')
teach(EP, 'key', ['c2', 'b2', 'c3'], [('c2', 0.05, ('row', dict(items=[(('phone', dict(screen='msg', msg='OTP|4 8 2 1|TELL|NO ONE')), 'OTP')])), None), ('c2', 'like a key', ('row', dict(items=[(('phone', dict(screen='msg', msg='OTP|4 8 2 1|TELL|NO ONE')), 'OTP'), (('lock', dict(label='1x')), 'opens once'), ('bank', "Mumma's money")], op='→', shown=1)), 'One Time Password'),
      ('c3', 'never, ever', None, 'A real bank never asks')], music='wise')
teach(EP, 'signs', ['b3', 'c4'], [('c4', 'He scares', ('words', dict(rows=['1. He scares you', '2. He hurries you', '3. He asks for a secret'], cols=['#ff9fb0', '#ffd34a', '#7fd0ff'], size=58)), None, 5.0), ('c4', 'secret', None, 'It is a trick!')], who='chavanni monty ira')
scene(EP, 'mumma', ['m1'], 'mumma monty ira', 'kitchen', hold={'mumma': 'debit'})
scene(EP, 'sorry', ['b4', 'm2'], 'monty mumma', 'kitchen', reel=False)
scene(EP, 'again', ['n1', 'b5', 'b6'], 'monty ira', hold={'monty': 'phone_call'}, music='finale', tod='sunset', sfx=[(0.5, 'ting'), (1.2, 'ting')])
teach(EP, 'send', ['c5'], [('c5', 'To get money', ('versus', dict(left=('TO GET MONEY', ('note', {}), ('no PIN', 'no OTP')), right=('TO SEND MONEY', ('lock', {}), ('PIN or OTP', 'only grown-ups')), cols=('#1f7a4a', '#c0392b'))), None, 5.0)])
scene(EP, 'snail', ['d1'], 'dheeru', reel=False)
finish(EP, 'h1', ('w1', [('OTP', 'a secret number that works once'), ('FRAUD', 'a trick to take your money'), ('HELPLINE', '1930: call for help')]), 't1', 'z1', heart_hold={'ira': 'diary'})
