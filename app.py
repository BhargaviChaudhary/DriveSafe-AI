
import streamlit as st
import html

from retrieval import load_policy_documents, search_documents
from chatbot import generate_answer


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="DriveSafe AI | Insurance Assistant",
    page_icon="drivesafe_main_logo.png",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================================================
# CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

.stApp, .stApp * {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 82% 12%, rgba(160,133,226,.19), transparent 32%),
        radial-gradient(ellipse at 8% 75%, rgba(126,167,238,.14), transparent 32%),
        linear-gradient(135deg,#faf9fd,#f7f5fc);
    color: #302542;
}

[data-testid="stAppViewContainer"] {
    background: transparent;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stToolbar"] {
    display: none;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1100px;
    padding-top: 10px;
    padding-bottom: 75px;
}

/* HIDE SIDEBAR */

[data-testid="stSidebar"] {
    display: none;
}

/* HEADER */

.top-title {
    font-size: 15px;
    font-weight: 800;
    color: #352849;
}

.top-subtitle {
    font-size: 10px;
    color: #92889e;
    margin-top: 2px;
}

.online {
    display: inline-block;
    color: #32845f;
    background: #eaf7f0;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
}

/* WELCOME */

.welcome {
    text-align: center;
    padding: 17px 10px 10px;
}

.welcome h1 {
    font-size: 30px;
    font-weight: 800;
    color: #302542;
    margin: 0 0 5px;
    letter-spacing: -.8px;
}

.welcome span {
    color: #805ed4;
}

.welcome p {
    color: #92889e;
    font-size: 13px;
    line-height: 1.7;
    margin-bottom: 8px;
}

.welcome-labels {
    display: flex;
    justify-content: center;
    gap: 9px;
    flex-wrap: wrap;
    margin: 12px 0 16px;
}

.welcome-label {
    background: rgba(255,255,255,.75);
    border: 1px solid #e9e2f2;
    padding: 6px 11px;
    border-radius: 20px;
    font-size: 10px;
    color: #77698e;
}

/* CHAT */

.chat-row {
    display: flex;
    gap: 12px;
    margin: 23px 0;
    align-items: flex-start;
}

.chat-row.user {
    justify-content: flex-end;
}

.chat-bubble {
    max-width: 78%;
    padding: 15px 19px;
    border-radius: 17px;
    font-size: 14px;
    line-height: 1.8;
    overflow-wrap: anywhere;
}

.assistant-bubble {
    background: white;
    color: #40364d;
    border: 1px solid #eee9f3;
    border-top-left-radius: 5px;
    box-shadow: 0 4px 18px rgba(50,35,80,.045);
}

.user-bubble {
    background: linear-gradient(135deg,#7958d2,#8c6ce0);
    color: white;
    border-top-right-radius: 5px;
}

.supported {
    display: inline-block;
    color: #287a56;
    background: #e9f7ef;
    padding: 5px 11px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    margin-top: 8px;
}

[data-testid="stExpander"] {
    background: white;
    border: 1px solid #eee7f5;
    border-radius: 12px;
    margin-top: 8px;
}

/* CHAT INPUT */

[data-testid="stChatInput"] {
    background: white !important;
    border: 1px solid #ded5ed !important;
    border-radius: 17px !important;
    box-shadow: 0 5px 22px rgba(70,50,110,.08);
}

[data-testid="stChatInput"] textarea {
    color: #3b304a !important;
    background: white !important;
}

[data-testid="stChatInput"] button {
    background: #7958d2 !important;
    color: white !important;
    border-radius: 11px !important;
}

/* MOBILE */

@media(max-width:700px) {

    .welcome h1 {
        font-size: 24px;
    }

    .chat-bubble {
        max-width: 88%;
        font-size: 13px;
    }

    .top-title {
        font-size: 13px;
    }

    .top-subtitle {
        font-size: 9px;
    }

}

</style>
""", unsafe_allow_html=True)


# ==================================================
# HTML RENDER HELPER
# ==================================================

def render_html(content):
    st.html(content)


# ==================================================
# LOAD POLICY DOCUMENTS
# ==================================================

@st.cache_resource
def get_documents():
    return load_policy_documents()


documents = get_documents()


# ==================================================
# SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# ==================================================
# LOAD HEADER
# ==================================================

header_logo, header_title, header_status = st.columns(
    [0.12, 0.68, 0.20]
)

with header_logo:
    st.image(
        "drivesafe_main_logo.png",
        width=55
    )

with header_title:
    render_html("""
    <div style="padding-top:5px;">
        <div class="top-title">DriveSafe Insurance AI</div>
        <div class="top-subtitle">
            Your trusted motor insurance assistant
        </div>
    </div>
    """)

with header_status:
    render_html("""
    <div style="text-align:right;padding-top:12px;">
        <span class="online">● Online</span>
    </div>
    """)


# ==================================================
# WELCOME SCREEN
# ==================================================

if not st.session_state.messages:

    logo_left, logo_center, logo_right = st.columns([1, 1, 1])

    with logo_center:
        st.image(
            "drivesafe_main_logo.png",
            width=115
        )

    render_html("""
    <div class="welcome">

        <h1>
            Hello! <span>How can I help?</span>
        </h1>

        <p>
            Welcome to DriveSafe AI.<br>
            Understand your motor insurance policy with ease.
        </p>

        <div class="welcome-labels">
            <div class="welcome-label">🛡️ Policy Coverage</div>
            <div class="welcome-label">🚗 Motor Insurance</div>
            <div class="welcome-label">📄 Policy Guidance</div>
        </div>

    </div>
    """)


# ==================================================
# MESSAGE DISPLAY
# ==================================================

def render_message(message):

    content = html.escape(
        str(message["content"])
    ).replace("\n", "<br>")

    if message["role"] == "user":

        render_html(f"""
        <div class="chat-row user">
            <div class="chat-bubble user-bubble">
                {content}
            </div>
            <div class="chat-bubble user-bubble"
                 style="padding:10px 12px;font-size:11px;">
                You
            </div>
        </div>
        """)

    else:

        avatar_col, message_col = st.columns([0.10, 0.90])

        with avatar_col:
            st.image(
                "drivesafe_ai_avatar.png",
                width=55
            )

        with message_col:
            render_html(f"""
            <div class="chat-bubble assistant-bubble">
                {content}
            </div>
            """)

        if message.get("source_quote"):
            with st.expander("📄 View policy reference"):
                st.write(message["source_quote"])

        if message.get("is_supported") is True:
            render_html(
                '<span class="supported">✓ Supported by policy</span>'
            )


for message in st.session_state.messages:
    render_message(message)


# ==================================================
# CHAT INPUT
# ==================================================

question = st.chat_input(
    "Ask anything about your car insurance policy..."
)

if st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None


# ==================================================
# AI RESPONSE GENERATION
# ==================================================

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    retrieved_documents = search_documents(
        question,
        documents
    )

    conversation_history = [
        {
            "role": message["role"],
            "content": message["content"]
        }
        for message in st.session_state.messages[:-1]
    ]

    try:
        with st.spinner("DriveSafe AI is thinking..."):

            answer = generate_answer(
                question,
                retrieved_documents,
                conversation_history
            )

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer["reply"],
            "source_quote": answer["source_quote"],
            "is_supported": answer["is_supported"]
        })

    except Exception as error:
        st.error("Something went wrong. Please try again.")
        st.exception(error)

    st.rerun()
