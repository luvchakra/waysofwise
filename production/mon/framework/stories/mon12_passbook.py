"""The Ways of Money, Intermediate, Episode 2: Savings, Current and the Passbook (two kinds of bank account, and reading a
passbook line by line). Sums: 2,000 + 500 - 300 = 2,200; + 15 interest = 2,215."""
from mon.lesson import *

EP = episode('mon12', 'Savings, Current and the Passbook', "Who took three hundred rupees? The little book knows!",
             'A savings account is for keeping, a current account is for a busy shop. The passbook remembers every rupee.',
             [('Class 10 Economics', 'Money and Credit: deposits with banks'), ('Class 9 Social Science', 'Personal finance')])
lines(EP, [
    ('a1', 'narrator', '!kind', "Monty loved his bank passbook. He read it at bedtime, like a storybook. But tonight, the story had a villain."),
    ('a2', 'monty', '!shock', "Ira! Minus three hundred! Somebody took three hundred rupees from my account!"),
    ('a3', 'ira', 'worried', "And look, there's a second book, with Mumma's name. Mumma has two accounts. Why would anyone need two?"),
    ('a4', 'monty', '!tense', "A thief... and a secret book."),
    ('a5', 'narrator', '!tense', "Who took Monty's three hundred rupees? And what was Mumma hiding in her second book?"),
    ('i1', 'ira', '!curious', "Today's riddle. Two thousand rupees in the bank. Five hundred goes in. Three hundred goes out. How much is left?"),
    ('c1', 'chavanni', '!curious', "A villain in a passbook? Ooh! Hand me my magnifying glass. I'm round, I can be the magnifying glass!"),
    ('c2', 'chavanni', 'kind', "Read it line by line, detective. First line. You began with two thousand rupees."),
    ('b1', 'monty', 'thinking', "Then plus five hundred. That's Nani's birthday money! So, two thousand five hundred."),
    ('c3', 'chavanni', 'curious', "Good. Now the minus line. Look beside it. What does it say?"),
    ('b2', 'monty', 'thinking', "Third of June. School shoes. Oh! Papa and I bought my shoes that day. I'm wearing the thief!"),
    ('c4', 'chavanni', '!joy', "Case closed! Two thousand two hundred left. And see the last line? Plus fifteen. The bank gave you that."),
    ('b3', 'ira', 'happy', "That's interest! A little thank you, for keeping money there."),
    ('b4', 'monty', 'question', "Fine. But what about Mumma's secret book?"),
    ('m1', 'mumma', '!joy', "Secret? That's my tiffin business! Twenty customers pay in. The vegetable man and the gas man get paid out. All day long!"),
    ('c5', 'chavanni', 'sure', "A savings account is for keeping. Money rests there, and earns a little interest. That's Monty's."),
    ('c6', 'chavanni', 'sure', "A current account is for a busy business. Money runs in and out many times a day. Usually it earns no interest at all."),
    ('b5', 'ira', 'happy', "So one is a bed, and one is a railway station!"),
    ('m2', 'mumma', '!happy', "Exactly, Ira! And I never mix the two. That's how I know what the business earned, and what is for our home."),
    ('n1', 'narrator', 'kind', "That night, Monty wrote a new line in pencil, right at the bottom of his page."),
    ('b6', 'monty', '!proud', "Thief found. It was my own feet!"),
    ('d1', 'dheeru', '!kind', "I... read... mine... too. One... line... a... week."),
    ('h1', 'narrator', '!kind', "Little one, when something looks wrong, you don't have to be scared. Sit down with someone you trust, and read it slowly, one line at a time. Most villains turn out to be a pair of shoes."),
    ('w1', 'chavanni', 'kind', "Money Words! Deposit: money you put in. Withdrawal: money you take out. Balance: what is left in the account now."),
    ('t1', 'ira', '!excited', "Make your own passbook! Draw four columns. Date, money in, money out, and balance. Fill one line every day this week."),
    ('z1', 'chavanni', 'sure', "Every rupee leaves a footprint. Read the book, and follow it."),
])
R0 = [('Start', '2,000'), ('Nani, birthday', '+ 500', '#1f7a4a'), ('3 June, school shoes', '- 300', '#c0392b'), ('Interest', '+ 15', '#1f7a4a')]
bk = lambda n, sh, tot: ('bill', dict(title="Monty's passbook", rows=R0[:n], total=('Balance', tot), shown=sh))
scene(EP, 'bed', ['a1', 'a2'], 'monty', tod='night', hold={'monty': 'passbook'}, music='playful', jump='monty')
scene(EP, 'two', ['a3', 'a4'], 'ira monty', tod='night', hold={'ira': 'passbook'})
cliffhanger(EP, ['a5'], 'monty ira', tod='night', hold={'monty': 'passbook'})
paheli(EP, 'i1', ['2,000 in the bank.', '500 in, 300 out.', 'How much', 'is left?'])
wakes(EP, 'c1')
teach(EP, 'lines', ['c2', 'b1', 'c3', 'b2'], [('c2', 'two thousand', bk(1, 0, '2,000'), None), ('b1', 'five hundred', bk(2, 1, '2,500'), '2,000 + 500 = 2,500'),
      ('c3', 'minus', bk(3, 2, '2,200'), 'Whose line is this?'), ('b2', 'school shoes', None, 'The shoes!')], music='wise')
teach(EP, 'solved', ['c4', 'b3'], [('c4', 0.0, bk(3, 9, '2,200'), None), ('c4', 'two hundred', None, '2,500 - 300 = 2,200'), ('c4', 'plus fifteen', bk(4, 3, '2,215'), '2,200 + 15 = 2,215')], who='chavanni monty ira')
scene(EP, 'mumma', ['b4', 'm1'], 'monty mumma', 'kitchen', music='playful', hold={'mumma': 'tiffin'})
teach(EP, 'kinds', ['c5', 'c6', 'b5'], [('c5', 0.05, ('versus', dict(left=('SAVINGS', 'jar', ('for keeping', 'earns interest', 'for families')), right=('CURRENT', 'shop', ('in and out all day', 'usually no interest', 'for businesses')))), None, 9.0),
      ('b5', 'one is a bed', None, 'A bed, and a railway station')], who='chavanni ira')
scene(EP, 'never', ['m2'], 'mumma ira', 'kitchen', hold={'mumma': 'passbook'}, reel=False)
scene(EP, 'pencil', ['n1', 'b6'], 'monty', tod='night', hold={'monty': 'passbook'}, music='finale')
scene(EP, 'snail', ['d1'], 'dheeru', tod='night', reel=False)
finish(EP, 'h1', ('w1', [('DEPOSIT', 'money you put in'), ('WITHDRAWAL', 'money you take out'), ('BALANCE', 'what is left now')]), 't1', 'z1', heart_hold={'monty': 'passbook'})
