import streamlit as st

st.set_page_config(
    page_title="Taschenrechner",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Taschenrechner")

# Zustand initialisieren
if "display" not in st.session_state:
    st.session_state.display = ""

# Funktionen
def eingabe(wert):
    st.session_state.display += wert


def loeschen():
    st.session_state.display = ""


def zurueck():
    st.session_state.display = st.session_state.display[:-1]


def berechnen():
    try:
        ausdruck = st.session_state.display

        # Nur erlaubte Zeichen
        erlaubte_zeichen = "0123456789+-*/(). "

        if not all(zeichen in erlaubte_zeichen for zeichen in ausdruck):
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


# Anzeige
st.text_input(
    "Anzeige",
    value=st.session_state.display,
    disabled=True
)

st.write("")


# Erste Reihe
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


# Zweite Reihe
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


# Dritte Reihe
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


# Vierte Reihe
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


# Fünfte Reihe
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
