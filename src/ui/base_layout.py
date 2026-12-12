import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background:  #C8CEE3 !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
# asdasd
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 1important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
                color:black !important
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                
            
            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }
            
            /* Reduce overall page spacing */
.block-container {
    padding-top: 0.5rem !important;
    padding-bottom: 0rem !important;
}

/* Reduce header size */
h1 {
    font-size: 2.5rem !important;
}

h2 {
    font-size: 1.5rem !important;
}

/* Reduce column card padding */
.stApp div[data-testid="stColumn"] {
    padding: 1.2rem !important;
    border-radius: 3rem !important;
}

/* Reduce button size */
button {
    padding: 5px 12px !important;
}

/* Reduce vertical gaps */
div[data-testid="stVerticalBlock"] {
    gap: 0.5rem !important;
}


/* Input labels */
div[data-testid="stWidgetLabel"] p,
label p {
    color: #31333F !important;
    font-family: 'Outfit', sans-serif !important;
}

/* Input boxes */
div[data-baseweb="input"],
div[data-baseweb="base-input"] {
    background-color: #F0F2F6 !important;
    border: none !important;
    border-radius: 0.75rem !important;
}

div[data-baseweb="input"] input {
    background-color: transparent !important;
    color: #31333F !important;
}

div[data-baseweb="input"] input::placeholder {
    color: #808495 !important;
}

/* Password eye button: round pill */
div[data-baseweb="input"] button {
    border-radius: 999px !important;
    padding: 4px 12px !important;
}

            button:hover{
                transform :scale(1.05)
            }
hr,
div[data-testid="stDivider"] hr {
    border: none !important;
    border-top: 0.5px solid #000000 !important;
    background-color: #000000 !important;
    height: 0 !important;
    opacity: 1 !important;
}
        </style>  

                """
            ,unsafe_allow_html=True)


def style_background_login():
    st.markdown("""
        <style>
            .stApp {
                background: #E0E3FF !important;
            }

            /* Divider line: solid black */
            hr,
            div[data-testid="stDivider"] hr {
                border: none !important;
                border-top: 1.5px solid #000000 !important;
                background-color: #000000 !important;
                height: 0 !important;
                opacity: 1 !important;
            }
        </style>
    """, unsafe_allow_html=True)