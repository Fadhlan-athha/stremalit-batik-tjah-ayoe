"""
Modul tema custom untuk Dashboard Admin Batik Tjah Ayoe.
Inject CSS kustom untuk mencapai look editorial sesuai design reference.
Responsive mobile + desktop, fix Chrome autofill, fix text visibility di semua input.
"""
from pathlib import Path
import streamlit as st

# Base directory dashboard (parent dari utils/) untuk resolve absolute path ke pages
DASHBOARD_DIR = Path(__file__).parent.parent

# Palet warna brand BTA
BTA_COLORS = {
    'indigo_ink': '#1A2238',
    'sogan_clay': '#B86A4E',
    'biru_pesisir': '#2C4870',
    'nyonya_rose': '#A74E5F',
    'hijau_daun': '#5E7A3F',
    'emas': '#C9A96B',
    'paper_white': '#FAF8F3',
    'cream': '#F2EDE3',
    'ink_muted': '#6B6B6B',
}

# Palet khusus chart (brand-cohesive)
BTA_CHART_PALETTE = [
    '#1A2238', '#B86A4E', '#2C4870',
    '#5E7A3F', '#A74E5F', '#C9A96B',
]


def apply_bta_theme():
    """Inject CSS kustom BTA, responsive desktop + mobile + fix text visibility."""
    css = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=DM+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
html, body, [class*="css"], .stApp { font-family: 'DM Sans', -apple-system, sans-serif !important; background: #FAF8F3 !important; color: #1A2238 !important; }
h1, h2, h3 { font-family: 'Instrument Serif', Georgia, serif !important; color: #1A2238 !important; font-weight: 400 !important; letter-spacing: -0.01em !important; line-height: 1.15 !important; }
.stApp h1 { font-size: 44px !important; margin-top: 0 !important; margin-bottom: 8px !important; }
.stApp h2 { font-size: 28px !important; margin-top: 24px !important; margin-bottom: 12px !important; }
.stApp h3 { font-size: 20px !important; margin-top: 16px !important; margin-bottom: 8px !important; }
[data-testid="stSidebar"] { background: #1A2238 !important; padding: 0 !important; border-right: 1px solid rgba(255,255,255,0.05) !important; }
[data-testid="stSidebar"] * { color: #FAF8F3 !important; }
[data-testid="stSidebar"] a { color: #CFCFD8 !important; text-decoration: none !important; font-size: 14px !important; padding: 10px 16px !important; display: block !important; border-radius: 6px !important; transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important; }
[data-testid="stSidebar"] a:hover { background: rgba(184,106,78,0.18) !important; color: #FFFFFF !important; transform: translateX(4px) !important; }
[data-testid="stSidebarNav"] { display: none !important; }
html { scroll-behavior: smooth !important; }
.main .block-container { padding-top: 32px !important; padding-bottom: 60px !important; padding-left: 40px !important; padding-right: 40px !important; max-width: 1400px !important; }
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button { background: #1A2238 !important; color: #FFFFFF !important; border: none !important; border-radius: 6px !important; font-family: 'DM Sans', sans-serif !important; font-weight: 500 !important; font-size: 14px !important; padding: 10px 20px !important; transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important; }
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover { background: #2A3450 !important; transform: translateY(-2px) scale(1.01) !important; box-shadow: 0 8px 20px rgba(26,34,56,0.2) !important; }
.stButton > button *, .stFormSubmitButton > button *, .stDownloadButton > button * { color: #FFFFFF !important; -webkit-text-fill-color: #FFFFFF !important; }
.stTextInput input, .stTextArea textarea, .stNumberInput input, [data-baseweb="input"] input, [data-baseweb="textarea"] textarea { background: #FFFFFF !important; color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; caret-color: #1A2238 !important; border: 1px solid #DDD6C7 !important; border-radius: 6px !important; font-family: 'DM Sans', sans-serif !important; font-size: 15px !important; }
.stTextInput input:focus, .stTextArea textarea:focus, [data-baseweb="input"] input:focus { border-color: #B86A4E !important; box-shadow: 0 0 0 3px rgba(184, 106, 78, 0.12) !important; }
.stTextInput input::placeholder, .stTextArea textarea::placeholder, [data-baseweb="input"] input::placeholder { color: #9B9B9B !important; opacity: 1 !important; -webkit-text-fill-color: #9B9B9B !important; }
input:-webkit-autofill, input:-webkit-autofill:hover, input:-webkit-autofill:focus, input:-webkit-autofill:active { -webkit-box-shadow: 0 0 0 1000px #FFFFFF inset !important; -webkit-text-fill-color: #1A2238 !important; caret-color: #1A2238 !important; background-color: #FFFFFF !important; transition: background-color 9999s ease-in-out 0s !important; }
.stSelectbox [data-baseweb="select"] { background: #FFFFFF !important; border: 1px solid #DDD6C7 !important; border-radius: 6px !important; }
.stSelectbox [data-baseweb="select"] > div { background: #FFFFFF !important; }
.stSelectbox [data-baseweb="select"] div, .stSelectbox [data-baseweb="select"] span, .stSelectbox [data-baseweb="select"] input { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; font-family: 'DM Sans', sans-serif !important; }
.stSelectbox [data-baseweb="select"] svg { fill: #1A2238 !important; color: #1A2238 !important; }
[data-baseweb="popover"] { background: #FFFFFF !important; }
[data-baseweb="popover"] [role="option"], [data-baseweb="popover"] li { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; background: #FFFFFF !important; font-family: 'DM Sans', sans-serif !important; font-size: 14px !important; }
[data-baseweb="popover"] [role="option"]:hover, [data-baseweb="popover"] li:hover { background: #F2EDE3 !important; }
.stRadio > div { gap: 6px !important; flex-wrap: wrap !important; }
.stRadio label, .stRadio label *, .stRadio label p, .stRadio label span { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; font-family: 'DM Sans', sans-serif !important; font-size: 13px !important; }
.stCheckbox label, .stCheckbox label *, .stCheckbox label p { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; font-family: 'DM Sans', sans-serif !important; }
label[data-testid="stWidgetLabel"], label[data-testid="stWidgetLabel"] *, label[data-testid="stWidgetLabel"] p { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; font-weight: 500 !important; font-size: 13px !important; font-family: 'DM Sans', sans-serif !important; }
.stSlider [data-baseweb="slider"] { padding-top: 10px !important; }
.stSlider label, .stSlider label *, .stSlider label p { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; }
[data-baseweb="slider"] [role="slider"] { transition: all 0.2s ease; }
[data-baseweb="slider"] [role="slider"]:hover { transform: scale(1.15); box-shadow: 0 0 0 6px rgba(184, 106, 78, 0.15); }
.stDataFrame { border: 1px solid #EDE8DD; border-radius: 8px; overflow: hidden; }
.streamlit-expanderHeader, [data-testid="stExpander"] summary { background: #FFFFFF !important; border: 1px solid #EDE8DD !important; border-radius: 8px !important; font-family: 'DM Sans', sans-serif !important; padding: 14px 20px !important; color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important; }
.streamlit-expanderHeader:hover, [data-testid="stExpander"] summary:hover { border-color: #B86A4E !important; background: #FDFBF6 !important; }
.streamlit-expanderHeader *, [data-testid="stExpander"] summary * { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; }
footer { visibility: hidden !important; }
#MainMenu { visibility: hidden !important; }
header { background: transparent !important; }
[data-testid="InputInstructions"], [data-testid="stFormSubmitInstructions"], .stTextInput small, .stPasswordInput small, .stTextArea small, .stNumberInput small, .stForm small, small[class*="Instructions"], div[data-testid="InputInstructions"] { display: none !important; visibility: hidden !important; height: 0 !important; width: 0 !important; overflow: hidden !important; }
[data-testid="stAlert"] p, [data-testid="stAlert"] span, [data-testid="stAlert"] div[data-testid="stMarkdownContainer"] *, [data-testid="stNotification"] p, [data-testid="stAlert"] [data-testid="stMarkdownContainer"] { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; font-family: 'DM Sans', sans-serif !important; font-weight: 500 !important; font-size: 14px !important; opacity: 1 !important; }
[data-testid="stAlert"] { border-radius: 8px !important; padding: 12px 16px !important; }
[data-testid="stAlertContentError"] *, div[data-testid="stAlert"][kind="error"] * { color: #A74E5F !important; -webkit-text-fill-color: #A74E5F !important; }
[data-testid="collapsedControl"], [data-testid="stSidebarCollapsedControl"], button[kind="headerNoPadding"] { background: transparent !important; border: none !important; box-shadow: none !important; padding: 4px !important; opacity: 0.85 !important; transition: all 0.2s ease !important; border-radius: 6px !important; }
[data-testid="collapsedControl"]:hover, [data-testid="stSidebarCollapsedControl"]:hover, button[kind="headerNoPadding"]:hover { background: rgba(26,34,56,0.08) !important; opacity: 1 !important; }
[data-testid="collapsedControl"] svg, [data-testid="stSidebarCollapsedControl"] svg, button[kind="headerNoPadding"] svg { color: #1A2238 !important; fill: #1A2238 !important; stroke: #1A2238 !important; width: 20px !important; height: 20px !important; }
[data-testid="stSidebarCollapseButton"] button, [data-testid="stSidebar"] button[kind="header"], [data-testid="stSidebar"] [data-testid="baseButton-headerNoPadding"], [data-testid="stSidebarHeader"] button { background: rgba(184,106,78,0.25) !important; border: 1px solid rgba(184,106,78,0.5) !important; box-shadow: 0 1px 4px rgba(0,0,0,0.3) !important; opacity: 1 !important; transition: all 0.2s ease !important; border-radius: 6px !important; padding: 4px !important; }
[data-testid="stSidebarCollapseButton"] button:hover, [data-testid="stSidebar"] button[kind="header"]:hover, [data-testid="stSidebarHeader"] button:hover { background: rgba(184,106,78,0.55) !important; border-color: #B86A4E !important; }
[data-testid="stSidebarCollapseButton"] svg, [data-testid="stSidebar"] button[kind="header"] svg, [data-testid="stSidebar"] button svg, [data-testid="stSidebarHeader"] button svg { color: #FFFFFF !important; fill: #FFFFFF !important; stroke: #FFFFFF !important; stroke-width: 2px !important; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
@keyframes fadeInUp { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
@keyframes fadeInScale { from { opacity: 0; transform: scale(0.96); } to { opacity: 1; transform: scale(1); } }
@keyframes slideInLeft { from { opacity: 0; transform: translateX(-16px); } to { opacity: 1; transform: translateX(0); } }
.main .block-container { animation: fadeInUp 0.5s cubic-bezier(0.16, 1, 0.3, 1); }
[data-testid="stVerticalBlockBorderWrapper"] { transition: border-color 0.2s ease !important; margin: 10px 0 !important; }
[data-testid="stVerticalBlockBorderWrapper"]:hover { transform: none !important; box-shadow: none !important; border-color: #B86A4E !important; }
[data-testid="stHorizontalBlock"] { gap: 16px !important; }
[data-testid="stImage"] img { transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1); max-width: 100% !important; height: auto !important; }
[data-testid="stImage"] img:hover { transform: scale(1.02); }
.main img { max-width: 100% !important; height: auto !important; }
.js-plotly-plot, .plotly-graph-div { min-width: 100% !important; max-width: 100% !important; }
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: #F2EDE3; }
::-webkit-scrollbar-thumb { background: #CFCFD8; border-radius: 5px; }
::-webkit-scrollbar-thumb:hover { background: #B86A4E; }
::selection { background: rgba(184, 106, 78, 0.25); color: #1A2238; }
hr { animation: fadeIn 0.6s ease-out; }
[data-testid="stAlert"] { animation: fadeInScale 0.4s cubic-bezier(0.16, 1, 0.3, 1); }
button[kind="secondary"] { transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important; }
button[kind="secondary"]:hover { background: #B86A4E !important; color: #FFFFFF !important; border-color: #B86A4E !important; }
.main p, .main div:not([style*="border-radius:999px"]), [data-testid="stSidebar"] p, [data-testid="stSidebar"] div { word-wrap: break-word !important; overflow-wrap: break-word !important; }
span[style*="border-radius:999px"], .bta-catalog-table span { white-space: nowrap !important; display: inline-block !important; word-wrap: normal !important; overflow-wrap: normal !important; }
@media (max-width: 1024px) {
.main .block-container { padding-left: 24px !important; padding-right: 24px !important; max-width: 100% !important; }
.stApp h1 { font-size: 36px !important; }
.stApp h2 { font-size: 24px !important; }
}
@media (max-width: 768px) {
.main .block-container { padding-top: 4px !important; padding-bottom: 32px !important; padding-left: 14px !important; padding-right: 14px !important; max-width: 100% !important; }
[data-testid="stAppViewContainer"] > .main { padding-top: 0 !important; }
[data-testid="stHeader"] { height: 2.5rem !important; }
.stApp h1 { font-size: 26px !important; line-height: 1.2 !important; margin-bottom: 6px !important; }
.stApp h2 { font-size: 20px !important; line-height: 1.25 !important; margin-top: 16px !important; }
.stApp h3 { font-size: 17px !important; margin-top: 12px !important; }
.main p { font-size: 13px !important; line-height: 1.5 !important; }
[data-testid="column"] { width: 100% !important; flex: 1 1 100% !important; min-width: 100% !important; margin-bottom: 8px !important; }
[data-testid="stHorizontalBlock"] { flex-direction: column !important; gap: 8px !important; flex-wrap: wrap !important; }
[data-testid="stSidebar"] a { padding: 12px 16px !important; font-size: 15px !important; }
[data-testid="stSidebar"] a:hover { transform: none !important; }
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button { padding: 12px 18px !important; font-size: 15px !important; width: 100% !important; min-height: 44px !important; }
.stButton > button:hover, .stFormSubmitButton > button:hover { transform: none !important; }
.stTextInput input, .stTextArea textarea, [data-baseweb="input"] input, .stNumberInput input { font-size: 16px !important; padding: 12px 14px !important; min-height: 44px !important; }
.stSelectbox [data-baseweb="select"] > div { min-height: 44px !important; font-size: 15px !important; }
label[data-testid="stWidgetLabel"] { font-size: 14px !important; }
[data-testid="stVerticalBlockBorderWrapper"]:hover { transform: none !important; }
[data-testid="stImage"] img:hover { transform: none !important; }
.main table { display: block !important; overflow-x: auto !important; white-space: nowrap !important; max-width: 100% !important; -webkit-overflow-scrolling: touch !important; }
.bta-catalog-table { font-size: 11px !important; }
.bta-catalog-table th, .bta-catalog-table td { padding: 8px 10px !important; font-size: 11px !important; }
.bta-catalog-table img { width: 44px !important; height: 44px !important; }
.bta-faq-scroll { max-height: 480px !important; }
[data-testid="stMetricValue"] { font-size: 24px !important; }
[data-testid="stMetricLabel"] { font-size: 12px !important; }
}
@media (max-width: 480px) {
.main .block-container { padding-left: 10px !important; padding-right: 10px !important; padding-top: 12px !important; }
.stApp h1 { font-size: 22px !important; }
.stApp h2 { font-size: 18px !important; }
.stApp h3 { font-size: 16px !important; }
.bta-catalog-table th, .bta-catalog-table td { padding: 6px 8px !important; font-size: 10px !important; }
}
@media (hover: none) and (pointer: coarse) {
.stButton > button:hover, .stFormSubmitButton > button:hover, [data-testid="stVerticalBlockBorderWrapper"]:hover, [data-testid="stSidebar"] a:hover, [data-testid="stImage"] img:hover, .streamlit-expanderHeader:hover { transform: none !important; }
}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


def render_sidebar(current_page: str = "home"):
    """
    Render custom sidebar navigation dengan branding BTA.
    """
    nav_items = [
        ("home",        "Home / Overview",     str(DASHBOARD_DIR / "Home.py")),
        ("katalog",     "Katalog Produk",      str(DASHBOARD_DIR / "pages" / "1_Katalog_Produk.py")),
        ("analisis",    "Analisis Produk",     str(DASHBOARD_DIR / "pages" / "2_Analisis_Produk.py")),
        ("perputaran",  "Analitik Perputaran", str(DASHBOARD_DIR / "pages" / "3_Stok_dan_Penjualan.py")),
        ("prediksi",    "Prediksi Harga",      str(DASHBOARD_DIR / "pages" / "4_Prediksi_Harga.py")),
        ("rekomendasi", "Rekomendasi Mirip",   str(DASHBOARD_DIR / "pages" / "5_Rekomendasi_Mirip.py")),
        ("faq",         "FAQ Explorer",        str(DASHBOARD_DIR / "pages" / "6_FAQ_Explorer.py")),
    ]

    with st.sidebar:
        header_html = (
            '<div style="padding:24px 16px 20px 16px;border-bottom:1px solid rgba(255,255,255,0.08);">'
            '<div style="font-family:\'Instrument Serif\',serif;font-size:22px;color:#FAF8F3;line-height:1;">Tjah Ayoe</div>'
            '<div style="font-family:\'DM Sans\',sans-serif;font-size:10px;color:#B86A4E;letter-spacing:0.3em;text-transform:uppercase;margin-top:6px;">ANALYTICS STUDIO</div>'
            '</div>'
        )
        st.markdown(header_html, unsafe_allow_html=True)

        st.markdown('<div style="height:12px;"></div>', unsafe_allow_html=True)

        for page_id, label, file_target in nav_items:
            if page_id == current_page:
                active_html = (
                    '<div style="padding:10px 16px;margin:0 8px 4px 8px;'
                    'background:linear-gradient(90deg,rgba(184,106,78,0.25) 0%,transparent 100%);'
                    'color:#FFFFFF;border-left:3px solid #B86A4E;border-radius:4px;'
                    'font-size:14px;font-weight:500;font-family:\'DM Sans\',sans-serif;">'
                    f'{label}</div>'
                )
                st.markdown(active_html, unsafe_allow_html=True)
            else:
                st.page_link(file_target, label=label, use_container_width=True)

        st.markdown('<div style="height:40px;"></div>', unsafe_allow_html=True)

        footer_html = (
            '<div style="padding:16px;border-top:1px solid rgba(255,255,255,0.08);'
            'margin-top:20px;">'
            '<div style="font-family:\'DM Sans\',sans-serif;font-size:11px;'
            'color:#8B8B9A;line-height:1.5;">'
            'Data Science Specialist<br>Tim A26-CS280</div>'
            '</div>'
        )
        st.markdown(footer_html, unsafe_allow_html=True)


def render_breadcrumb(section: str, current: str):
    """Render breadcrumb di atas setiap halaman (flat HTML)."""
    html = (
        '<div style="font-family:\'DM Sans\',sans-serif;font-size:11px;'
        'color:#B86A4E;letter-spacing:0.15em;text-transform:uppercase;'
        'margin-bottom:8px;">'
        f'{section}'
        '<span style="color:#CFCFD8;margin:0 8px;">/</span>'
        '<span style="color:#1A2238;text-transform:none;letter-spacing:0;'
        f'font-size:13px;">{current}</span>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)
