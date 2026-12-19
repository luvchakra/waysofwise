"""Storybook narration for The Ways of Science, Season 1 (scripts only, not voiced yet).

Each entry: (id, role, text, shot, before)
  shot   = the shot in framework/stories/sciNN_*.py the line is added to
  before = the existing line id it plays before (None = start of the shot)
'c0' is the cold-open cliffhanger: a NEW shot named 'tease', placed right after
the shot given in TEASE_AFTER, before the series intro (same as Episode 2).
Heart-to-heart lines sit in the 'end' shot (Chipku at sunset), just before his last line;
the end() helper in sci/kit.py needs to accept extra lines for that when this is wired in.
Mood tags in [brackets] are eleven_v3 audio tags, as in Episode 2.
Episode 2's lines are copied from branch claude/project-thread-evl4fs (already voiced there).
"""

TEASE_AFTER = {
    'sci01': 'aai_calls', 'sci02': 'laddoos', 'sci03': 'shiny', 'sci04': 'mspans', 'sci05': 'gone',
    'sci06': 'ice_tray', 'sci07': 'bite', 'sci08': 'soggy', 'sci09': 'survey', 'sci10': 'moon',
}

N = {}

N['sci01'] = [
    ('n1', 'narrator', "[kind]Shall I tell you a story? It begins on a quiet afternoon in Gulmohar Society, where a girl called Mili had been building something secret all week.", 'reveal', None),
    ('c0', 'chipku', "[smug]A talking box. A laddoo on its face. And one very big question. [curious]Hmm... I think it's time I came down from this wall.", 'tease', None),
    ('n2', 'narrator', "[curious]Now, high up on the wall, behind the old tube light, somebody had heard every word.", 'chipku_in', None),
    ('n3', 'narrator', "[kind]Have you ever wondered what makes something alive? Mili had. And so the great test began. Seven signs of life, and one cardboard robot.", 'seven', None),
    ('n4', 'narrator', "[thinking]So Chipku crawled on to the next clue. What do you think it was?", 'food', None),
    ('n5', 'narrator', "[curious]The next sign was a sneaky one. Watch the lights very carefully.", 'sense', None),
    ('n6', 'narrator', "[thinking]Dabba added up all the points. Beep. Whirr. Beep.", 'score', None),
    ('n7', 'narrator', "[smug]But Gappu had found a bowl of dry chana. And he was very, very sure about them.", 'chana', None),
    ('n8', 'narrator', "[kind]That night, the chana sat quietly in their bowl of water. And while everyone slept, something wonderful began to happen.", 'timelapse', None),
    ('n9', 'narrator', "[kind]Dabba went quiet for a moment. Have you ever felt a little bit different from everyone else? Dabba did, just then.", 'non_living', None),
    ('n10', 'narrator', "[kind]And here is a little secret, my friend. Being loved doesn't depend on what you're made of. Dabba is made of cardboard, and he is loved. And so are you.", 'end', None),
    ('n11', 'narrator', "[joy]Now it's your turn, little scientist. Are you ready?", 'try', None),
]

N['sci02'] = [
    ('n1', 'narrator', "[kind]Sunday morning in Gulmohar Society. The kitchen smelled of ghee and sugar, and Gappu had a very big plan.", 'laddoos', None),
    ('c0', 'chipku', "[smug]Laddoo for breakfast, lunch AND dinner? [curious]Hmm... somebody is in for a big surprise.", 'tease', None),
    ('n2', 'narrator', "[curious]High up on the kitchen wall, behind the old tube light, somebody was listening.", 'chipku_in', None),
    ('n3', 'narrator', "[kind]So, one team at a time, the plate began to fill.", 'team1', None),
    ('n4', 'narrator', "Dabba rolled a little closer. The plate needed one more helper.", 'roughage', None),
    ('n5', 'narrator', "[excited]Now Mili had an idea.", 'build', None),
    ('n6', 'narrator', "[joy]One by one, the bowls filled up. Yellow, green, white and brown. A rainbow, on a plate.", 'plate_done', None),
    ('n7', 'narrator', "[smug]But Gappu was not ready to give up. He had a secret weapon. A packet of chips.", 'chips', None),
    ('n8', 'narrator', "[curious]Gappu rubbed a chip on the paper, and held it up to the window.", 'rub', None),
    ('n9', 'narrator', "[thinking]Everyone stared at the shiny patch, and thought very hard.", 'cooked', None),
    ('n10', 'narrator', "[kind]That afternoon, the kitchen became a little science lab.", 'try', None),
    # NEW (not voiced yet), for Kunal's "heart to heart" ask:
    ('n11', 'narrator', "[kind]You know, food is how we look after ourselves. And it's how the people who love us look after us too. So the next time Aai makes dal, maybe say thank you.", 'end', None),
]

N['sci03'] = [
    ('n1', 'narrator', "[kind]Shall I tell you about the day Gappu tried to stick a magnet on a robot? It was a Saturday morning, and the fridge magnet gave him a brand new idea.", 'stick', None),
    ('c0', 'chipku', "[smug]A shiny steel head, and the magnet still falls off? [curious]Hmm... I know a secret about that tiffin.", 'tease', None),
    ('n2', 'narrator', "[curious]Up on the wall, a pair of clever little toes began to tap.", 'chipku_in', None),
    ('n3', 'narrator', "[excited]So out came the big magnet from Dabba's toolbox, and the great magnet hunt began. What do you think will stick?", 'hunt_on', None),
    ('n4', 'narrator', "[thinking]Gappu stared at Aai's key. It was shiny. It was metal. So why wouldn't it stick? Have you ever been sure about something, and then been surprised?", 'not_iron', None),
    ('n5', 'narrator', "[kind]Then a second magnet came out of the toolbox. And now things got really interesting.", 'poles', None),
    ('n6', 'narrator', "[curious]Mili slid one magnet, slowly, slowly, towards the other...", 'push', None),
    ('n7', 'narrator', "[thinking]But the biggest surprise was still waiting. And all it needed was a piece of thread.", 'hang', None),
    ('n8', 'narrator', "[curious]The magnet turned, and wobbled, and slowly, slowly, came to a stop.", 'settles', None),
    ('n9', 'narrator', "[kind]Long, long ago, sailors on wide blue seas, far from home, watched a magnet do exactly the same thing. And it showed them the way back.", 'compass', None),
    ('n10', 'narrator', "[kind]You see, some things pull together, and some things push apart. Magnets are like that. And sometimes, so are brothers and sisters.", 'end', None),
    ('n11', 'narrator', "[joy]Now, little scientist, would you like to make your very own compass?", 'try', None),
]

N['sci04'] = [
    ('n1', 'narrator', "[kind]Do you know that feeling, when you are sure you've grown taller? Gappu knew it. On the first day of the month, he stood very, very straight.", 'taller', None),
    ('c0', 'chipku', "[smug]Five spans tall, AND less than four? [curious]Hmm... one of these hands is telling a fib. Or maybe both.", 'tease', None),
    ('n2', 'narrator', "[curious]On the wall, someone with a very long tail had been counting too.", 'chipku_in', None),
    ('n3', 'narrator', "[kind]Long, long ago, before rulers and measuring tapes, people measured with the only things they always carried. Their own bodies.", 'body', None),
    ('n4', 'narrator', "[excited]Mili ran to Aai's sewing box, and came back with the long yellow measuring tape.", 'tape', None),
    ('n5', 'narrator', "[curious]Mili bent down, looked straight at the tape, and read the number very carefully.", 'reading', None),
    ('n6', 'narrator', "[kind]Gappu held his breath. Had he really grown? What do you think?", 'recorded', None),
    ('n7', 'narrator', "[smug]But Gappu was not finished. He had spotted someone else to measure.", 'wiggly', None),
    ('n8', 'narrator', "[thinking]Rulers are straight. Tails are not. This needed a cleverer plan.", 'thread', None),
    ('n9', 'narrator', "[curious]Mili pulled the thread straight along the ruler, and found the mark.", 'eleven', None),
    ('n10', 'narrator', "[kind]And here is something to remember. Every one of us grows at our own speed. Big or small, a centimetre or ten, every bit of you counts.", 'end', None),
    ('n11', 'narrator', "[joy]Now, how tall are you today, little scientist? Let's find out.", 'try', None),
]

N['sci05'] = [
    ('n1', 'narrator', "[kind]Have you ever jumped in a puddle after the rain? The rain had just stopped in Gulmohar Society, and it had left behind a perfect one.", 'race', None),
    ('n2', 'narrator', "[curious]Gappu ran home to fix his boat's paper sail. But when he came back, after lunch...", 'gone', None),
    ('c0', 'chipku', "[smug]A stolen puddle! [curious]Hmm... I saw who did it. And it's still up there, shining.", 'tease', None),
    ('n3', 'narrator', "[curious]On the warm wall above the gate, a lizard was sunbathing. And he looked very, very innocent.", 'drank', None),
    ('n4', 'narrator', "[kind]Mili looked up at the washing line, where the morning's clothes were flapping in the breeze.", 'clothes', None),
    ('n5', 'narrator', "[thinking]Gappu frowned. If water could vanish into the air... could it ever come back?", 'nimbu', None),
    ('n6', 'narrator', "[curious]Aai set down a glass of cold nimbu paani. A few minutes later, something strange happened to it.", 'sweat', None),
    ('n7', 'narrator', "[excited]Then Mili opened the freezer door. Brrr!", 'ice', None),
    ('n8', 'narrator', "[kind]That evening, they lay on the terrace, and watched the clouds drift by. Have you ever found a shape in a cloud?", 'sky', None),
    ('n9', 'narrator', "[curious]Far above, the clouds grew darker, and heavier, and fuller.", 'rain', None),
    ('n10', 'narrator', "[kind]So nothing is ever really lost, my friend. Like the puddle, some things go away for a while, and come back in a new way. A friend who moves away can come back as a phone call, or a letter, or a big hug next summer.", 'end', None),
    ('n11', 'narrator', "[joy]Now it's your turn. Shall we race two hankies?", 'try', None),
]

N['sci06'] = [
    ('n1', 'narrator', "[kind]Do you like bath time? Gappu didn't. The bucket was full, the water was steaming, and Gappu was not happy at all.", 'freezing', None),
    ('c0', 'chipku', "[smug]One bucket. Two answers. [curious]Hmm... I think somebody's hand is telling a little fib.", 'tease', None),
    ('n2', 'narrator', "[curious]From his warm spot by the tube light, Chipku had heard every word.", 'chipku_in', None),
    ('n3', 'narrator', "[excited]Out came three steel bowls, a jug of warm water, and the ice tray.", 'bowls', None),
    ('n4', 'narrator', "[thinking]Twenty-eight. Twenty-nine. Thirty!", 'thirty', None),
    ('n5', 'narrator', "[thinking]Mili looked at Gappu's two hands. Same boy. Same water. Two answers. What do you think was going on?", 'cant_fool', None),
    ('n6', 'narrator', "[kind]Aai came in with the little thermometer from the medicine box.", 'clinical', None),
    ('n7', 'narrator', "[curious]Then Gappu asked a question that nobody in the house had ever asked before.", 'your_temp', None),
    ('n8', 'narrator', "[kind]Chipku scurried back up the wall, to his favourite spot in the whole house.", 'tube', None),
    ('n9', 'narrator', "[kind]Sometimes our feelings fool us too, just like Gappu's hands. When that happens, it's good to stop, check, and ask someone you love.", 'end', None),
    ('n10', 'narrator', "[smug]And when the three-bowl test was over, there was only one thing left to do...", 'try', None),
]

N['sci07'] = [
    ('n1', 'narrator', "[kind]It was lunchtime in Gulmohar Society. Hot dal, hot rice, and a very hungry Gappu took a very big bite.", 'bite', None),
    ('c0', 'chipku', "[curious]One tiny stone, hiding in a whole pot of dal? [smug]Hmm... I know a grandmother's trick for that.", 'tease', None),
    ('n2', 'narrator', "[curious]Up on the kitchen wall, Chipku had been watching Aai cook all morning.", 'chipku_in', None),
    ('n3', 'narrator', "[kind]Aai poured a heap of uncooked dal onto a big steel plate. Can you spot the stones?", 'pick', None),
    ('n4', 'narrator', "[kind]Up on the terrace, the wind was blowing. Aai lifted the soop up high, and let the rice fall, slowly.", 'winnow', None),
    ('n5', 'narrator', "[thinking]Back in the kitchen, Gappu had a harder question.", 'muddy', 'g3'),
    ('n6', 'narrator', "[kind]Tick, tock. Tick, tock. One whole hour later...", 'muddy', 'g4'),
    ('n7', 'narrator', "[kind]By now it was four o'clock. Chai time.", 'chai', None),
    ('n8', 'narrator', "[kind]The plate sat in the hot sun, all day long. What do you think was left behind?", 'sunny', None),
    ('n9', 'narrator', "[kind]Every grandmother you know is a little bit of a scientist. Next time you're in the kitchen, watch closely. And say thank you.", 'end', None),
    ('n10', 'narrator', "[joy]Now, little scientist, shall we make some muddy water? Just to watch, not to drink!", 'try', None),
]

N['sci08'] = [
    ('n1', 'narrator', "[kind]Do you love the first rain of the year? It was the first week of the monsoon in Gulmohar Society. Dark clouds rolled over the rooftops, and Dabba was out in the garden.", 'clouds', None),
    ('c0', 'chipku', "[curious]A cardboard robot, in the rainy season? [smug]Hmm... this family is going to need a tailor.", 'tease', None),
    ('n2', 'narrator', "[curious]Up on the dry kitchen wall, Chipku shook a raindrop off his tail.", 'chipku_in', None),
    ('n3', 'narrator', "[excited]Soon the floor was covered with things. Newspaper, a cotton cloth, a plastic sheet, a piece of foil, and some butter paper. Which one would you choose?", 'drops', None),
    ('n4', 'narrator', "[thinking]Dabba looked down at his soggy corner. Staying dry was not enough.", 'light', None),
    ('n5', 'narrator', "[kind]Mili cut, and folded, and taped. Gappu held the tape. Mostly.", 'tada', None),
    ('n6', 'narrator', "[thinking]Dabba twirled in his new raincoat. But Gappu was thinking very hard.", 'why_card', None),
    ('n7', 'narrator', "[kind]You know, people are a bit like materials. Everybody is good at something. Maybe you're good at drawing, or running, or making friends laugh. That's your special job.", 'end', None),
    ('n8', 'narrator', "[kind]Outside, the rain kept falling. And inside, a robot in a raincoat watched it, warm and dry.", 'try', None),
]

N['sci09'] = [
    ('n1', 'narrator', "[kind]Have you ever looked closely at a garden? The Gulmohar Society garden was full of green. Green bushes, green grass, green trees. And Mili had a clipboard.", 'survey', None),
    ('c0', 'chipku', "[smug]Just green, they say. [curious]Hmm... wait till they see what one little leaf can tell them.", 'tease', None),
    ('n2', 'narrator', "[curious]High in the branches of the old gulmohar tree, somebody was on holiday.", 'chipku_in', None),
    ('n3', 'narrator', "[kind]Chipku scampered down the trunk, and led them along the garden path.", 'herb', None),
    ('n4', 'narrator', "[thinking]But stems were only the beginning.", 'net', None),
    ('n5', 'narrator', "[smug]Chipku puffed up his chest. He was about to do something no lizard had ever done before. Do you think he can?", 'trick', None),
    ('n6', 'narrator', "[excited]Very gently, with a little trowel, they loosened the soil, and pulled.", 'pull', None),
    ('n7', 'narrator', "[kind]Gappu looked around the garden. Suddenly, it wasn't just green any more.", 'family', None),
    ('n8', 'narrator', "[kind]Every plant has a family. And so do you. Your family, your friends, your neighbours. When you know where you come from, you know a lot about who you are.", 'end', None),
    ('n9', 'narrator', "[joy]Now, little scientist, shall we go on a leaf hunt?", 'try', None),
]

N['sci10'] = [
    ('n1', 'narrator', "[kind]This is the last story of the season, so come and sit close. It was a warm night in Gulmohar Society. The fans were whirring, the TV was on, and then... click.", 'powercut', None),
    ('n2', 'narrator', "[kind]Up on the terrace, the air was cool, and the sky was dark and wide. And there, above the water tank, was the Moon.", 'moon', None),
    ('c0', 'chipku', "[smug]The Moon is following Gappu? [curious]Hmm... then tonight, let's see if it can keep up.", 'tease', None),
    ('n3', 'narrator', "[curious]From the edge of the water tank, a familiar little voice called out.", 'walk', None),
    ('n4', 'narrator', "[thinking]But Mili was still looking up. Something about the Moon was bothering her.", 'shape', None),
    ('n5', 'narrator', "[kind]Slowly, slowly, Mili walked the laddoo moon in a circle around Gappu's head.", 'phases', None),
    ('n6', 'narrator', "[kind]Then the torch went off. And one by one, the stars came out to play. Have you ever tried to count them?", 'stars', None),
    ('n7', 'narrator', "[curious]Gappu's eyes went wide. He had heard about north before. Do you remember where?", 'north', None),
    ('n8', 'narrator', "[kind]The Moon isn't following you, little one. But the people who love you are always with you, near or far. Whenever you see the Moon, remember that.", 'end', None),
    ('n9', 'narrator', "[kind]It was the last question of the season. And the Why Diary had never been so full.", 'try', None),
]
