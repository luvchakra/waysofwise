"""The Ways of Money, Advanced, Episode 2: What Does the Bank Do With My Money? (deposits become loans, the bank earns the
difference, reserves, the RBI, deposit insurance). Sums: 10 people x 1,000 = 10,000; borrower pays 10 on a hundred,
savers get 4, 6 left for the bank's costs (round numbers). Deposits are insured by law up to a limit (DICGC, RBI)."""
from mon.lesson import *

EP = episode('mon22', 'What Does the Bank Do With My Money?', "Hey! That's MY money he's walking out with!",
             'A bank lends your savings to others, keeps some ready, and pays you a little for the wait.',
             [('Class 10 Economics', 'Money and Credit: loans from banks'), ('Class 12 Economics', 'Money and Banking')])
lines(EP, [
    ('a1', 'narrator', '!kind', "On Monday, Monty put a thousand rupees in Bharosa Bank. He waved goodbye to it. Then he waited outside, just to be sure."),
    ('a2', 'kulfi', '!joy', "Monty! Look! The bank gave me ten thousand rupees!"),
    ('a3', 'monty', '!shock', "Ten thousand? But... my thousand is in there! Bhaiya, is that my money in your hand?"),
    ('a4', 'kulfi', 'happy', "Hmm. Maybe a little bit of it is."),
    ('a5', 'narrator', '!tense', "The bank had given his money away! And Monty needed it back on Friday, for the school trip. Would there be anything left?"),
    ('i1', 'ira', '!curious', "Today's riddle. The bank gives your money to someone else. And still, you can take it back any day. How?"),
    ('c1', 'chavanni', '!smug', "You thought your thousand was sleeping in a drawer? With a tiny blanket? Oh, Monty. Your money has a job!"),
    ('c2', 'chavanni', 'kind', "Ten people each put in a thousand rupees. That's ten thousand. Will all ten come to take it out on the very same day?"),
    ('b1', 'monty', 'thinking', "No. I need mine on Friday. Papa needs his at Diwali."),
    ('c3', 'chavanni', 'sure', "So the bank keeps some ready, for whoever comes. The rest, it lends to people who have a good plan."),
    ('k1', 'kulfi', '!proud', "I'm buying a freezer! No more melted kulfis in May."),
    ('b2', 'ira', 'question', "And what does the bank get?"),
    ('c4', 'chavanni', 'happy', "He pays the bank, say, ten rupees on every hundred. The bank pays you about four. The six in the middle pay for the guard, the lights, and the lady at the counter."),
    ('b3', 'monty', '!surprised', "So I'm helping Bhaiya buy a freezer, and I get paid for it?"),
    ('c5', 'chavanni', 'happy', "Exactly! And you didn't even have to get up."),
    ('n1', 'narrator', '!tense', "But on Thursday, a silly rumour ran through the colony. Bharosa Bank is empty! By noon, there was a long, long line."),
    ('b4', 'monty', '!scared', "Everybody wants their money today! What if it runs out?"),
    ('m1', 'mumma', '!kind', "Breathe, Monty. The Reserve Bank watches over all the banks, and can help them with cash. And our savings are insured by law, up to a limit."),
    ('b5', 'ira', 'thinking', "So it's only a problem if everyone gets scared at the same time."),
    ('n2', 'narrator', '!happy', "The manager paid every person who asked. Soon the line got bored, and went home. And on Friday, Monty got his thousand rupees."),
    ('b6', 'monty', '!joy', "Trip money! Thank you, bank. And Bhaiya, one kulfi, please. A very, very cold one!"),
    ('h1', 'narrator', '!kind', "Little one, the name on that bank is Bharosa. It means trust. A bank is really a big room full of people trusting each other, even though they've never met. Isn't that something?"),
    ('w1', 'chavanni', 'kind', "Money Words! Loan: money you borrow and pay back. Reserve: money kept ready. Reserve Bank: the bank that looks after all the banks."),
    ('t1', 'ira', '!excited', "Play bank at home! Collect ten buttons from your family. Lend seven, keep three ready. What happens if everyone wants theirs back?"),
    ('z1', 'chavanni', 'sure', "Your savings don't sleep. They go to work, and come home."),
])
F = lambda n: ('face', dict(name=n))
scene(EP, 'out', ['a1', 'a2'], 'monty kulfi', 'bank', hold={'kulfi': 'notes'}, music='playful')
scene(EP, 'mine', ['a3', 'a4'], 'monty kulfi', 'bank', hold={'kulfi': 'notes'})
cliffhanger(EP, ['a5'], 'monty', 'bank')
paheli(EP, 'i1', ['The bank gives', 'my money away.', 'How can I still', 'get it back?'], reel=False)
wakes(EP, 'c1')
teach(EP, 'ten', ['c2', 'b1', 'c3'], [('c2', 'Ten people', ('hundred', dict(parts=[('in the bank', 100, '#7fd0ff')])), '10 x 1,000 = 10,000'), ('c3', 'keeps some', ('hundred', dict(parts=[('kept ready', 25, '#ffd34a'), ('lent out', 75, '#9cf08a')])), 'Some ready, most at work')], music='wise')
scene(EP, 'freezer', ['k1'], 'kulfi monty', 'haat', hold={'kulfi': 'kulfi'}, reel=False)
teach(EP, 'middle', ['b2', 'c4', 'b3', 'c5'], [('b2', 0.0, ('row', dict(items=[(F('kulfi'), 'borrower'), ('bank', 'bank'), (F('monty'), 'saver')])), None), ('c4', 'ten rupees', ('row', dict(items=[(F('kulfi'), 'pays 10'), ('bank', 'keeps 6'), (F('monty'), 'gets 4')], op='→', shown=3)), '10 - 4 = 6 for the bank')], who='chavanni monty ira')
scene(EP, 'line', ['n1', 'b4'], 'cobbler weaver monty', 'bank', music='twist', tod='morning')
teach(EP, 'safe', ['m1', 'b5'], [('m1', 'Reserve Bank', ('row', dict(items=[(('sarkar', dict(text='RBI')), 'Reserve Bank'), ('bank', 'our bank'), (F('ira'), 'you')], op='→')), None, 2.5), ('m1', 'insured', None, 'Savings insured, up to a limit')], who='mumma monty ira')
scene(EP, 'paid', ['n2', 'b6'], 'monty kulfi', 'bank', hold={'monty': 'notes', 'kulfi': 'kulfi'}, music='finale', jump='monty')
finish(EP, 'h1', ('w1', [('LOAN', 'money you borrow and pay back'), ('RESERVE', 'money kept ready'), ('RESERVE BANK', 'looks after all the banks')]), 't1', 'z1', heart_hold={'monty': 'passbook'})
