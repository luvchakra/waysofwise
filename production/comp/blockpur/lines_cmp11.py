"""Every spoken line of The Ways of Computers, Intermediate episode 1, in order: (line id, who, text).

Text in [brackets] is an Eleven v3 audio tag and never shows on screen. The lines were recorded in long takes
(takes.json, one voice per take) and cut with cut_takes.py. "tw" and "so" are shared by every episode (voices/common/).
"""
LINES = [
    ('n1', 'narrator', "One evening, every light in Blockpur began to blink. On. Off. Off. On. On."),
    ('c1', 'chutki', "Bhaiya, the whole town is winking at us!"),
    ('p1', 'pixel', "That's not winking. Someone is sending us a message!"),
    ('cz', 'kabir', "[worried] It's getting faster! What if it's a warning?"),
    ('n2', 'narrator', "Nobody could read it. So Kabir drew five boxes on the ground, one for each blink."),
    ('k1', 'kabir', "On is one. Off is zero. But that's only two signs. How can they say anything?"),
    ('p2', 'pixel', "Give every light a value. Sixteen, eight, four, two, one. Now add up only the ones that are on."),
    ('c2', 'chutki', "Sixteen, and two, and one... nineteen!"),
    ('k2', 'kabir', "And the nineteenth letter is S! The numbers are letters!"),
    ('n3', 'narrator', "Light by light, letter by letter, the secret message came out."),
    ('c3', 'chutki', "S, N, A, C, K, S. Snacks?!"),
    ('n4', 'narrator', "Up on the hill stood one hungry Oont with a torch, looking very pleased with himself."),
    ('k3', 'kabir', "[laughing] So every song, and every photo, and every game..."),
    ('p3', 'pixel', "...is a long, long line of ones and zeros. It's called binary!"),
    ('x1', 'pixel', "Each one or zero is called a bit. And eight bits make a byte!"),
    ('x2', 'kabir', "So with eight lights, I can count all the way up to... two hundred and fifty-five!"),
    ('x3', 'chutki', "How many snacks is that?"),
    ('x4', 'jeebo', "Jee! Sending two hundred and fifty-five samosas!"),
    ('nh', 'narrator', "Just on and off, and together they build a whole world. Your small steps are like that too, little one. One page, one try, one kind word. Tonight, can you show your age on five fingers? Up is one, down is zero."),
    ('tw', 'pixel', "Tech Words!"),
    ('so', 'mausa', "This was The Ways of Computers."),
]
