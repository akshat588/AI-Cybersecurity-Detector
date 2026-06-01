import streamlit as st

st.set_page_config(page_title="AI Cybersecurity Detector")

st.title("🔐 AI Cybersecurity Detector")

user_input = st.text_area("Enter a log or security message")

threat_keywords = [
    "attack",
    "malware",
    "virus",
    "hack",
    "phishing",
    "trojan",
    "ransomware"
]

if st.button("Analyze"):
    detected = False

    for keyword in threat_keywords:
        if keyword in user_input.lower():
            detected = True
            break

    if detected:
        st.error("⚠ Potential Threat Detected!")
    else:
        st.success("✅ No Threat Detected")