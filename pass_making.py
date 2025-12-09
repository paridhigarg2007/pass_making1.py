import streamlit as st

# Fixed values
div = "Div B"
session_taken_by = "ABC"
lecture_name = "python"
password_by_sir = 1234

st.title("Lecture Attendance System")

st.write("### Lecture Details")
st.write(f"**Division:** {div}")
st.write(f"**Session Taken By:** {session_taken_by}")
st.write(f"**Lecture Name:** {lecture_name}")

# Input for password
password_by_student = st.number_input("Enter the password", min_value=0, step=1)

# Button to check password
if st.button("Submit"):
    if password_by_student == password_by_sir:
        st.success("Attendance given ✔️")
    else:
        st.error("No attendance for you ❌")
