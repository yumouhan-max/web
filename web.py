
import streamlit as st

# ==============================
# 1. Website configuration
# ==============================

st.set_page_config(
    page_title="Yumou Han | Personal Website",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==============================
# 2. Website styling
# ==============================

st.markdown("""
<style>

    .stApp {
        background-color: #FAF9F6;
        color: #262626;
    }

    h1, h2, h3 {
        font-family: Georgia, serif;
        color: #262626;
    }

    p {
        font-family: Arial, sans-serif;
        color: #444444;
    }

    .block-container {
        max-width: 1200px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

</style>
""", unsafe_allow_html=True)

# ==============================
# 3. Website header
# ==============================

st.markdown("## YUMOU HAN.")

# ==============================
# 4. Navigation bar
# ==============================

home, research, publications, experience, cv = st.tabs([
    "Home",
    "Research",
    "Publications",
    "Experience",
    "CV & Contact"
])

# ==============================
# 5. Page content
# ==============================

with home:
    st.title("I'm Yumou Han.")
    st.subheader("Bioengineer, Researcher & Engineer")
    st.write("PhD in Bioengineering")
    st.write("Imperial College London")

with research:
    st.title("Research & Projects")

with publications:
    st.title("Publications")

with experience:
    st.title("Professional Experience")

with cv:
    st.title("CV & Contact")
