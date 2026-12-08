import base64
import os
import streamlit as st

# ============================================================
# Page Configuration
# ============================================================
st.set_page_config(
    page_title="Winsquare MIS Dashboard",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# AUTO-GENERATED BOT MESSAGE & SMART HELP LOGIC (100% ENGLISH)
# ============================================================
AUTO_WELCOME_MSG = (
    "👋 **Welcome to Winsquare MIS Dashboard!**\n\n"
    "Ask me anything about our modules:\n"
    "• **Requirement Sheet Engine** — Multi-sheet BOQ merge & non-frosted glass SQFT sheet\n"
    "• **Window Details** — Window codes, dimensions & special glass breakdown\n"
    "• **Glass & PI Verification** — Proforma Invoice qty/rate cross-checks\n"
    "• **OC Preparation** — Quotation parsing & dynamic code splitting (A..Z, AA..AZ)\n"
    "• **Automated Rate Update Engine** — PDF/Excel master price sync & audit logs"
)

if "mis_chat_history_en" not in st.session_state:
    st.session_state.mis_chat_history_en = [
        {"role": "assistant", "content": AUTO_WELCOME_MSG}
    ]


def generate_bot_reply(user_query: str) -> str:
    q = user_query.lower().strip()
    if any(k in q for k in ["requirement", "frosted", "sqft", "merge", "boq"]):
        return (
            "**Requirement Sheet Engine:** Upload multi-sheet BOQ Excel files to merge records, "
            "automatically exclude non-toughened frosted glass, calculate SQFT, and generate the "
            "official requirement sheet."
        )
    if any(k in q for k in ["window", "detail", "glass spec", "special"]):
        return (
            "**Window Details:** Parses measurement tables and quotation block layouts to summarize "
            "window codes, dimensions, thickness, quantities, and special glass SQFT."
        )
    if any(k in q for k in ["pi", "verification", "invoice", "mismatch"]):
        return (
            "**Glass & PI Verification:** Cross-checks Glass Proforma Invoices against quantities "
            "and rates to validate pricing and detect mismatches automatically."
        )
    if any(k in q for k in ["oc", "quotation", "split", "drawing", "aa", "ab", "pdf"]):
        return (
            "**OC Preparation Engine:** Extracts quotation data from Excel or PDF, dynamically splits "
            "quantities (A..Z, 27+ -> AA, AB...), aligns group drawings, and generates the MEASUREMENT sheet."
        )
    if any(k in q for k in ["rate", "price", "laminated", "multiplier", "audit"]):
        return (
            "**Automated Rate Update Engine:** Syncs Profile, Reinforcement, and Hardware rates from "
            "PDF/Excel price lists into target templates with multiplier support, highlights, and audit logs."
        )
    return (
        "I can help you with **Requirement Sheet Engine**, **Window Details**, "
        "**Glass & PI Verification**, **OC Preparation**, and **Automated Rate Update Engine**. "
        "Please type your question!"
    )


# ============================================================
# HELPER: LOAD LOGO AS BASE64 FOR HTML EMBEDDING
# ============================================================
logo_html = ""
logo_path = "logo.png"

if os.path.exists(logo_path):
    with open(logo_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode()
    logo_html = f'<img src="data:image/png;base64,{encoded_string}" class="hero-logo" alt="Winsquare Logo">'


# ============================================================
# ENTERPRISE UI STYLING & BOTTOM-RIGHT FLOATING BOT
# ============================================================
st.markdown(
    """
    <!-- FontAwesome Vector Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #f8fafc !important;
        color: #0f172a !important;
    }

    #MainMenu, footer, header {
        visibility: hidden;
    }

    .main .block-container {
        padding-top: 3rem !important;
        padding-bottom: 5.5rem !important;
        max-width: 1280px !important;
    }

    /* Top Hero Banner with Logo Integration */
    .hero-banner {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        border-radius: 16px;
        padding: 32px 40px;
        color: #ffffff;
        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.12);
        margin-bottom: 32px;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }

    .hero-title {
        font-size: 28px;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: #ffffff;
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .hero-subtitle {
        font-size: 14px;
        color: #94a3b8;
        margin-top: 6px;
        font-weight: 500;
    }

    .hero-logo {
        height: 60px;
        width: auto;
        max-width: 180px;
        object-fit: contain;
        background: rgba(255, 255, 255, 0.95);
        padding: 6px 12px;
        border-radius: 8px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
    }

    /* Executive Module Card */
    .module-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 24px;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        transition: all 0.25s ease;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }

    .module-card:hover {
        border-color: #2563eb;
        transform: translateY(-3px);
        box-shadow: 0 12px 20px -4px rgba(37, 99, 235, 0.08);
    }

    /* Icon Container */
    .icon-box {
        width: 44px;
        height: 44px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        margin-bottom: 16px;
    }

    .icon-engine { background-color: #eff6ff; color: #2563eb; }
    .icon-window { background-color: #f0fdf4; color: #16a34a; }
    .icon-glass  { background-color: #faf5ff; color: #9333ea; }
    .icon-oc     { background-color: #fff7ed; color: #ea580c; }
    .icon-rate   { background-color: #ecfdf5; color: #0d9488; }

    .module-title {
        font-size: 18px;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 8px;
    }

    .module-desc {
        font-size: 13.5px;
        color: #64748b;
        line-height: 1.6;
        margin-bottom: 20px;
    }

    .web-link {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-size: 14px;
        font-weight: 600;
        color: #2563eb;
        text-decoration: none !important;
        transition: all 0.2s ease;
    }

    .web-link:hover {
        color: #1d4ed8;
        gap: 12px;
    }

    /* Bottom-Right Corner Floating AI Help Popover */
    div[data-testid="stPopover"] {
        position: fixed !important;
        bottom: 58px !important;
        right: 24px !important;
        left: auto !important;
        top: auto !important;
        width: auto !important;
        z-index: 999999 !important;
    }

    div[data-testid="stPopover"] > div,
    div[data-testid="stPopover"] > div > button {
        width: auto !important;
        min-width: 120px !important;
    }

    div[data-testid="stPopover"] > div > button {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 999px !important;
        padding: 10px 18px !important;
        font-weight: 700 !important;
        box-shadow: 0 10px 25px rgba(37, 99, 235, 0.35) !important;
    }

    div[data-testid="stPopover"] > div > button p,
    div[data-testid="stPopover"] > div > button span {
        color: #ffffff !important;
        font-size: 13.5px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# MODULE LIVE LINKS SETUP
# ============================================================
REQUIREMENT_ENGINE_URL = "https://requirement-sheet-engine.streamlit.app/"
WINDOW_DETAILS_URL = "https://window-details.streamlit.app/"
GLASS_PI_VERIFICATION_URL = "https://glass-pi-verification.streamlit.app/"
OC_PREPARATION_URL = "https://oc-preparation.streamlit.app/"
RATE_UPDATE_ENGINE_URL = "https://automated-rate-update-engine.streamlit.app/"

# ============================================================
# HEADER WITH INTEGRATED LOGO
# ============================================================
st.markdown(
    f"""
    <div class="hero-banner">
        <div>
            <div class="hero-title">
                <i class="fa-solid fa-chart-line"></i> Winsquare MIS DASHBOARD
            </div>
            <div class="hero-subtitle">Central Gateway for Processing, BOQ Extraction & Project Management Modules</div>
        </div>
        {logo_html}
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# ROW 1: 3-COLUMN LAYOUT
# ============================================================
row1_col1, row1_col2, row1_col3 = st.columns(3, gap="medium")

with row1_col1:
    st.markdown(
        f"""
        <div class="module-card">
            <div>
                <div class="icon-box icon-engine"><i class="fa-solid fa-file-invoice-dollar"></i></div>
                <div class="module-title">Requirement Sheet Engine</div>
                <div class="module-desc">
                    Multi-sheet BOQ Excel processing, automatic non-frosted glass extraction, SQFT auto-calculation, and official requirement sheet generation.
                </div>
            </div>
            <div>
                <hr style="border: 0; border-top: 1px solid #f1f5f9; margin-bottom: 16px;">
                <a href="{REQUIREMENT_ENGINE_URL}" target="_blank" class="web-link">
                    Launch Module <i class="fa-solid fa-arrow-right-long"></i>
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with row1_col2:
    st.markdown(
        f"""
        <div class="module-card">
            <div>
                <div class="icon-box icon-window"><i class="fa-solid fa-border-all"></i></div>
                <div class="module-title">Window Details</div>
                <div class="module-desc">
                    Comprehensive window codes directory, profile specifications, hardware details, and component level breakdowns.
                </div>
            </div>
            <div>
                <hr style="border: 0; border-top: 1px solid #f1f5f9; margin-bottom: 16px;">
                <a href="{WINDOW_DETAILS_URL}" target="_blank" class="web-link">
                    Launch Module <i class="fa-solid fa-arrow-right-long"></i>
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with row1_col3:
    st.markdown(
        f"""
        <div class="module-card">
            <div>
                <div class="icon-box icon-glass"><i class="fa-solid fa-chart-pie"></i></div>
                <div class="module-title">Glass & PI Verification</div>
                <div class="module-desc">
                    Glass Proforma Invoice verification, quantity cross-checks, rate validation system, and automated mismatch detection.
                </div>
            </div>
            <div>
                <hr style="border: 0; border-top: 1px solid #f1f5f9; margin-bottom: 16px;">
                <a href="{GLASS_PI_VERIFICATION_URL}" target="_blank" class="web-link">
                    Launch Module <i class="fa-solid fa-arrow-right-long"></i>
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ============================================================
# ROW 2: OC PREPARATION & AUTOMATED RATE UPDATE ENGINE
# ============================================================
row2_col1, row2_col2, row2_col3 = st.columns(3, gap="medium")

with row2_col1:
    st.markdown(
        f"""
        <div class="module-card">
            <div>
                <div class="icon-box icon-oc"><i class="fa-solid fa-file-signature"></i></div>
                <div class="module-title">OC Preparation</div>
                <div class="module-desc">
                    PREPARING OC BY USING QUOTATION FILE, IT IS AUTOMATION PERFORMER
                </div>
            </div>
            <div>
                <hr style="border: 0; border-top: 1px solid #f1f5f9; margin-bottom: 16px;">
                <a href="{OC_PREPARATION_URL}" target="_blank" class="web-link">
                    Launch Module <i class="fa-solid fa-arrow-right-long"></i>
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with row2_col2:
    st.markdown(
        f"""
        <div class="module-card">
            <div>
                <div class="icon-box icon-rate"><i class="fa-solid fa-tags"></i></div>
                <div class="module-title">Automated Rate Update Engine</div>
                <div class="module-desc">
                    Synchronize Profile, Reinforcement & Hardware rates from PDF/Excel price lists with audit logs and sheet preservation.
                </div>
            </div>
            <div>
                <hr style="border: 0; border-top: 1px solid #f1f5f9; margin-bottom: 16px;">
                <a href="{RATE_UPDATE_ENGINE_URL}" target="_blank" class="web-link">
                    Launch Module <i class="fa-solid fa-arrow-right-long"></i>
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ============================================================
# BOTTOM-RIGHT AI HELP BOT (AUTO MESSAGE + INTERACTIVE CHAT)
# ============================================================
with st.popover("🤖 AI Help"):
    st.markdown("### Winsquare AI Assistant")
    st.caption("Auto-generated guidance & quick module help")

    for msg in st.session_state.mis_chat_history_en:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    q_col1, q_col2 = st.columns(2)
    with q_col1:
        if st.button("OC Split Help", use_container_width=True):
            prompt_txt = "How does OC quantity splitting work?"
            st.session_state.mis_chat_history_en.append({"role": "user", "content": prompt_txt})
            st.session_state.mis_chat_history_en.append(
                {"role": "assistant", "content": generate_bot_reply(prompt_txt)}
            )
            st.rerun()
    with q_col2:
        if st.button("Rate Update Help", use_container_width=True):
            prompt_txt = "How does Automated Rate Update Engine work?"
            st.session_state.mis_chat_history_en.append({"role": "user", "content": prompt_txt})
            st.session_state.mis_chat_history_en.append(
                {"role": "assistant", "content": generate_bot_reply(prompt_txt)}
            )
            st.rerun()

    user_prompt = st.chat_input("Ask help about any module...")
    if user_prompt:
        st.session_state.mis_chat_history_en.append({"role": "user", "content": user_prompt})
        st.session_state.mis_chat_history_en.append(
            {"role": "assistant", "content": generate_bot_reply(user_prompt)}
        )
        st.rerun()
