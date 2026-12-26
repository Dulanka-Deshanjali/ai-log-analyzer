import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Log Analyzer", page_icon="🛠️")
st.title("AI Log Analyzer & Self-Healing Assistant")
st.write("Server හෝ Application error log එක පහළින් paste කරන්න. හේතුව සහ fix කරන commands AI එකෙන් දෙනවා.")

api_key = os.getenv("GROQ_API_KEY")

# ඔයාගේ API key එකට available models list එක auto ගන්නවා
available_models = []
if api_key:
    try:
        client = Groq(api_key=api_key)
        all_models = client.models.list().data
        # Whisper (audio) වගේ chat නොවන models අයින් කරනවා
        available_models = [m.id for m in all_models if "whisper" not in m.id.lower() and "tts" not in m.id.lower()]
    except Exception as e:
        st.error(f"API Key එක පරීක්ෂා කිරීමේදී error එකක් ආවා: {e}")

if available_models:
    selected_model = st.selectbox("Select Available AI Model:", available_models)
else:
    selected_model = None

log_input = st.text_area("Paste your Error Log here:", height=200, placeholder="උදා: CrashLoopBackOff, Error 502 Bad Gateway...")

if st.button("Analyze Log"):
    if not api_key:
        st.error("GROQ_API_KEY එක .env file එකේ හමුවුණේ නැහැ!")
    elif not selected_model:
        st.error("වැඩ කරන AI model එකක් හමුවුණේ නැහැ. API Key එක හරිද කියලා බලන්න.")
    elif not log_input.strip():
        st.warning("කරුණාකර මුලින් error log එකක් paste කරන්න.")
    else:
        with st.spinner(f"{selected_model} මගින් log එක analyze කරමින් පවතී..."):
            prompt = f"""
            You are a Senior DevOps & SRE Engineer. Analyze this error log and respond clearly with:
            1. **Error Summary:** What went wrong?
            2. **Root Cause:** Why did it happen?
            3. **Fix Steps / Commands:** Exact Linux, Docker, or Kubernetes commands to fix it.

            Error Log:
            {log_input}
            """
            response = client.chat.completions.create(
                model=selected_model,
                messages=[{"role": "user", "content": prompt}]
            )
            st.success("Analysis Complete!")
            st.markdown(response.choices[0].message.content)