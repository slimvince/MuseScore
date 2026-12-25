from pathlib import Path
D=Path(__file__).parent
def ed(f,a,b):
    t=(D/f).read_text(encoding='utf-8'); assert t.count(a)==1,(f,a); (D/f).write_text(t.replace(a,b),encoding='utf-8',newline='\n')
ed('grading.py','''# the record's short quality names and the .ours.json writer's; check_graders.py checks them on run 9's outputs
QUALITY = {"Maj": "Major", "Min": "Minor", "Dim": "Diminished", "Aug": "Augmented", "HDim": "HalfDiminished"}''',
'''# the record's quality names and the .ours.json writer's, which are coarser (the triad); check_graders.py checks them
QUALITY = {"Maj": "Major", "Dom7": "Major", "Maj7": "Major", "AugSixth": "Major", "Neapolitan": "Major", "Min": "Minor", "Min7": "Minor",
           "Dim": "Diminished", "Dim7": "Diminished", "HalfDim7": "HalfDiminished", "Aug": "Augmented", "Aug7": "Augmented",
           "AugMaj7": "Augmented"}''')
ed('check_graders.py','3. the quality names map one to one."""','3. every quality name of a reading has one name in the document (QUALITY; the document\'s are the triads\')."""')
ed('check_graders.py','all(QUALITY.get(a, a) in v for a, v in pairs.items())','all(QUALITY.get(a) in v for a, v in pairs.items())')
