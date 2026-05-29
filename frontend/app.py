import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000/students"

st.set_page_config(
    page_title="Student Management",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Management System")
st.divider()

# ---------------- MENU WITH SYMBOLS ----------------
menu = st.sidebar.selectbox(
    "📌 Select Operation",
    [
        "📋 View Students",
        "➕ Add Student",
        "✏️ Update Student",
        "🗑 Delete Student"
    ]
)

# ================= VIEW STUDENTS =================
if menu == "📋 View Students":

    st.subheader("📋 All Students")

    if st.button("🔄 Refresh Students"):

        response = requests.get(API_URL)

        if response.status_code == 200:
            students = response.json()

            if students:
                df = pd.DataFrame(students)
                df = df[["id", "name", "age", "course", "email"]]
                df.reset_index(drop=True, inplace=True)

                st.dataframe(df, use_container_width=True)
            else:
                st.info("No Students Found")
        else:
            st.error("Failed to fetch students")


# ================= ADD STUDENT =================
elif menu == "➕ Add Student":

    st.subheader("➕ Add New Student")

    with st.form("add_form"):

        col1, col2 = st.columns(2)

        with col1:
            id = st.number_input("ID", min_value=0, step=1)
            name = st.text_input("Name")
            age = st.number_input("Age", min_value=0, step=1)

        with col2:
            course = st.text_input("Course")
            email = st.text_input("Email")

        submit = st.form_submit_button("Add Student", type="primary")

        if submit:

            if id == 0 or age == 0 or name.strip() == "" or course.strip() == "" or email.strip() == "":
                st.warning("⚠ Please fill all details")
            else:
                student = {
                    "id": int(id),
                    "name": name.strip(),
                    "age": int(age),
                    "course": course.strip(),
                    "email": email.strip()
                }

                response = requests.post(API_URL, json=student)

                if response.status_code == 200:
                    st.success("✅ Student Added Successfully")
                else:
                    st.error("❌ Error Adding Student")


# ================= UPDATE STUDENT =================
elif menu == "✏️ Update Student":

    st.subheader("✏️ Update Student")

    with st.form("update_form"):

        update_id = st.number_input("Enter Student ID", min_value=0, step=1)

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("New Name")
            age = st.number_input("New Age", min_value=0, step=1)

        with col2:
            course = st.text_input("New Course")
            email = st.text_input("New Email")

        submit = st.form_submit_button("Update Student", type="primary")

        if submit:

            if update_id == 0 or age == 0 or name.strip() == "" or course.strip() == "" or email.strip() == "":
                st.warning("⚠ Please fill all details")
            else:
                student = {
                    "id": int(update_id),
                    "name": name.strip(),
                    "age": int(age),
                    "course": course.strip(),
                    "email": email.strip()
                }

                response = requests.put(
                    f"{API_URL}?id={int(update_id)}",
                    json=student
                )

                if response.status_code == 200:
                    st.success("✅ Student Updated Successfully")
                else:
                    st.error("❌ Error Updating Student")


# ================= DELETE STUDENT =================
elif menu == "🗑 Delete Student":

    st.subheader("🗑 Delete Student")

    with st.form("delete_form"):

        delete_id = st.number_input("Enter Student ID", min_value=0, step=1)

        submit = st.form_submit_button("Delete Student", type="primary")

        if submit:

            if delete_id == 0:
                st.warning("⚠ Please fill all details")
            else:
                response = requests.delete(f"{API_URL}?id={int(delete_id)}")

                if response.status_code == 200:
                    st.success("✅ Student Deleted Successfully")
                else:
                    st.error("❌ Error Deleting Student")