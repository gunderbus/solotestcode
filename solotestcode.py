import random

chordProg = input("What is the chord progression? (for example, input something like 251) >> ")
key = input("what key is it in? >> ")
measure = 4

def note_in_key(key, degree):
    sharp_scale = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    flat_scale  = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
    flat_keys = ["F", "Bb", "Eb", "Ab", "Db", "Gb", "Cb"]

    chromatic = flat_scale if key in flat_keys else sharp_scale
    start_index = chromatic.index(key)

    major_steps = [2, 2, 1, 2, 2, 2, 1]

    scale = [key]
    idx = start_index
    for step in major_steps:
        idx = (idx + step) % 12
        scale.append(chromatic[idx])

    return scale[degree - 1]

solo = []

for _ in range(measure):
    subDiv = random.randint(1, 8)
    for _ in range(subDiv):
        note = random.randint(1, 7)
        solo.append(str(subDiv) + note_in_key(key, note))

print(solo)
