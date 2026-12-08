import base64
import os
import re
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
# PREDICTABLE ENGLISH AI ASSISTANT ENGINE
# ============================================================
AUTO_WELCOME_MSG = (
    "👋 **Welcome to Winsquare MIS Dashboard!**\n\n"
    "Ask me anything about our modules (or click a quick button below):\n"
    "• **Requirement Sheet Engine** — Multi-sheet BOQ merge & non-frosted glass SQFT sheet\n"
    "• **Window Details** — Window codes, dimensions & special glass breakdown\n"
    "• **Glass & PI Verification** — Proforma Invoice qty/rate cross-checks\n"
    "• **OC Preparation** — Quotation parsing, dynamic code splitting (A..Z, AA..AZ) & drawing alignment\n"
    "• **Automated Rate Update Engine** — PDF/Excel master price sync & audit logs"
)

if "mis_chat_history_predictable_v2" not in st.session_state:
    st.session_state.mis_chat_history_predictable_v2 = [
        {"role": "assistant", "content": AUTO_WELCOME_MSG}
    ]


def _has_any(text: str, patterns: list[str]) -> bool:
    return any(re.search(p, text) for p in patterns)


def generate_bot_reply(user_query: str) -> str:
    q = re.sub(r"[^a-z0-9\s]", " ", user_query.lower())
    q = re.sub(r"\s+", " ", q).strip()

    if not q:
        return (
            "Please enter a question about **Requirement Sheet Engine**, **Window Details**, "
            "**Glass & PI Verification**, **OC Preparation**, or **Automated Rate Update Engine**."
        )

    is_greeting = _has_any(
        q,
        [
            r"^(hi|hello|hey|hii|hiii|namaskar|gm|good morning|good afternoon|good evening)$",
        ],
    )
    if is_greeting:
        return (
            "Hello! 👋 How can I help you today?\n\n"
            "You can ask about:\n"
            "• **OC Preparation** (how it works, splitting `A..Z` / `AA..AZ`, drawing alignment)\n"
            "• **Requirement Sheet Engine** (BOQ merge, frosted glass filter, SQFT)\n"
            "• **Window Details** (specs, thickness, special glass SQFT)\n"
            "• **Glass & PI Verification** (invoice cross-checks)\n"
            "• **Automated Rate Update Engine** (PDF/Excel rate sync & multipliers)"
        )

    asks_how_it_works = _has_any(
        q,
        [
            r"\bhow\b",
            r"\bwork",
            r"\bstep",
            r"\bprocess",
            r"\buse\b",
            r"\bexplain\b",
            r"\bflow\b",
        ],
    )

    # 1. OC Preparation — Specific sub-intents first
    is_oc = _has_any(
        q, [r"\boc\b", r"\bprepar\w*\b", r"\bquot\w*\b", r"\bmeasur\w*\b"]
    )
    is_split = _has_any(
        q,
        [
            r"\bsplit\w*\b",
            r"\bsuffix\w*\b",
            r"\baa\b",
            r"\bab\b",
            r"\ba z\b",
            r"\bquantit\w*\b",
        ],
    )
    is_drawing = _has_any(q, [r"\bdraw\w*\b", r"\bimag\w*\b", r"\balign\w*\b"])

    if is_split and (is_oc or asks_how_it_works or len(q.split()) <= 4):
        return (
            "**OC Preparation — Quantity Splitting Rule:**\n"
            "• When `Quantity > 1`, the base code (e.g., `W2` or `W2A` -> `W2`) is split sequentially.\n"
            "• Suffixes follow Excel-style lettering: `A..Z` for `1..26`, `AA..AZ` for `27..52`, `BA..BZ` for `53..78`, and so on.\n"
            "• Each split unit gets its own row with formula-driven SQFT (`=ROUND((G/304.8)*(H/304.8), 2)`)."
        )

    if is_drawing and (is_oc or asks_how_it_works or len(q.split()) <= 4):
        return (
            "**OC Preparation — Drawing Alignment:**\n"
            "• Extracts embedded group drawings from Excel sheets or PDF pages.\n"
            "• Places a single scaled drawing below each window group in the `MEASUREMENT` sheet so split rows stay grouped cleanly."
        )

    if is_oc:
        if asks_how_it_works:
            return (
                "**How OC Preparation Engine Works:**\n"
                "1. **Upload File:** Upload a quotation BOQ in `.xlsx`, `.xlsm`, or `.pdf` format.\n"
                "2. **Extract Blocks:** Reads window code, type, location, width/height, profile, glass, mesh, lock, remarks, and quantity.\n"
                "3. **Split Quantities:** Expands `Qty > 1` into `A..Z`, `AA..AZ`, etc.\n"
                "4. **Align Drawings & Export:** Places each group drawing below its rows and generates the formatted `MEASUREMENT` Excel sheet with SQFT formulas."
            )
        return (
            "**OC Preparation Engine Overview:**\n"
            "• **Inputs:** Quotation `.xlsx`, `.xlsm`, and `.pdf` files.\n"
            "• **Key Features:** Dynamic quantity splitting (`A..Z`, `AA..AZ`...), group drawing alignment, glass thickness extraction, and `MEASUREMENT` Excel export.\n"
            "• Ask *\"How does OC work?\"*, *\"How does OC splitting work?\"*, or *\"How are drawings aligned?\"* for details."
        )

    # 2. Requirement Sheet Engine
    is_req = _has_any(
        q, [r"\brequir\w*\b", r"\bboq\b", r"\bmerg\w*\b", r"\bfrost\w*\b", r"\bsqft\b"]
    )
    if is_req:
        if asks_how_it_works:
            return (
                "**How Requirement Sheet Engine Works:**\n"
                "1. **Upload BOQs:** Upload one or more multi-sheet BOQ Excel files (Standard BOQ & Glazings BOQ supported).\n"
                "2. **Filter & Merge:** Extracts window code, dimensions, qty, and glass spec while excluding non-toughened frosted glass.\n"
                "3. **Generate Sheet:** Calculates `SQFT` and `TTL SQFT`, builds OC/glass summaries, and exports the official Excel requirement sheet."
            )
        return (
            "**Requirement Sheet Engine Overview:**\n"
            "• **Purpose:** Merges multi-sheet BOQ files, excludes frosted glass (unless toughened frosted), and calculates glass SQFT.\n"
            "• **Output:** Official requirement Excel sheet with `SQFT`, `TTL SQFT`, and totals."
        )

    # 3. Window Details
    is_win = _has_any(
        q, [r"\bwind\w*\b", r"\bdetail\w*\b", r"\bspec\w*\b", r"\bthick\w*\b"]
    )
    if is_win:
        if asks_how_it_works:
            return (
                "**How Window Details Works:**\n"
                "1. **Select Mode:** Use Auto-Detect, Measurement Table, or Quotation Block Layout.\n"
                "2. **Parse & Classify:** Reads window codes, dimensions, thickness, quantity, and glass specifications, flagging special glass.\n"
                "3. **Review Analytics:** Displays KPIs, live preview, file/OC summary, and glass specification breakdown."
            )
        return (
            "**Window Details Overview:**\n"
            "• **Purpose:** Summarizes window codes/types, dimensions, quantities, glass specifications, and special glass SQFT across measurement and quotation layouts."
        )

    # 4. Glass & PI Verification
    is_pi = _has_any(
        q,
        [r"\bpi\b", r"\bverif\w*\b", r"\binvoic\w*\b", r"\bmismatch\w*\b", r"\bcross\b"],
    )
    if is_pi:
        if asks_how_it_works:
            return (
                "**How Glass & PI Verification Works:**\n"
                "1. **Load Data:** Bring in BOQ/requirement records and Glass Proforma Invoice (PI) items.\n"
                "2. **Cross-Check:** Compares quantities, dimensions/areas, and rates across items.\n"
                "3. **Flag Mismatches:** Highlights discrepancies so billing and glass orders can be verified before approval."
            )
        return (
            "**Glass & PI Verification Overview:**\n"
            "• **Purpose:** Cross-checks Glass Proforma Invoices against quantities and rates to catch mismatches early."
        )

    # 5. Automated Rate Update Engine
    is_rate = _has_any(
        q,
        [
            r"\brate\w*\b",
            r"\bpric\w*\b",
            r"\bmultipl\w*\b",
            r"\baudit\b",
            r"\bprofil\w*\b",
            r"\bhardwar\w*\b",
        ],
    )
    if is_rate:
        if asks_how_it_works:
            return (
                "**How Automated Rate Update Engine Works:**\n"
                "1. **Upload Files:** Upload the target price template (`.xlsx`) and updated rate master (`.pdf` or `.xlsx`).\n"
                "2. **Match & Apply:** Matches codes/items, applies optional multipliers, and updates rates while preserving existing sheets.\n"
                "3. **Verify & Export:** Reviews old vs. new rates, unmatched codes, and highlights, then downloads the updated Excel file."
            )
        return (
            "**Automated Rate Update Engine Overview:**\n"
            "• **Purpose:** Synchronizes Profile, Reinforcement, and Hardware rates from PDF/Excel price lists into target templates.\n"
            "• **Features:** Optional multiplier, change highlights, unmatched code check, and sheet preservation."
        )

    # General / Fallback
    if asks_how_it_works:
        return (
            "Which module workflow would you like me to walk through?\n"
            "• **OC Preparation** (quotations, splitting, drawings)\n"
            "• **Requirement Sheet Engine** (BOQ merge, frosted filter, SQFT)\n"
            "• **Window Details** (window specs & special glass)\n"
            "• **Glass & PI Verification** (invoice cross-check)\n"
            "• **Automated Rate Update Engine** (master rate sync)"
        )

    return (
        "Please specify the module or topic you mean—for example: **OC preparation**, "
        "**OC splitting**, **Requirement sheet**, **Window details**, **PI verification**, "
        "or **Rate update**."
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
# BOTTOM-RIGHT AI HELP BOT (PREDICTABLE ENGLISH ANSWERS)
# ============================================================
with st.popover("🤖 AI Help"):
    st.markdown("### Winsquare AI Assistant")
    st.caption("Predictable module guidance & workflow help")

    for msg in st.session_state.mis_chat_history_predictable_v2:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    q_col1, q_col2 = st.columns(2)
    with q_col1:
        if st.button("OC Split Help", use_container_width=True):
            prompt_txt = "How does OC quantity splitting work?"
            st.session_state.mis_chat_history_predictable_v2.append(
                {"role": "user", "content": prompt_txt}
            )
            st.session_state.mis_chat_history_predictable_v2.append(
                {"role": "assistant", "content": generate_bot_reply(prompt_txt)}
            )
            st.rerun()
    with q_col2:
        if st.button("Rate Update Help", use_container_width=True):
            prompt_txt = "How does Automated Rate Update Engine work?"
            st.session_state.mis_chat_history_predictable_v2.append(
                {"role": "user", "content": prompt_txt}
            )
            st.session_state.mis_chat_history_predictable_v2.append(
                {"role": "assistant", "content": generate_bot_reply(prompt_txt)}
            )
            st.rerun()

    user_prompt = st.chat_input("Ask help about any module...")
    if user_prompt:
        st.session_state.mis_chat_history_predictable_v2.append(
            {"role": "user", "content": user_prompt}
        )
        st.session_state.mis_chat_history_predictable_v2.append(
            {"role": "assistant", "content": generate_bot_reply(user_prompt)}
        )
        st.rerun()
