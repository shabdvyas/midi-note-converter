"""MIDI note converter."""
import re
NAMES=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def midi_to_name(m): return NAMES[m%12]+str(m//12-1)
def midi_to_freq(m): return 440.0*2**((m-69)/12)
def name_to_midi(name):
    m=re.match(r"([A-G]#?)(-?\d+)",name.strip().upper())
    if not m: raise ValueError(name)
    return NAMES.index(m.group(1))+(int(m.group(2))+1)*12
def scale(root,mode="major"):
    steps={"major":[0,2,4,5,7,9,11],"minor":[0,2,3,5,7,8,10]}[mode]
    base=name_to_midi(root); return [midi_to_name(base+s) for s in steps]
def demo():
    for m in (60,69,72,57):
        print(m,midi_to_name(m),round(midi_to_freq(m),2),"Hz")
    print("A4 ->",name_to_midi("A4"),"| C major:",scale("C4"),"| A minor:",scale("A4","minor"))
if __name__=="__main__": demo()
