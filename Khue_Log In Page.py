import streamlit as st
from datetime import datetime

st.title("🔐 User Authentication Portal")

# Input fields
user_id = st.text_input("Enter your User ID", max_chars=9)
password = st.text_input("Enter your Password", type="password")

#Error messages
user_error = "Not valid User ID. This site is only for open to Singaporeans"
password_error = "Please input the correct password"

# Button to validate credentials
if st.button("Enter"):
    if user_id in ["A001","B001"]:
        if password == "Admin":
            st.success("Welcome Admin")
        else: st.error(password_error)

    elif user_id.startswith("S") and len(user_id) == 9 and user_id[1:-1].isdigit() and user_id[-1].isalpha():
        if password == "g>nZ":
            st.success("Welcome old Singaporean friend")
        else: st.error(password_error)
    
    elif user_id.startswith("T") and len(user_id) == 9 and user_id[1:-1].isdigit() and user_id[-1].isalpha():
        if password == "Gen*":
            current_year = datetime.now().year
            user_age = current_year - (2000 + int(user_id[1:3]))
            if user_age > 1:
                st.success(f"Welcome back, my friend at {user_age} years old")
            elif user_age >= 0:
                st.success(f"Welcome back, my friend at {user_age} year old")
            else: st.error(user_error)
        else: st.error(password_error)
                
    else:
        st.error(user_error)