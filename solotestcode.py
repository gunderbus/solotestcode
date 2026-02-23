import random
chordProg = input("What is the chord progression? (for example, input something like 251) >> ")
key = input("what key is it in? >> ")
measure = 4

def note_in_key(key, degree):
    # Order of notes with sharps
    sharp_scale = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

    # Order of notes with flats
    flat_scale  = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]

    # Keys that use flats
    flat_keys = ["F", "Bb", "Eb", "Ab", "Db", "Gb", "Cb"]

    # Pick correct chromatic scale
    chromatic = flat_scale if key in flat_keys else sharp_scale

    # Find tonic index
    start_index = chromatic.index(key)

    # Major scale intervals (whole, whole, half, whole, whole, whole, half)
    major_steps = [2, 2, 1, 2, 2, 2, 1]

    # Build major scale
    scale = [key]
    idx = start_index
    for step in major_steps:
        idx = (idx + step) % 12
        scale.append(chromatic[idx])

    # degree 1–7 → scale[0–6]
    return scale[degree - 1]

solo = []

for each in measure:
    subDiv = random.randint(1,8)
    for each in subDiv:
        note = random.randint(1,8)
        solo.append(str(subDiv)+note_in_key(key,note))

