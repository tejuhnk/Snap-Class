import streamlit as st

# Import the database function responsible for creating a subject
from src.database.db import create_subject


# Creates a popup dialog for teachers to register a new subject
@st.dialog("Create New Subject")
def create_subject_dialog(teacher_id):

    # Display instructions inside the dialog
    st.write("Enter the details of new subject")

    # Collect subject details from the teacher
    sub_id = st.text_input("Subject Code", placeholder="CS101")
    sub_name = st.text_input("Subject Name", placeholder="Introduction to Computer Science")
    sub_section = st.text_input("Section", placeholder="A")

    # Execute the following block when the teacher clicks the button
    if st.button("Create Subject Now", type='primary', width='stretch'):

        # Check whether all three input fields contain values
        if sub_id and sub_name and sub_section:

            try:
                # Call the database function to insert the new subject
                # Pass the teacher_id to associate this subject with its teacher
                create_subject(sub_id, sub_name, sub_section, teacher_id)

                # Display a temporary success notification
                st.toast("Subject Created Succesfully!")

                # Rerun the Streamlit application to refresh the page
                # This updates the subject list with the newly created subject
                st.rerun()

            except Exception as e:

                # Display the database or other error if subject creation fails
                st.error(f"Error: {str(e)}")

        else:
            # Warn the teacher if any required field is empty
            st.warning("Please fill all the fields")