import streamlit as st
st.title("Sagol")
if 'count' not in st.session_state:
    st.session_state.count = 0
count = st.session_state.count
if st.button("Click me!"):
    count += 1
    st.session_state.count = count
    st.write(f"Button clicked {count} times!")

    

    