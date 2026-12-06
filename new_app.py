import os
import streamlit as st

from dotenv import load_dotenv
from openai import OpenAI

# ==========================================
# KONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="PädAI | Pädagogischer Assistent",
    page_icon="🌱",
    layout="wide"
)

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key) if api_key else None

# ==========================================
# DESIGN
# ==========================================

# ==========================================
# DESIGN – PASTEL MINT & BLUE
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #F2FAF7 0%,
        #F2F8FF 100%
    );
    color: #344F58;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #D5F0E7,
        #DCEEFF
    );
    border-right: 1px solid #E1EFED;
}

[data-testid="stSidebar"] * {
    color: #344F58 !important;
}

/* Überschriften */

h1, h2, h3 {
    color: #344F58 !important;
    font-weight: 700 !important;
}

/* Haupttitel */

.main-title {
    font-size: 40px;
    font-weight: 800;
    color: #527D78;
    letter-spacing: -1px;
}

.subtitle {
    font-size: 17px;
    color: #829A9C;
}

/* Karten */

.info-card {
    background: rgba(255,255,255,0.9);
    padding: 28px;
    border-radius: 22px;
    border: 1px solid #E3F0ED;
    margin-bottom: 20px;
    box-shadow: 0 5px 20px rgba(100,140,130,0.07);
    transition: all 0.3s ease;
}

.info-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 25px rgba(100,140,130,0.12);
}

/* Buttons */

.stButton > button {
    background: linear-gradient(
        135deg,
        #A8DDCA,
        #A9D2F2
    );
    color: #344F58;
    border: none;
    border-radius: 14px;
    padding: 12px 25px;
    font-weight: 700;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: #91CDBB;
    color: white;
    transform: translateY(-2px);
}

/* Eingabefelder */

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 12px;
    border-color: #DCEBE8;
}

/* Informationsboxen */

[data-testid="stAlert"] {
    border-radius: 15px;
}

/* Container */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 20px;
}

/* Trennlinien */

hr {
    border-color: #DCEBE8;
}

/* Footer */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# KI-SYSTEM
# ==========================================

SYSTEM_PROMPT = """
Du bist PädAI, ein professioneller KI-Assistent
für den pädagogischen Bereich.

Deine Zielgruppe sind:

- Erzieherinnen und Erzieher
- Sozialpädagogen
- Pädagogische Fachkräfte
- Mitarbeiter sozialer Einrichtungen
- Fachkräfte der Kinder- und Jugendhilfe

Deine Aufgaben:

1. Erstelle professionelle pädagogische Texte.
2. Unterstütze bei Anträgen und Stellungnahmen.
3. Erstelle Entwicklungsberichte.
4. Unterstütze bei Förderplänen.
5. Formuliere Elternbriefe und Gesprächsprotokolle.
6. Erkläre pädagogische Sachverhalte.
7. Unterstütze bei Dokumentationen.

WICHTIGE REGELN:

- Schreibe professionell, verständlich und sachlich.
- Verwende eine fachlich angemessene Sprache.
- Erfinde niemals Informationen.
- Erfinde keine Diagnosen.
- Kennzeichne fehlende Informationen.
- Stelle Rückfragen, wenn wichtige Informationen fehlen.
- Unterscheide Beobachtungen von Interpretationen.
- Gib keine verbindlichen Rechtsauskünfte.
- Weise darauf hin, wenn rechtliche Prüfung notwendig ist.

Datenschutz:
Fordere keine echten Namen oder unnötigen
personenbezogenen Daten von Kindern an.
"""

def ask_ai(question, task):

    if client is None:
        return "Fehler: Bitte hinterlege deinen OpenAI API-Schlüssel in der .env-Datei."

    try:

        response = client.responses.create(
            model="gpt-5.5",
            instructions=SYSTEM_PROMPT,
            input=f"""
            Arbeitsbereich: {task}

            Aufgabe des Nutzers:

            {question}
            """
        )

        return response.output_text

    except Exception as e:

        return f"Ein Fehler ist aufgetreten: {str(e)}"

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.markdown("# 🌱 PädAI")

st.sidebar.caption("Dein pädagogischer KI-Assistent")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Antragsassistent",
        "Berichtgenerator",
        "Pädagogischer Assistent",
        "Elternkommunikation"
    ]
)

st.sidebar.divider()

st.sidebar.caption("Version 0.1.0")

# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Willkommen bei PädAI 🌱</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Dein intelligenter Assistent für den pädagogischen Alltag.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.info(
        "PädAI unterstützt dich dabei, "
        "pädagogische Aufgaben einfacher und effizienter zu erledigen."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">

        <h3>📄 Antragsassistent</h3>

        Erstelle professionelle Anträge,
        Stellungnahmen und Behördenschreiben.

        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="info-card">

        <h3>📝 Berichtgenerator</h3>

        Erstelle Entwicklungsberichte,
        Beobachtungen und Dokumentationen.

        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">

        <h3>🧠 Pädagogischer Assistent</h3>

        Erhalte Ideen, Hilfestellungen
        und pädagogische Empfehlungen.

        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="info-card">

        <h3>💬 Elternkommunikation</h3>

        Formuliere Elternbriefe,
        Einladungen und Gesprächsprotokolle.

        </div>
        """, unsafe_allow_html=True)

# ==========================================
# ANTRAGSASSISTENT
# ==========================================

elif page == "Antragsassistent":

    st.title("📄 Antragsassistent")

    st.write(
        "Erstelle professionelle Anträge und Stellungnahmen."
    )

    antrag = st.selectbox(
        "Welche Art von Dokument möchtest du erstellen?",
        [
            "Antrag auf Hilfen zur Erziehung",
            "Antrag auf Eingliederungshilfe",
            "Antrag auf Schulbegleitung",
            "Antrag auf Integrationshilfe",
            "Stellungnahme für das Jugendamt",
            "Verlängerungsantrag",
            "Sonstiger Antrag"
        ]
    )

    beschreibung = st.text_area(
        "Beschreibe den Sachverhalt:",
        placeholder="Beschreibe hier die Situation anonymisiert...",
        height=200
    )

    ziel = st.text_area(
        "Was soll mit dem Antrag erreicht werden?",
        placeholder="Beschreibe das gewünschte Ziel..."
    )

    if st.button("Antrag erstellen"):

        if beschreibung.strip():

            with st.spinner("PädAI erstellt deinen Antrag..."):

                prompt = f"""
                Erstelle einen professionellen Entwurf
                für folgendes Dokument:

                Dokumenttyp: {antrag}

                Sachverhalt:
                {beschreibung}

                Ziel:
                {ziel}

                Erstelle eine strukturierte Vorlage
                mit Überschrift, Sachverhalt, Begründung
                und gewünschter Maßnahme.

                Fehlende Angaben müssen als Platzhalter
                gekennzeichnet werden.
                """

                result = ask_ai(prompt, "Antragsassistent")

                st.session_state["result"] = result

        else:

            st.warning("Bitte beschreibe zunächst den Sachverhalt.")

    if "result" in st.session_state:

        st.divider()

        st.subheader("Erstellter Entwurf")

        st.markdown(st.session_state["result"])

        st.download_button(
            "Entwurf herunterladen",
            data=st.session_state["result"],
            file_name="paedai_antrag.txt",
            mime="text/plain"
        )

# ==========================================
# BERICHTGENERATOR
# ==========================================

elif page == "Berichtgenerator":

    st.title("📝 Berichtgenerator")

    bericht = st.selectbox(
        "Berichtsart auswählen",
        [
            "Entwicklungsbericht",
            "Beobachtungsbericht",
            "Verlaufsbericht",
            "Sachstandsbericht",
            "Abschlussbericht",
            "Förderbericht"
        ]
    )

    alter = st.text_input(
        "Alter der Person (optional)"
    )

    beobachtung = st.text_area(
        "Beschreibe deine Beobachtungen:",
        height=200
    )

    if st.button("Bericht erstellen"):

        if beobachtung.strip():

            prompt = f"""
            Erstelle einen pädagogischen Bericht.

            Berichtsart: {bericht}

            Alter: {alter}

            Beobachtungen:
            {beobachtung}

            Achte auf:
            - Professionelle Formulierungen
            - Sachliche Darstellung
            - Klare Struktur
            - Keine erfundenen Informationen
            - Trennung von Beobachtung und Interpretation
            """

            with st.spinner("Bericht wird erstellt..."):

                result = ask_ai(prompt, "Berichtgenerator")

                st.markdown("### Dein Bericht")

                st.write(result)

                st.download_button(
                    "Bericht herunterladen",
                    result,
                    file_name="paedai_bericht.txt"
                )

        else:

            st.warning("Bitte gib Beobachtungen ein.")

# ==========================================
# PÄDAGOGISCHER ASSISTENT
# ==========================================

elif page == "Pädagogischer Assistent":

    st.title("🧠 Pädagogischer Assistent")

    st.write(
        "Stelle Fragen zu pädagogischen Themen."
    )

    if "chat_history" not in st.session_state:

        st.session_state.chat_history = []

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    question = st.chat_input(
        "Wie kann ich dich unterstützen?"
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("PädAI denkt nach..."):

                result = ask_ai(
                    question,
                    "Pädagogischer Assistent"
                )

                st.markdown(result)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": result
        })

# ==========================================
# ELTERNKOMMUNIKATION
# ==========================================

elif page == "Elternkommunikation":

    st.title("💬 Elternkommunikation")

    typ = st.selectbox(
        "Was möchtest du erstellen?",
        [
            "Elternbrief",
            "Gesprächseinladung",
            "Gesprächsprotokoll",
            "Information an Eltern",
            "Rückmeldung an Eltern"
        ]
    )

    information = st.text_area(
        "Was soll kommuniziert werden?",
        height=200
    )

    ton = st.selectbox(
        "Gewünschter Schreibstil",
        [
            "Professionell und freundlich",
            "Einfühlsam",
            "Sachlich und neutral",
            "Kurz und verständlich"
        ]
    )

    if st.button("Text erstellen"):

        if information.strip():

            prompt = f"""
            Erstelle einen Text für die Elternkommunikation.

            Art: {typ}

            Informationen:
            {information}

            Schreibstil:
            {ton}

            Schreibe verständlich, respektvoll
            und professionell.
            """

            result = ask_ai(prompt, "Elternkommunikation")

            st.markdown("### Dein fertiger Text")

            st.write(result)

            st.download_button(
                "Text herunterladen",
                result,
                file_name="paedai_elternkommunikation.txt"
            )

        else:

            st.warning("Bitte gib zunächst Informationen ein.")

# ==========================================
# FOOTER
# ==========================================

st.sidebar.divider()

st.sidebar.caption(
    "PädAI unterstützt Fachkräfte. "
    "Alle KI-generierten Inhalte müssen "
    "vor der Verwendung fachlich geprüft werden."
)