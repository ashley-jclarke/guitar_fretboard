import colorama
import time

A = 0
B = 2
C = 3
D = 5
E = 7
F = 8
G = 10

SHARP = 1
FLAT = -1
WHOLE = 2
HALF = 1
OCTAVE = 12
ROOT = 0
MAJOR_SCALE = [ROOT, WHOLE, WHOLE, HALF, WHOLE, WHOLE, WHOLE, HALF]
MINOR_SCALE = [ROOT, WHOLE, HALF, WHOLE, WHOLE, HALF, WHOLE, WHOLE]

DEFAULT_TUNING = [E, A, D, G, B, E]
NOTES = ["A","A#","B","C","C#","D","D#","E","F","F#","G","G#"]



def num_to_str(step, simple=True):
    step = abs((step)%12)
    if simple:
        return ["A","A","B","C","C","D","D","E","F","F","G","G"][step]
    return NOTES[step]


def get_fretboard(base_note, scale, guitar_tuning=DEFAULT_TUNING):

    basis = base_note
    current_scale = scale

    resulting_scale = list(map(lambda x: abs(x % 12 ), [basis + sum(current_scale[:i])+step for i, step in enumerate(current_scale)]))


    FRET_STRING = "      0¦  1|  2|  3|  4|  5|  6|  7|  8|  9| 10| 11| 12| 13| 14| 15| 16| 17| 18| 19| 20| 21| 22| 23| 24"

    print(FRET_STRING)

    print("-"*(1+len(FRET_STRING)))

    for string in reversed(guitar_tuning):
        string_name = num_to_str(string, False)
        output = colorama.Back.BLACK + string_name + " "*(3-len(string_name)) + "-"
        for fret in range(25):
            note = abs((fret + string) % 12)
            true_note = num_to_str(note,False)
            # print(string, fret, note)
            if note - basis == 0:
                output += colorama.Fore.WHITE + " " + true_note + " "*(2-len(true_note))
            elif note in resulting_scale:
                output += colorama.Fore.LIGHTBLACK_EX + " " + true_note + " "*(2-len(true_note))
            else:
                output += "   "
            output += colorama.Style.RESET_ALL + colorama.Fore.LIGHTBLACK_EX + colorama.Back.BLACK
            if fret == 0: output += colorama.Fore.RED+"¦" +colorama.Fore.WHITE
            else: output += "|"
            output += colorama.Back.BLACK
        print(output + colorama.Style.RESET_ALL)

    print("-"*(1+len(FRET_STRING)))

def intnote_from_strnote(note:str) -> int:
    root_n = NOTES.index(note[0])
    
    if len(note) > 1:
        adjustments = note[1:].lower()
        for adjustment in adjustments:
            if adjustment == "#":
                root_n += SHARP
            elif adjustment == "b":
                root_n += FLAT
            else:
                return None
        root_n %= 12
    return root_n



import sys

args = sys.argv

if len(args) == 1:
    print(num_to_str(0, False), "Major")
    get_fretboard(0, MAJOR_SCALE)

else:
    def invalid_root():
        print("Invalid argument for root")
        print("\t-r  --root [a|b|c|d|e|f|g][|#|b]")
        sys.exit()

    def invalid_mode():
        print("Invalid argument for mode")
        print("\t-m  --mode [major|minor]")
        sys.exit()

    def invalid_tuning():
        print("Invalid argument for tuning")
        print("\t-t  --tuning [notes separated by -]")
        print("\t\te.g.: D-A-D-G-B-E")
        print("\t\t- can have less/more than 6 strings too")
        print("\t\t- default to E-A-D-G-B-E")
        sys.exit()

    key_root_index = -1
    key_mode_index = -1
    tuning_index = -1

    for i, arg in enumerate(args):
        if arg in ["--root", "-r"]: key_root_index = i+1
        if arg in ["--mode", "-m"]: key_mode_index = i+1
        if arg in ["--tuning", "-t"]: tuning_index = i+1 

    if key_root_index >= len(args) or key_root_index == -1:
        invalid_root()
    if key_mode_index >= len(args) or key_mode_index == -1:
        invalid_mode()
    
    root = args[key_root_index].upper()
    mode = args[key_mode_index].lower()

    if root[0] not in list("ABCDEFG"):
        invalid_root()

    root_n = intnote_from_strnote(root) 

    if mode not in ["major", "minor"]:
        invalid_mode()

    mode = MAJOR_SCALE if mode == "major" else MINOR_SCALE

    tuning = DEFAULT_TUNING

    if tuning_index != -1:
        if tuning_index >= len(args): invalid_tuning()
        notes = args[tuning_index].split("-")
        new_tuning = []
        for note in notes:
            new_tuning.append(intnote_from_strnote(note))
        if None in new_tuning: invalid_tuning()
        tuning = new_tuning

        


    get_fretboard(root_n, mode, tuning)


    
    



