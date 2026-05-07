import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

length_options = ["short","mediam","long"]

langauge_options = ["English","Hindi","Hinglish"]

def main():
    st.title("LinkedIn Post Generator")
    col1,col2,col3 = st.columns(3)
    fs = FewShotPosts()
    with col1:
        selected_tags = st.selectbox("Title", options = fs.get_tags())

    with col2:
        selected_Length = st.selectbox("Length",options =length_options)

    with col3:
        selected_Language = st.selectbox("Language",options=langauge_options)

    if st.button("Generate"):
        post = generate_post(selected_Length,selected_Language,selected_tags)
        st.write(post)

if __name__ == "__main__":
    main()             