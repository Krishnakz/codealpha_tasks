"""Train a second-order Markov model on original synthetic scale-degree motifs."""
from collections import Counter, defaultdict
from dataclasses import dataclass
import io
import math
import random
import struct
import wave

SCALES = {"C major": (60,62,64,65,67,69,71,72),
          "A minor": (57,59,60,62,64,65,67,69),
          "D dorian": (62,64,65,67,69,71,72,74)}
# Synthetic practice corpus, generated entirely from stochastic scale-degree
# transitions. No commercial recordings, borrowed tunes or external MIDI.
def training_sequences(seed=27, examples=100):
    rng=random.Random(seed)
    for _ in range(examples):
        notes=[rng.choice([0,2,4])]
        for pos in range(15):
            step=rng.choices([-3,-2,-1,0,1,2,3], [1,2,6,1,6,2,1])[0]
            notes.append(max(0,min(7,notes[-1]+step)))
        yield notes

def train(sequences):
    transitions=defaultdict(Counter)
    for sequence in sequences:
        for a,b,c in zip(sequence,sequence[1:],sequence[2:]):
            transitions[a,b][c]+=1
    return transitions

@dataclass(frozen=True)
class Note:
    pitch: int
    beats: float
    velocity: int

def generate(scale="C major", bars=8, seed=42, creativity=1.0):
    if scale not in SCALES or not 1 <= bars <= 16 or not .3 <= creativity <= 2:
        raise ValueError("Invalid scale, bars or creativity.")
    rng=random.Random(seed)
    table=train(training_sequences())
    degrees=[rng.choice([0,2,4]),rng.randrange(8)]
    count=bars*8
    while len(degrees)<count:
        choices=table.get(tuple(degrees[-2:]))
        if choices:
            candidates=list(choices)
            degrees.append(rng.choices(candidates,[choices[c]**(1/creativity) for c in candidates])[0])
        else:
            degrees.append(rng.randrange(8))
    notes=[]
    for i,d in enumerate(degrees):
        if i==count-1:
            d=0
        notes.append(Note(SCALES[scale][d], .5, rng.randint(66,94)))
    return notes

def vlq(value):
    if value<0:
        raise ValueError("Negative MIDI delta.")
    buf=[value & 127]
    value >>= 7
    while value:
        buf.insert(0,(value & 127)|128)
        value >>= 7
    return bytes(buf)

def midi_bytes(notes, bpm=100, program=0):
    if not 40<=bpm<=220 or not 0<=program<=127:
        raise ValueError("Invalid MIDI options.")
    tempo=round(60_000_000/bpm)
    track=bytearray(b"\x00\xff\x51\x03"+tempo.to_bytes(3,"big"))
    track.extend(bytes([0,0xC0,program]))
    for n in notes:
        if not 0<=n.pitch<=127 or not 1<=n.velocity<=127 or n.beats<=0:
            raise ValueError("Invalid note.")
        track.extend(bytes([0,0x90,n.pitch,n.velocity]))
        track.extend(vlq(max(1,round(n.beats*480)))+bytes([0x80,n.pitch,0]))
    track.extend(b"\x00\xff\x2f\x00")
    return b"MThd"+struct.pack(">IHHH",6,0,1,480)+b"MTrk"+struct.pack(">I",len(track))+track

def preview_wav(notes,bpm=100,rate=22050):
    """Simple oscillator preview; MIDI can be opened with a real instrument."""
    if not 40<=bpm<=220:
        raise ValueError("Invalid tempo.")
    chunks=bytearray()
    for n in notes:
        length=max(1,round(n.beats*60/bpm*rate))
        hz=440*2**((n.pitch-69)/12)
        for i in range(length):
            env=min(1,i/max(1,rate*.015),(length-i)/max(1,rate*.045))
            t=i/rate
            sample=(math.sin(2*math.pi*hz*t)+.23*math.sin(4*math.pi*hz*t))/1.23
            chunks.extend(struct.pack("<h",int(sample*env*n.velocity/127*10000)))
    result=io.BytesIO()
    with wave.open(result,"wb") as out:
        out.setparams((1,2,rate,0,"NONE","not compressed"))
        out.writeframes(chunks)
    return result.getvalue()
