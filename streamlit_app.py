import streamlit as st
import json
import AgenticResponder

# Set page config
st.set_page_config(page_title="Form -> submit -> ai -> pdf", page_icon=":guardsman:", layout="centered")

RatingQuestions = [
    "how do you feel about...",
    "why do you ...",
    "Look how easy it is to add quesitons!"
]

WrittenQuestions = [
    "Write to me about XYZ",
]

with st.form("my_form"):
    st.write("Inside the form")
    RatingEntries = [
                    st.radio( x, ["1", "2", "3","4"],
                        horizontal=True,
                        index=None
                ) for x in RatingQuestions]
    
    WrittenEntries = [st.text_area(x) for x in WrittenQuestions]
    

    # Every form must have a submit button.
    submitted = st.form_submit_button("Submit")
    if submitted:
        if any(x is None for x in RatingEntries):
            st.warning(f"something is none!!!!!!!! (we can also specify which)")
        else:
            FormResult = json.dumps( 
                dict(zip(RatingEntries,RatingQuestions)) |
                dict(zip(WrittenEntries,WrittenQuestions)))
            st.success( AgenticResponder.GenerateTemplate(JsonFormResponse=FormResult))
    
