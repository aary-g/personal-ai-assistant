import streamlit as st
import requests

st.markdown("<h1 style='text-align: center; color: #4A90E2;'>Personal AI Assistant</h1>", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("How can I help you today?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                webhook_url = "http://localhost:5678/webhook-test/86322755-ce32-4c44-838a-6c136eac1e79"
                response = requests.post(webhook_url, json={"message": prompt}, timeout=90)
                
                if response.status_code == 200:
                    res_data = response.json()
                    if isinstance(res_data, list) and len(res_data) > 0:
                        bot_reply = res_data[0].get("output", res_data[0].get("text", str(res_data[0])))
                    elif isinstance(res_data, dict):
                        bot_reply = res_data.get("output", res_data.get("text", str(res_data)))
                    else:
                        bot_reply = str(res_data)
                else:
                    bot_reply = f"Error: Status code {response.status_code}"
                
                st.markdown(bot_reply)
                st.session_state.messages.append({"role": "assistant", "content": bot_reply})
                
            except Exception as e:
                st.error(f"Connection failed: {e}")
