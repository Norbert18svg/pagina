import streamlit as st

# --- CONFIG ---
st.set_page_config(
    page_title="Lola te amo",
    page_icon="❤️",
    layout="centered"
)

# --- ESTILO CSS ---
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #ff7eb3, #ff758c, #ffb199);
    background-size: 400% 400%;
    animation: bgmove 10s ease infinite;
}

@keyframes bgmove {
    0%{background-position:0% 50%}
    50%{background-position:100% 50%}
    100%{background-position:0% 50%}
}

.heart {
    font-size: 50px;
    font-weight: bold;
    color: #ff2e63;
    animation: heartbeat 1.5s infinite;
    text-align: center;
    margin-top: 40px;
}

@keyframes heartbeat {
    0%{transform:scale(1)}
    25%{transform:scale(1.2)}
    40%{transform:scale(1)}
    60%{transform:scale(1.2)}
    100%{transform:scale(1)}
}

.box {
    background: rgba(255,255,255,0.7);
    padding: 30px;
    border-radius: 18px;
    backdrop-filter: blur(10px);
    text-align: center;
    box-shadow: 0 8px 25px rgba(0,0,0,.15);
}
</style>
""", unsafe_allow_html=True)

# --- CONTENIDO ---
st.markdown("<div class='box'>", unsafe_allow_html=True)
st.markdown("<div class='heart'>Lola te amo, metele ganas a las pruebas, te amo ❤️</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)
