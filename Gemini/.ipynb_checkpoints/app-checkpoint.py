import streamlit as st
from model import gemini

st.header("Gemini project")

user_input=st.text_area('prompt',placeholder='Explain about LLM.')

if st.button("Send Prompt"):
    if user_input.strip() == "":
        st.warning("Enter a valid prompt.")
    else:
        with st.spinner("Thinking...🤔"):
            # Call your Gemini function here
            answer = gemini(user_input)
            st.success('content Generated')
            st.write(answer)



##conda activate base
#streamlit run app.py