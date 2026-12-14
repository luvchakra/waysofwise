"""The Ways of Computers, Season 1 Episode 1: Is the Computer Clever?

Script: /mnt/project-files/waysofwise-computers/s1e01-is-the-computer-clever.md (Computers channel).
Each shot names a set, who stands where, and a list of steps:
  ('say', who, text)          a spoken line. [mood] tags shape the voice (comp/voices.py MOODS) and never show.
                              ALL-CAPS words stay in caps on screen and are spoken as normal words.
  ('beat', name, seconds)     a moment with no words (an action and its sound, see render.py BEATS).
Line ids are their order in this file (l01, l02, ...), so add new lines at the end of a shot, not in the middle,
or the voice files are simply made again.
"""

ID = 'cmp01'
SERIES = 'The Ways of Computers'
TITLE = 'Is the Computer Clever?'
NUGGET = 'A computer is super fast, not super smart. The smart part is the instructions.'
SOURCE = ['Find this in your school books',
          'Class 9 Computer Applications, Unit 1:',
          'Basics of Information Technology (computer systems)',
          'Also in most Class 1 to 3 computer books']

SHOTS = [
    # 1. Cold open: Fix-It Point, back room, after school
    dict(set='room', cast={'chutki': 'monitor', 'kabir': 'desk', 'billo': 'router'}, steps=[
        ('say', 'chutki', '[excited]Computer-ji! Make me a gulab jamun. Please. Big one.'),
        ('beat', 'cursor', 1.4),
        ('say', 'chutki', '[question]Computer-ji? Hello? [excited]GULAB JAMUN!'),
        ('say', 'kabir', "[sarcastic]Chutki, it's not a halwai."),
        ('beat', 'typing', 3.2),
        ('say', 'chutki', '[shock]It did that in no time! [excited]Bhaiya, the computer is a GENIUS!'),
        ('say', 'kabir', "[thinking]Then why can't it make a gulab jamun?"),
    ]),
    # 2. Bug Board
    dict(set='board', cast={'kabir': 'board'}, steps=[
        ('beat', 'bugpin', 1.2),
        ('say', 'kabir', '[curious]Bug number one. Is a computer clever? Or is it just fast?'),
    ]),
    dict(set='title', cast={}, steps=[('beat', 'title', 3.6)]),
    # 3. Inside view: Mausa-ji
    dict(set='room', cast={'chutki': 'left', 'kabir': 'right', 'mausa': 'cabinet', 'billo': 'router'}, steps=[
        ('beat', 'scratch', 1.6),
        ('say', 'mausa', '[sarcastic]Clever? Fast? Children, please. I am trying to nap in here.'),
        ('say', 'chutki', '[joy]A mouse! A real mouse with a computer mouse!'),
        ('say', 'mausa', '[proud]Correct. They named it after me. You may call me Mausa-ji.'),
        ('say', 'kabir', "[question]Because you're a mouse?"),
        ('say', 'mausa', "[sure]Because I'm FAMILY. I have lived inside this computer since the days of the floppy disk. "
                         "I've seen every wire. [excited]Chalo, andar chalte hain!"),
    ]),
    dict(set='screen', cast={'pixel': 'screen'}, steps=[
        ('beat', 'flicker', 1.4),
        ('say', 'pixel', "[excited]Hiii! I'm Pixel! I live in the screens. Press Start!"),
    ]),
    # Inside the computer: the city
    dict(set='city', cast={'mausa': 'city_left', 'pixel': 'city_right'}, steps=[
        ('say', 'mausa', '[kind]Every computer does three jobs. Job one: input. Something goes IN.'),
        ('say', 'pixel', '[joy]Like Kabir typing numbers! Blip!'),
        ('say', 'mausa', '[sure]Job two: process. The computer works on it, following its instructions. Like a recipe.'),
        ('say', 'pixel', "[excited]That's the big building in the middle! The processor! "
                         "It does billions of tiny steps every second. Zoom zoom zoom!"),
        ('say', 'mausa', '[sure]Job three: output. The answer comes OUT, on the screen, or from the speaker, or on paper.'),
    ]),
    dict(set='room', cast={'chutki': 'left', 'kabir': 'right', 'mausa': 'desk_top', 'billo': 'router'}, steps=[
        ('say', 'chutki', '[thinking]In... work... out. Like my tummy! Gulab jamun goes in...'),
        ('say', 'kabir', '[disgusted]Chutki, NO.'),
        ('say', 'mausa', "[kind]And sometimes there's a job four: storage. Keeping things to use later."),
    ]),
    # Human computer, at the shop counter
    dict(set='counter', cast={'chutki': 'c_left', 'kabir': 'c_mid', 'mausa': 'c_counter', 'pixel': 'c_screen'}, steps=[
        ('say', 'kabir', "[curious]So let's test it. Chutki, we'll BE a computer. No machine."),
        ('say', 'kabir', "[sure]Chutki, you're the input. Give me two numbers."),
        ('say', 'chutki', '[excited]Seven! And... eight!'),
        ('say', 'kabir', '[sure]I\'m the processor. My instruction says: add them. Fifteen.'),
        ('say', 'pixel', "[joy]And I'm the output! Ta-daaa!"),
        ('say', 'mausa', "[kind]And Chacha's bill book is storage. Write it down, so we remember tomorrow."),
        ('say', 'chutki', '[question]So now say: make me a gulab jamun!'),
        ('say', 'kabir', "[thinking]I can't. My instruction only says \"add\"."),
        ('say', 'mausa', '[sure]Exactly! A computer is super fast, not super smart. It only does what its instructions say. '
                         'The smart part is the instructions, and people write those.'),
        ('say', 'pixel', "[disappointed]Uh-oh. Glitch! I can't make gulab jamun either. I don't even have a mouth."),
        ('say', 'mausa', '[proud]Fun fact. Long ago, "computer" was a job! People sat at desks and did sums all day. '
                         'They were called computers.'),
        ('say', 'kabir', "[surprised]So I'm a computer?"),
        ('say', 'mausa', '[sarcastic]A slow one. With homework.'),
    ]),
    # 4. The twist
    dict(set='counter', cast={'chutki': 'c_left', 'kabir': 'c_mid', 'rafiq': 'c_right', 'pixel': 'c_screen', 'mausa': 'c_counter'}, steps=[
        ('beat', 'chai', 1.0),
        ('say', 'rafiq', '[kind]You think this old machine is the only computer here?'),
        ('say', 'chutki', "[surprised]Chacha's phone!"),
        ('beat', 'spot_phone', 0.5),
        ('say', 'chutki', '[excited]The billing machine!'),
        ('beat', 'spot_billing', 0.5),
        ('say', 'chutki', '[joy]The TV at the chai stall!'),
        ('beat', 'spot_tv', 0.6),
        ('say', 'kabir', '[thinking]They all take input, process it and give output...'),
        ('say', 'pixel', "[excited]Computers everywhere! The washing machine, the traffic light, Nani's microwave..."),
    ]),
    dict(set='room', cast={'chutki': 'left', 'kabir': 'right', 'mausa': 'desk_top', 'billo': 'keyboard', 'pixel': 'monitor_px'}, steps=[
        ('beat', 'catwalk', 2.6),
        ('say', 'pixel', '[shock]AAH! Cat input!'),
        ('say', 'mausa', '[scared]Billo!'),
        ('beat', 'dive', 0.8),
        ('say', 'mausa', '[sure]Even a cat can give input. That does NOT make the cat clever!'),
    ]),
    # 5. Tech Words
    dict(set='words', cast={'pixel': 'words'}, steps=[
        ('say', 'pixel', '[excited]Tech Words!'),
        ('say', 'pixel', '[sure]Input: what goes into a computer.'),
        ('say', 'pixel', '[sure]Process: the work it does by following instructions.'),
        ('say', 'pixel', '[sure]Output: what comes out.'),
        ('beat', 'hold', 0.8),
    ]),
    # 6. Try it at home
    dict(set='counter', cast={'chutki': 'c_left', 'kabir': 'c_mid'}, steps=[
        ('say', 'kabir', '[excited]Play Human Computer! One person is the input and calls out two numbers. '
                         '[sure]One is the processor and follows ONE rule, like "add" or "double it". '
                         'One is the output and shouts the answer. [excited]Then swap!'),
        ('say', 'chutki', '[joy]And nobody asks for gulab jamun.'),
        ('beat', 'pause', 0.5),
        ('say', 'chutki', '[small]Okay, ONE time.'),
    ]),
    # 7. Syllabus card and sign-off
    dict(set='source', cast={'mausa': 'card'}, steps=[
        ('beat', 'card', 2.0),
        ('say', 'mausa', '[sure]A computer is super fast, not super smart. [kind]Think step by step. '
                         'This was The Ways of Computers.'),
        ('beat', 'end', 2.4),
    ]),
]


def lines():
    """[(line id, speaker, text)] in order."""
    out = []
    for s in SHOTS:
        for st in s['steps']:
            if st[0] == 'say':
                out.append((f'l{len(out) + 1:02d}', st[1], st[2]))
    return out
