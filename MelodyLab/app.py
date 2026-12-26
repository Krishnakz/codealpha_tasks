import streamlit as st
from core import SCALES, generate, midi_bytes, preview_wav

st.set_page_config(page_title="MelodyLab", page_icon="🎹", layout="wide")
st.title("MelodyLab")
st.caption("Original melody generation · trainable Markov sequence model")
with st.sidebar:
    key=st.selectbox("Scale",list(SCALES))
    bars=st.slider("Bars",2,16,4)
    bpm=st.slider("Tempo (BPM)",50,180,100)
    temp=st.slider("Creativity",.3,2.0,1.0,.1)
    seed=st.number_input("Random seed",0,999999,42)
    instruments={"Piano":0,"Electric piano":4,"Acoustic guitar":24,"Synth lead":80}
    instrument=st.selectbox("MIDI instrument",list(instruments))
    build=st.button("Generate sequence",type="primary")
if build:
    notes=generate(key,bars,int(seed),temp)
    st.session_state["result"]=(notes,bpm,instruments[instrument],key)
if "result" in st.session_state:
    notes,speed,program,scale=st.session_state["result"]
    a,b,c=st.columns(3)
    a.metric("Notes",len(notes)); b.metric("Tempo",f"{speed} BPM"); c.metric("Scale",scale)
    st.line_chart({"MIDI pitch":[n.pitch for n in notes]})
    wav=preview_wav(notes,speed)
    st.audio(wav,format="audio/wav")
    st.caption("Oscillator preview; the MIDI uses the chosen instrument when played in a DAW.")
    left,right=st.columns(2)
    left.download_button("Download MIDI",midi_bytes(notes,speed,program),"melody.mid","audio/midi")
    right.download_button("Download WAV preview",wav,"melody.wav","audio/wav")
else:
    st.info("Select settings and generate a fresh original sequence.")
st.caption("Model trains on a synthetic practice corpus. No copyrighted songs or external recordings are used.")
