import streamlit as st

# --------------------------------------------------
# Seite konfigurieren
# --------------------------------------------------

st.set_page_config(
    page_title="Red Calculator",
    page_icon="🧮",
    layout="centered"
)


# --------------------------------------------------
# CSS - Schwarz / Rot Design
# --------------------------------------------------

st.markdown("""
<style>

    /* Gesamte Seite */
    .stApp {
        background-color: #0a0a0a;
        color: white;
    }

    /* Überschrift */
    h1 {
        color: #ff1a1a;
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        margin-bottom: 30px;
    }

    /* Anzeige */
    div[data-testid="stTextInput"] input {
        background-color: #151515;
        color: #ff3333;
        border: 2px solid #ff1a1a;
        border-radius: 12px;
        font-size: 28px;
        font-weight: bold;
        text-align: right;
        padding: 15px;
    }

    /* Alle Buttons */
    .stButton > button {
        width: 100%;
        height: 65px;
        background-color: #1a1a1a;
        color: white;
        border: 2px solid #cc0000;
        border-radius: 12px;
        font-size: 22px;
        font-weight: bold;
        transition: 0.2s;
    }

    /* Button beim Darüberfahren */
    .stButton > button:hover {
        background-color: #cc0000;
        color: white;
        border: 2px solid #ff3333;
    }

    /* Button beim Anklicken */
    .stButton > button:active {
        background-color: #ff1a1a;
        transform: scale(0.96);
    }

    /* Abstand zwischen den Reihen */
    div[data-testid="column"] {
        padding: 4px;
    }

    /* Trennlinie */
    hr {
        border-color: #cc0000;
    }

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# Titel
# --------------------------------------------------

st.title("🧮 RED CALCULATOR")


# --------------------------------------------------
# Session State
# --------------------------------------------------

if "display" not in st.session_state:
    st.session_state.display = ""


# --------------------------------------------------
# Funktionen
# --------------------------------------------------

def eingabe(wert):
    st.session_state.display += wert


def loeschen():
    st.session_state.display = ""


def zurueck():
    st.session_state.display = st.session_state.display[:-1]


def berechnen():
    try:
        ausdruck = st.session_state.display

        erlaubte_zeichen = "0123456789+-*/(). "

        if not all(
            zeichen in erlaubte_zeichen
            for zeichen in ausdruck
        ):
            raise ValueError

        if not ausdruck:
            return

        ergebnis = eval(
            ausdruck,
            {"__builtins__": None},
            {}
        )

        st.session_state.display = str(ergebnis)

    except ZeroDivisionError:
        st.session_state.display = "Fehler"

    except Exception:
        st.session_state.display = "Fehler"


# --------------------------------------------------
# Anzeige
# --------------------------------------------------

st.text_input(
    "Anzeige",
    value=st.session_state.display,
    disabled=True,
    label_visibility="collapsed"
)

st.write("")


# --------------------------------------------------
# Button-Reihe 1
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button(
        "C",
        use_container_width=True,
        on_click=loeschen
    )

with col2:
    st.button(
        "⌫",
        use_container_width=True,
        on_click=zurueck
    )

with col3:
    st.button(
        "(",
        use_container_width=True,
        on_click=eingabe,
        args=("(",)
    )

with col4:
    st.button(
        ")",
        use_container_width=True,
        on_click=eingabe,
        args=(")",)
    )


# --------------------------------------------------
# Button-Reihe 2
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button(
        "7",
        use_container_width=True,
        on_click=eingabe,
        args=("7",)
    )

with col2:
    st.button(
        "8",
        use_container_width=True,
        on_click=eingabe,
        args=("8",)
    )

with col3:
    st.button(
        "9",
        use_container_width=True,
        on_click=eingabe,
        args=("9",)
    )

with col4:
    st.button(
        "÷",
        use_container_width=True,
        on_click=eingabe,
        args=("/",)
    )


# --------------------------------------------------
# Button-Reihe 3
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button(
        "4",
        use_container_width=True,
        on_click=eingabe,
        args=("4",)
    )

with col2:
    st.button(
        "5",
        use_container_width=True,
        on_click=eingabe,
        args=("5",)
    )

with col3:
    st.button(
        "6",
        use_container_width=True,
        on_click=eingabe,
        args=("6",)
    )

with col4:
    st.button(
        "×",
        use_container_width=True,
        on_click=eingabe,
        args=("*",)
    )


# --------------------------------------------------
# Button-Reihe 4
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button(
        "1",
        use_container_width=True,
        on_click=eingabe,
        args=("1",)
    )

with col2:
    st.button(
        "2",
        use_container_width=True,
        on_click=eingabe,
        args=("2",)
    )

with col3:
    st.button(
        "3",
        use_container_width=True,
        on_click=eingabe,
        args=("3",)
    )

with col4:
    st.button(
        "−",
        use_container_width=True,
        on_click=eingabe,
        args=("-",)
    )


# --------------------------------------------------
# Button-Reihe 5
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button(
        "0",
        use_container_width=True,
        on_click=eingabe,
        args=("0",)
    )

with col2:
    st.button(
        ".",
        use_container_width=True,
        on_click=eingabe,
        args=(".",)
    )

with col3:
    st.button(
        "=",
        use_container_width=True,
        on_click=berechnen
    )

with col4:
    st.button(
        "+",
        use_container_width=True,
        on_click=eingabe,
        args=("+",)
    )


# --------------------------------------------------
# Fußzeile
# --------------------------------------------------

st.markdown("---")

st.markdown(
    "<p style='text-align:center; color:#777;'>"
    "RED CALCULATOR • Python & Streamlit"
    "</p>",
    unsafe_allow_html=True
)
