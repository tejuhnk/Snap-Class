import streamlit as st

import segno
import io


# Creates a Streamlit dialog for sharing a subject joining link
# @st.dialog displays this function's content inside a popup dialog
@st.dialog("Share Class Link")
def share_subject_dialog(subject_name, subject_code):

    # Domain of the deployed SnapClass application
    app_domain = "snapclass-main-11.streamlit.app"

    # Generate a joining URL using the subject's unique code
    # When students open this URL, they can join the corresponding subject
    app_domain = "snapclass-main-11.streamlit.app"
    join_url = f"{app_domain}/?join-code={subject_code}"

    # Display the dialog heading
    st.header("Scan to Join")

    # Generate a QR code containing the subject joining URL
    qr = segno.make(join_url)

    # Create an in-memory binary buffer
    # This avoids saving the QR code as a physical file
    out = io.BytesIO()

    # Save the generated QR code as a PNG image in the buffer
    # scale controls QR code size, border controls surrounding whitespace
    qr.save(out, kind='png', scale=10, border=1)

    # Divide the dialog into two equal columns
    col1, col2 = st.columns(2)

    # ----------------------------------------------------
    # LEFT COLUMN: DISPLAY SHAREABLE LINK AND SUBJECT CODE
    # ----------------------------------------------------
    with col1:

        st.markdown('### Copy Link')

        # Display the complete joining URL in a code block
        st.code(join_url, language="text")

        # Display the unique subject code separately
        st.code(subject_code, language="text")

        # Inform the teacher where the link can be shared
        st.info('Copy this link to share on Whatsapp or Email')

    # ----------------------------------------------------
    # RIGHT COLUMN: DISPLAY QR CODE
    # ----------------------------------------------------
    with col2:

        st.markdown('### Scan to Join')

        # Read the generated PNG bytes from the memory buffer
        # and display the QR code directly in Streamlit
        st.image(out.getvalue(), caption='QRCODE for class joining')
