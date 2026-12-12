
import time

import streamlit as st
from PIL import Image
import numpy as np

# Import functions responsible for applying the dashboard styling
from src.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)

# Import the common dashboard header
from src.components.header import header_dashboard
from src.components.dialog_enroll import enroll_dialog

# Import face recognition pipeline functions
from src.pipelines.face_pipeline import (
    get_face_embeddings,   # Extract facial feature vectors from an image
    predict_attendance,    # Recognize a face and identify the student
    train_classifier,      # Train the face recognition classifier
)

# Import database functions for fetching and registering students
from src.database.db import (
    get_all_students,
    create_student,
    get_student_subjects,
    get_student_attendance,
    unenroll_student_to_subject
)

# Import the voice recognition function
from src.pipelines.voice_pipeline import get_voice_embedding

from src.components.subject_card import subject_card


# ============================================================
# STUDENT DASHBOARD
# ============================================================

# Displayed when an existing student successfully logs in
def student_dashboard():

    student_data = st.session_state.student_data
    student_id = student_data['student_id']

    # Default tab when the dashboard opens for the first time
    if "current_student_tab" not in st.session_state:
        st.session_state.current_student_tab = "take_attendance"

    # Row 1: logo (left) | welcome + logout (right)
    c1, c2 = st.columns(2, vertical_alignment="center", gap="xxlarge")

    with c1:
        header_dashboard()

    with c2:
        st.subheader(f"Welcome, {student_data['name']}")

        # Logout: forget the student and reload -> back to login form
        if st.button("Logout", type="secondary", key="student_logout_btn", shortcut="control+backspace"):
            st.session_state["is_logged_in"] = False
            del st.session_state.student_data
            st.session_state.pop("current_student_tab", None)
            st.rerun()

    st.space()

    c1, c2 = st.columns(2)

    with c1:
        st.header('Your Enrolled Subjects')

    with c2:
        if st.button('Enroll in new Subject', type='primary', width='stretch'):
            enroll_dialog()

    st.divider()

    with st.spinner('Loading your subjects'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {}  # Book for attendance record

    for log in logs:
        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {"total": 0, "attended": 0}

        stats_map[sid]['total'] += 1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1

    cols = st.columns(2)

    for i, sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']

        stats = stats_map.get(sid, {"total": 0, "attended": 0})

        def unenroll_button(subject_id=sid, subject_name=sub['name']):
            if st.button(
                "Unenroll from tihs course",
                type='tertiary',
                width='stretch',
                icon=':material/delete_forever:',
                key=f"unenroll_{subject_id}"
            ):
                unenroll_student_to_subject(student_id, subject_id)
                st.toast(f'Unenrolled from {subject_name} successfully!')
                st.rerun()

        with cols[i % 2]:

            subject_card(
                name=sub['name'],
                code=sub['subject_code'],
                section=sub['section'],
                stats=[
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button
            )


# ============================================================
# STUDENT SCREEN (LOGIN + REGISTRATION)
# ============================================================

def student_screen():

    # Apply the common application styling
    style_background_dashboard()
    style_base_layout()

    # --------------------------------------------------------
    # CHECK WHETHER THE STUDENT IS ALREADY LOGGED IN
    # --------------------------------------------------------

    if "student_data" in st.session_state:

        student_dashboard()
        return

    # --------------------------------------------------------
    # HEADER SECTION
    # --------------------------------------------------------

    c1, c2 = st.columns(
        2,
        vertical_alignment='center',
        gap='xxlarge'
    )

    with c1:
        header_dashboard()

    with c2:

        if st.button(
            "Go back to Home",
            type='secondary',
            key='loginbackbtn',
            shortcut="control+backspace"
        ):

            st.session_state['login_type'] = None
            st.rerun()

    # --------------------------------------------------------
    # FACE LOGIN SECTION
    # --------------------------------------------------------

    st.header(
        'Login using FaceID',
        text_alignment='center'
    )

    st.space()
    st.space()

    show_registration = False

    photo_source = st.camera_input(
        "Position your face in the center"
    )

    if photo_source:

        img = np.array(Image.open(photo_source).convert("RGB"))

        with st.spinner('AI is scanning....'):

            detected, all_ids, num_faces = predict_attendance(img)

        if num_faces == 0:

            st.warning(
                'No face detected. Please try again.'
            )

        elif num_faces > 1:

            st.warning(
                'Multiple faces detected. Please try again.'
            )

        else:

            if detected:

                student_id = list(detected.keys())[0]

                all_students = get_all_students()

                student = next(
                    (s for s in all_students
                     if str(s['student_id']) == str(student_id)),
                    None
                )

                if student:

                    st.session_state.is_logged_in = True
                    st.session_state.user_role = 'student'
                    st.session_state.student_data = student

                    st.toast(
                        f"Welcome Back {student['name']}"
                    )

                    time.sleep(1)
                    st.rerun()

                else:

                    st.error(
                        "Student record not found in database."
                    )

            else:

                st.info(
                    'Face not recognized. You might be a new student.'
                )

                show_registration = True

    # ========================================================
    # NEW STUDENT REGISTRATION
    # ========================================================

    if show_registration:

        with st.container(border=True):

            st.header('Register new Profile')

            new_name = st.text_input(
                'Enter your name'
            )

            # ------------------------------------------------
            # VOICE ENROLLMENT
            # ------------------------------------------------

            st.subheader('Voice Enrollment')

            st.info(
                'Enroll for voice attendance'
            )

            audio_data = st.audio_input(
                'Record a short phrase like I am present, My name is Tejas'
            )

            # ------------------------------------------------
            # CREATE STUDENT ACCOUNT
            # ------------------------------------------------

            if st.button(
                'Create account',
                type='primary'
            ):

                if not new_name.strip():

                    st.warning(
                        "Please enter your name."
                    )

                else:

                    with st.spinner('Creating your account...'):

                        img = np.array(
                            Image.open(photo_source).convert("RGB")
                        )

                        encodings = get_face_embeddings(img)

                        if not encodings:

                            st.error(
                                'Cannot capture facial features. Try again.'
                            )

                        else:

                            face_emb = encodings[0].tolist()

                            voice_emb = None

                            if audio_data is not None:

                                voice_emb = get_voice_embedding(
                                    audio_data.getvalue()
                                )

                            response_data = create_student(
                                new_name.strip(),
                                face_embedding=face_emb,
                                voice_embedding=voice_emb
                            )

                            if response_data:

                                train_classifier()

                                st.session_state.is_logged_in = True
                                st.session_state.user_role = 'student'
                                st.session_state.student_data = response_data[0]

                                st.toast(
                                    f"Profile Created {new_name}"
                                )

                                time.sleep(1)
                                st.rerun()

                            else:

                                st.error(
                                    'Account creation failed. Please try again.'
                                )
