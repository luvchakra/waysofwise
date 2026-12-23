"""Advanced 2: modal verbs. For one hour, Bittu is the station master."""
from eng.kit import *

EP = story('eng22', 'Could, Should, Must',
           nugget='Must pushes. Could opens the door!',
           sub='Must: a rule. Should: advice. Could: a polite ask or a choice. May: permission. Might: perhaps.',
           quotes=[('Modal verbs', 'Class 7 English (Poorvi), "Three Days to Appreciation"; Class 8, "Wisdom Paves the Way"'),
                   ('Modals', 'Class 10 English, grammar')])

scene(EP, 'cold', [
    ('narrator', 'For one whole hour, Nanu made Bittu the station master.'),
    ('bittu', '{proud_point_up} [shouting] You must stand straight! You must sing! And you must give me a laddoo!'),
    ('aunty', '{shock_hips} [gasps] Must I, indeed?'),
], cast='bittu aunty nanu', music='playful', sfx=[(1, -0.3, 'toot')], panel=[(1, flip('MUST!', 'MUST!', 'MUST!', head='BITTU SAYS', mood='cancelled', wobble=1.0))])
scene(EP, 'cliffhanger', [
    ('narrator', 'One by one, the passengers picked up their bags, and walked away. What was wrong with his words?'),
], cast='bittu', view='board', music='twist', act=dict(expr=dict(bittu='worried')))
series_intro(EP)
scene(EP, 'must', [
    ('bittu', '{worried_shrug} But you say must all the time, Nanu!'),
    ('nanu', '{kind_give} Only for danger. You must stay behind the yellow line. Must is heavy. I carry it carefully.'),
    ('rumi', '{joy_point_up} Should is lighter. That is advice. You should carry water.'),
    ('myna', 'Could is lighter still. You could sit by the window. The choice is yours.'),
], cast='rumi bittu nanu myna', view='board', music='calm',
    panel=[(0, pic('rulebook', words=(('MUST', 'a rule'),))), (2, pic('rulebook', words=(('MUST', 'a rule'), ('SHOULD', 'advice')))),
           (3, pic('rulebook', words=(('MUST', 'a rule'), ('SHOULD', 'advice'), ('COULD', 'a choice'))))])
more(EP, 'smile', [
    ('bittu', '{thinking_chin} But if I say could, what if they say no?'),
    ('nanu', '{kind_give} Then they have said no. And you are both still friends.'),
    ('rumi', '{kind_give} And if you say must, they may do it. But they will not sit next to you at lunch.'),
    ('bittu', '{shock_give} I like it when people sit next to me at lunch!'),
], cast='rumi bittu nanu', music='home', panel=flip('COULD YOU?', head='THEY CAN CHOOSE'))
more(EP, 'weigh', [
    ('narrator', 'Then Nanu brought out the old luggage scale, and he said, let us weigh your words.'),
    ('nanu', '{smug_give} Put a must on it, Rumi.'),
    ('rumi', '{joy_point_up} You must wear your seat belt! Clonk. Oh, that is a heavy one.'),
    ('bittu', '{thinking_fist} You must give me a laddoo?'),
    ('nanu', '{joy_give} [laughs] Look, the needle did not even move. That one was only a wish, dressed up as a rule.'),
    ('bittu', '{worried_shrug} It was a very big wish.'),
], cast='rumi bittu nanu', view='board', music='playful', sfx=[(2, 3.0, 'thud'), (3, 1.8, 'boing')],
    panel=[(1, flip('MUST', head='HEAVY')), (2, flip('MUST WEAR', 'A SEAT BELT', head='A RULE')), (4, flip('I WISH FOR', 'A LADDOO', head='A WISH'))])
more(EP, 'can', [
    ('rumi', '{curious_chin} What about can? I use can all day long.'),
    ('myna', 'Can is about what you are able to do, dear. I can fly. Bittu can whistle.'),
    ('bittu', '{proud_hips} I can eat nine laddoos!'),
    ('nanu', '{kind_give} You can, child. The question is whether you should.'),
    ('bittu', '{thinking_chin} [quietly] After six, I should stop. After seven, I must sit down.'),
], cast='rumi bittu nanu myna', view='board', music='playful', sfx=[(4, 3.4, 'boing')],
    panel=[(0, flip('CAN', 'able to', head='AND THIS?')), (3, flip('CAN I?', 'SHOULD I?', head='TWO QUESTIONS'))])
scene(EP, 'may', [
    ('rumi', '{curious_give} And may asks at the door. May I come in?'),
    ('nanu', '{thinking_chin} And might only wonders. It might rain tonight.'),
], cast='rumi bittu nanu', view='board', panel=pic('rulebook', words=(('MAY', 'permission'), ('MIGHT', 'perhaps'))))
more(EP, 'practice', [
    ('rumi', '{kind_give} Let us practise, Bittu. I am a passenger. I have a heavy bag, and I am standing in the wrong place.'),
    ('bittu', '{thinking_give} You must... no. Wait. You might like to stand here. It is nearer the door.'),
    ('rumi', '{joy_give} And now I want to help you!'),
    ('bittu', '{shock_up} It is magic! I said less, and you did more!'),
    ('narrator', 'He took off the big cap, and he looked inside it, to see if the magic was kept in there.'),
], cast='rumi bittu', music='discovery', sfx=[(3, 0.2, 'ding')], panel=[(0, flip('MUST?', 'MIGHT?', head='CHOOSE')), (1, flip('YOU MIGHT LIKE', 'TO STAND HERE', head='GENTLE', mood='happy'))])
more(EP, 'bench', [
    ('nanu', '{kind_give} There is one more job. The people whom you shouted at are sitting behind the tea stall.'),
    ('bittu', '{worried_fist} All of them? Must I go?'),
    ('nanu', '{kind_relax} No, child. You could.'),
    ('narrator', 'Bittu looked at that small word for a long time. Then he picked up the cap, and he walked over, all by himself.'),
    ('bittu', '{worried_pray} I am sorry that I shouted. Would you like to come back? I could carry something.'),
], cast='bittu nanu', music='calm', sfx=[(3, 4.4, 'footsteps')], panel=flip('YOU COULD', head='YOUR CHOICE'))
scene(EP, 'again', [
    ('bittu', '{happy_wave} Could you please stand back? You should hold her hand, there is a step.'),
    ('aunty', '{joy_give} [warmly] What a gentleman! Of course, sir.'),
    ('bittu', '{angry_point_r} Chompu! You must not cross that line!'),
    ('nanu', '{proud_give} Ah. Now that is a proper must.'),
], cast='bittu aunty nanu', music='triumph', sfx=[(2, 1.8, 'bleat'), (3, 0.2, 'whistle')])
more(EP, 'after', [
    ('narrator', 'And the bench filled up again, one bag at a time. A small girl sat down right next to him.'),
    ('bittu', '{joy_give} [whispers] Nanu! I did not tell her to sit there. She just did.'),
    ('nanu', '{kind_relax} [whispers] I know, child. That is how you can tell that it worked.'),
], cast='bittu nanu', music='calm', panel=flip('THANK YOU', 'SIR', head='PLATFORM 1', mood='happy'))
scene(EP, 'quiz', [
    ('myna', 'Your turn. There is a crumb of paper on his beard. He must have eaten it, or he should have eaten it?'),
    ('rumi', '{joy_cheer} He must have! Must also means, I am almost sure.'),
], cast='rumi myna', view='board', gap=1.8, music='playful', sfx=[(1, -0.2, 'ding')],
    panel=[(0, flip('HE ... HAVE', 'EATEN IT!', head='YOUR TURN')), (1, flip('HE MUST HAVE', 'EATEN IT!', head='ALMOST SURE', mood='happy'))])
more(EP, 'cap', [
    ('nanu', '{proud_give} The hour is over, station master. You may give me back my cap.'),
    ('bittu', '{worried_pray} May I keep it for five more minutes? Please?'),
    ('rumi', '{joy_point_up} He said may! And please! In the same sentence!'),
    ('nanu', '{joy_give} [laughs] Then you may keep it until the last train has gone.'),
], cast='rumi bittu nanu', music='home', tod='sunset', sfx=[(3, 0, 'bell')], panel=flip('MAY I?', 'PLEASE?', head='THANK YOU', mood='happy'))
scene(EP, 'heart', [
    ('narrator', 'Heavy words push, little one, and gentle words open doors. Is there a must in your house today '
                 'that you could turn into a could?'),
], cast='rumi bittu nanu', music='wise', tod='sunset', panel=flip('COULD YOU,', 'PLEASE?', head='GENTLE WORDS'), post=0.8)
ending(EP, 'sunset')
