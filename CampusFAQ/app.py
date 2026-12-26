import hashlib
import streamlit as st
from core import FAQIndex,default_kb,parse_kb

st.set_page_config(page_title="CampusFAQ",page_icon="🎓",layout="wide")
st.title("CampusFAQ")
st.caption("Grounded campus information assistant")
st.sidebar.header("Knowledge settings")
st.sidebar.warning("Built-in answers are generic demonstration guidance, not official college policy.")
source=st.sidebar.file_uploader("Use your approved JSON FAQ file",type="json")
threshold=st.sidebar.slider("Minimum match score",.10,.65,.22,.01)
try:
    if source:
        raw=source.getvalue()
        if len(raw)>1_000_000:
            raise ValueError("JSON must be smaller than 1 MB.")
        kb=parse_kb(raw.decode("utf-8"))
        identity=hashlib.sha256(raw).hexdigest()
    else:
        kb=default_kb()
        identity="default-v1"
    index=FAQIndex(kb)
except (ValueError,UnicodeDecodeError) as exc:
    st.error(f"Invalid knowledge base: {exc}")
    st.stop()
st.sidebar.metric("FAQ entries",len(kb))
if st.session_state.get("kb_id") != identity:
    st.session_state["kb_id"]=identity
    st.session_state["history"]=[]
if st.sidebar.button("Clear conversation"):
    st.session_state["history"]=[]
for entry in st.session_state["history"]:
    with st.chat_message(entry["role"]):
        # Use plain text for arbitrary uploaded KB content.
        st.write(entry["text"])
        if entry.get("meta"):
            st.caption(entry["meta"])
prompt=st.chat_input("Ask about admissions, fees, exams or student support")
if prompt:
    try:
        response=index.ask(prompt,threshold)
    except ValueError as exc:
        st.warning(str(exc))
    else:
        meta=(f"Matched: {response.question} · Similarity: {response.score:.0%}"
              if response.question else f"Low similarity: {response.score:.0%}")
        if response.suggestions:
            meta+=" · Related: "+" | ".join(response.suggestions)
        st.session_state["history"] += [{"role":"user","text":prompt},
                                         {"role":"assistant","text":response.text,"meta":meta}]
        st.rerun()
with st.expander("Browse example questions"):
    for item in kb:
        st.write(item["question"])
