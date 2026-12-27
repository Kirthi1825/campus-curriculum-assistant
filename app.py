import time
import streamlit as st
from rag import Assistant, MODEL

st.set_page_config(page_title="Campus Curriculum Assistant")
st.title("Campus Curriculum Assistant")
st.caption(f"Runs fully on this laptop ({MODEL}). Your questions and documents stay here.")


@st.cache_resource
def get_bot():
    return Assistant()


question = st.text_input("Ask about the curriculum")
if question:
    with st.spinner("Thinking..."):
        start = time.time()
        answer, passages = get_bot().ask(question)
    st.write(answer)
    st.caption(f"Answered in {time.time() - start:.1f} seconds")
    st.subheader("Passages used")
    for p in passages:
        with st.expander(f"Page {p['page']}"):
            st.write(p["text"])
