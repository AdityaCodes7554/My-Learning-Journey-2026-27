import streamlit as st
from datetime import date

st.title("🎓Student Information Dashboard")
st.header("WELCOME!")
st.write("Manage and view student information.")

dept = st.selectbox(
    "Select Your Department",
    ["Computer Science", "Art", "Civil", "Mechanical", "Electrical", "Commerce","Science"]
)


if st.button("Show Department"):
    st.write("Department:", dept)


st.sidebar.title("Navigation")
st.sidebar.write("Dashboard")
st.sidebar.write("Student Records")
st.sidebar.write("Analytics")
st.divider()




performance = st.select_slider(
    "Student's Performance",
    ["Better Luck Next Time", "More Work Needed", "Average", "Good", "Excellent"]
)
st.write("Performance:", performance)


course = st.radio(
    "Choose Your Course",
    ["BCA", "Data Science", "Computer Science", "IT", "MBA", "Economics", "Litreture", "B.Com", "Other"]
)
st.write("Choosen Course:", course)


dob = st.date_input(
    "Enter Your Date Of Birth",
    min_value = date(1947,8,15),
    max_value = date.today()
)
st.write("Date Of Birth:", dob)


st.subheader("Student's Feedback")
feedback = st.text_area("Give Your Feedback")


checkbox = st.checkbox("I confirm that the given student's information is correct.")
if checkbox:
    st.write("Student information is correct✅")
else:
    st.write("Please confirm the information.")

st.divider()



attendance = st.slider(
    "Select the Attendance",
    0,
    100,
    75
)
if attendance < 75:
    st.warning("Your attendance is below 75% ❌")
else:
    st.success("Your attendance is above 75% ✅")
st.divider()



tab1, tab2, tab3 = st.tabs(
    ["Dashboard", "Student Records", "Analytics"]
)



with tab1:
    st.subheader("DASHBOARD OVERVIEW")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Student", 150)
    with col2:
        st.metric("Total Department", 5)
    with col3:
        st.metric("Average Marks", 78.5)



with tab2:  
    st.header("Student Information")
    with st.form("student_form"):
        name = st.text_input("Student Name")
        age = st.number_input("Student Age")
        submit1 = st.form_submit_button("Submit")


    if st.button("Show Name"):
        st.write("Name:", name)
    if st.button("Show Age"):
        st.write("Age:", age)



with tab3:
    st.subheader("Academic Information")

    marks = st.number_input(
        "Enter Your Total Marks",
        min_value = (0),
        max_value = (100)
    )
    st.write("Marks:", marks)

    with st.form("Marks"):
        science_marks = st.number_input(
            "Enter your Science marks",
            min_value=0,
            max_value=100
        )
        
        maths_marks = st.number_input(
            "Enter your Maths marks",
            min_value = (0),
            max_value = (100)
        )
        submit = st.form_submit_button("Submit")

        if submit:
            st.write("Science : ", science_marks)
            st.write("Maths : ", maths_marks)


        avg = (science_marks + maths_marks) / 2
        st.write("Average Marks : ", avg)
        st.divider()
        # science_marks = st.number_input(
        #     "Enter your marks",
        #     min_value = (0),
        #     max_value = (100)
        # )
        # st.write("Science Marks:", science_marks)


        # maths_marks = st.number_input(
        #     "Enter your marks",
        #     min_value = (0),
        #     max_value = (100)
        # )
        # st.write("Maths Marks:", maths_marks)























    # submitted = st.form_submit_button("Submit")

    # if submitted:
    #     st.write("Form submitted!")