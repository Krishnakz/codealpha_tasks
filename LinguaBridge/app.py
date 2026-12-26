import streamlit as st
from core import LANGUAGES,MAX_CHARS,translate,speech

st.set_page_config(page_title="LinguaBridge",page_icon="🌐",layout="wide")
st.title("LinguaBridge")
st.caption("Multilingual translation and pronunciation workspace")
left,right=st.columns(2)
source_name=left.selectbox("From",["Auto detect",*LANGUAGES])
target_name=right.selectbox("To",list(LANGUAGES),index=1)
source="auto" if source_name=="Auto detect" else LANGUAGES[source_name]
target=LANGUAGES[target_name]
text=left.text_area("Original text",height=220,max_chars=MAX_CHARS,key="input_text")
left.caption(f"{len(text)}/{MAX_CHARS} characters")
consent=st.checkbox("I understand translation and speech requests send the text to an external service. No sensitive information.")
if st.button("Translate",type="primary",disabled=not consent):
    try:
        with st.spinner("Translating..."):
            result=translate(text,source,target)
        st.session_state["translation"]=(result,target,target_name)
        st.session_state.pop("audio",None)
    except Exception as exc:
        st.session_state.pop("translation",None)
        st.error(f"Translation unavailable: {exc}")
if "translation" in st.session_state:
    result,lang,name=st.session_state["translation"]
    right.text_area(f"Translation · {name}",result,height=220,disabled=True)
    right.download_button("Download translated text",result.encode("utf-8"),"translation.txt","text/plain")
    if right.button("Generate pronunciation",disabled=not consent):
        try:
            with st.spinner("Creating speech..."):
                st.session_state["audio"]=speech(result,lang)
        except Exception as exc:
            st.session_state.pop("audio",None)
            st.error(f"Speech unavailable: {exc}")
    if "audio" in st.session_state:
        st.audio(st.session_state["audio"],format="audio/mp3")
        st.download_button("Download pronunciation",st.session_state["audio"],"pronunciation.mp3","audio/mpeg")
else:
    right.info("Translation will appear here.")
st.info("Powered by an external translation provider and gTTS. Requires internet; language support and availability depend on the services. Avoid private or confidential text.")
