
import streamlit as st

from src.components.header import header_home
from src.ui.base_layout import style_background_home
from src.ui.base_layout import style_base_layout


def home_screen():

    header_home()

    style_background_home()
    style_base_layout()

    col1, col2 = st.columns(2, gap="medium")

    # Student Portal
    with col1:

        st.header("I 'm Student")

        st.image(
            "https://www.hertsmarketplace.shop/student-mascot.png",
            width=110
        )

        if st.button(
            'Student Portal',
            type='primary',
            icon=':material/arrow_outward:',
            icon_position='right'
        ):
            st.session_state['login_type'] = 'student'
            st.rerun()

    # Teacher Portal
    with col2:

        st.header("I'm Teacher")

        st.image(
            "https://images.rawpixel.com/dark_image_png_800/cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDI1LTA4L3NyLWltYWdlLTAxMDgyNS1iYjEyLXMtMTMxMV8xLnBuZw.png",
            width=110
        )

        if st.button(
            'Teacher Portal',
            type='primary',
            icon=':material/arrow_outward:',
            icon_position='right'
        ):
            st.session_state['login_type'] = 'teacher'
            st.rerun()
