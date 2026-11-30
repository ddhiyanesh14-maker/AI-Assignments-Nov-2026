import os
import requests
import streamlit as st

st.set_page_config(page_title="Agriculture Knowledge Assistant", page_icon="🌾")
st.title("🌾 Agriculture Knowledge Assistant")
st.caption("Answers are grounded in the indexed agricultural advisory documents.")

api_url = st.sidebar.text_input("API base URL", os.getenv("API_BASE_URL", "http://localhost:8000")).rstrip("/")
question = st.text_area("Ask an agriculture question", max_chars=500, placeholder="What do the documents say about maize pests?")
confirm = st.checkbox("I explicitly confirm any requested note-saving action.")

if st.button("Ask", type="primary", disabled=len(question.strip()) < 3):
    try:
        with st.spinner("Retrieving sources and preparing an answer..."):
            response = requests.post(
                f"{api_url}/ask",
                json={"question":question,"confirm_actions":confirm},
                timeout=90,
            )
        if response.ok:
            data=response.json()
            st.subheader("Answer")
            st.write(data["answer"])
            st.subheader("Sources")
            if data["sources"]:
                for source in data["sources"]:
                    st.write(f"- {source}")
            else:
                st.info("No document citations were returned.")
            with st.expander("Run details"):
                st.json({k:data[k] for k in ("run_id","steps","tokens","cost_usd","tool_calls")})
        else:
            st.error(f"API error {response.status_code}: {response.text}")
    except requests.RequestException as exc:
        st.error(f"Could not reach the API: {exc}")
