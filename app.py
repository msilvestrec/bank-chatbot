import streamlit as st
from src.rag import build_rag

st.title('🏦 Asistente Banco Digital')
st.write('Haz cualquier pregunta sobre nuestros productos y servicios.')

if 'rag' not in st.session_state:
    with st.spinner('Cargando asistente...'):
        st.session_state.rag = build_rag()

if 'messages' not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.write(message['content'])

if prompt := st.chat_input('Escribe tu pregunta...'):
    st.session_state.messages.append({'role': 'user', 'content': prompt})
    with st.chat_message('user'):
        st.write(prompt)

    with st.chat_message('assistant'):
        with st.spinner('Pensando...'):
            response = st.session_state.rag.invoke(prompt)
            st.write(response)
            st.session_state.messages.append({'role': 'assistant', 'content': response})
