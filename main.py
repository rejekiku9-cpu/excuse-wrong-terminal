'''Write the competition entry line to /output/entry.txt.'''

import os

text = 'It works on my machine — I pushed from the wrong terminal: the one where I\'d hot-fixed the typo at 5:59 p.m. before standup, then deleted the branch so nobody asks why prod had it and git didn\'t.'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(text)