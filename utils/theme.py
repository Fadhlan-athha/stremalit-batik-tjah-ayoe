"""
Modul tema custom untuk Dashboard Admin Batik Tjah Ayoe.
- Desktop (>= 992px): Sidebar terkunci di sisi kiri (256px, anti-resize) dan selalu tampil.
- Tablet & Mobile (<= 991px): Slide drawer dengan animasi halus, efek redup CSS murni,
  tombol buka/tutup panah yang presisi, serta otomatis menutup setelah pindah halaman.
"""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

DASHBOARD_DIR = Path(__file__).parent.parent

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

BTA_CHART_PALETTE = [
    '#1A2238', '#B86A4E', '#2C4870',
    '#5E7A3F', '#A74E5F', '#C9A96B',
]


def apply_bta_theme():
    """Inject CSS kustom BTA, sepenuhnya responsif untuk Desktop, Tablet, dan Mobile."""
    fonts_html = (
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=DM+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">'
    )
    st.markdown(fonts_html, unsafe_allow_html=True)

    style_html = """<style>
*, *::before, *::after {
    box-sizing: border-box !important;
}
html, body, [class*="css"], .stApp {
    font-family: 'DM Sans', -apple-system, sans-serif !important;
    background: #FAF8F3 !important;
    color: #1A2238 !important;
    max-width: 100vw !important;
    overflow-x: hidden !important;
}
[data-testid="stAppViewContainer"],
section[data-testid="stMain"],
.main {
    width: 100% !important;
    max-width: 100% !important;
    overflow-x: hidden !important;
}
h1, h2, h3 {
    font-family: 'Instrument Serif', Georgia, serif !important;
    color: #1A2238 !important;
    font-weight: 400 !important;
    letter-spacing: -0.01em !important;
    line-height: 1.15 !important;
}
.stApp h1 { font-size: 44px !important; margin-top: 0 !important; margin-bottom: 8px !important; }
.stApp h2 { font-size: 28px !important; margin-top: 24px !important; margin-bottom: 12px !important; }
.stApp h3 { font-size: 20px !important; margin-top: 16px !important; margin-bottom: 8px !important; }

/* =========================================================
   HEADER STREAMLIT: PASTIKAN TOMBOL SIDEBAR SELALU BISA DIKLIK
   ========================================================= */
header,
header[data-testid="stHeader"],
[data-testid="stHeader"] {
    background: transparent !important;
    z-index: 999990 !important;
    pointer-events: none !important;
}
header[data-testid="stHeader"] button,
header[data-testid="stHeader"] a,
header[data-testid="stHeader"] [role="button"],
[data-testid="stToolbar"],
[data-testid="stExpandSidebarButton"],
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"] {
    pointer-events: auto !important;
}

/* =========================================================
   SIDEBAR: SLIDE DRAWER, ANIMASI HOVER & JARAK RAPI
   ========================================================= */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1A2238 0%, #141B2E 100%) !important;
    padding: 0 !important;
    border-right: 1px solid rgba(255, 255, 255, 0.07) !important;
    height: 100vh !important;
    height: 100dvh !important;
    min-height: 100vh !important;
    min-height: 100dvh !important;
    resize: none !important;
}
section[data-testid="stSidebar"] * {
    color: #FAF8F3 !important;
}
[data-testid="stSidebarNav"] {
    display: none !important;
}

/* Matikan handle resize sidebar agar lebar terkunci */
[data-testid="stSidebarResizeHandle"],
section[data-testid="stSidebar"] > div:not([data-testid="stSidebarContent"]),
section[data-testid="stSidebar"] [role="separator"],
section[data-testid="stSidebar"] div[style*="col-resize"],
section[data-testid="stSidebar"] div[style*="ew-resize"] {
    display: none !important;
    pointer-events: none !important;
    width: 0 !important;
    opacity: 0 !important;
}

/* Susun isi sidebar penuh tinggi layar agar footer & Logout rapi di bawah */
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    display: flex !important;
    flex-direction: column !important;
    height: 100% !important;
    min-height: 100vh !important;
    min-height: 100dvh !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
}
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
    flex: 1 1 auto !important;
    display: flex !important;
    flex-direction: column !important;
    padding: 0 !important;
}
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] > div,
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] [data-testid="stVerticalBlockBorderWrapper"],
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] [data-testid="stVerticalBlockBorderWrapper"] > div {
    flex: 1 1 auto !important;
    display: flex !important;
    flex-direction: column !important;
}
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] [data-testid="stVerticalBlock"] {
    flex: 1 1 auto !important;
    display: flex !important;
    flex-direction: column !important;
    gap: 6px !important;
    padding-bottom: 16px !important;
}
section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] > div:has(.bta-sidebar-spacer) {
    flex: 1 1 auto !important;
    min-height: 12px !important;
}

/* Sembunyikan elemen helper iframe script dari flow layout */
section[data-testid="stSidebar"] [data-testid="stElementContainer"]:has(iframe),
section[data-testid="stSidebar"] [data-testid="element-container"]:has(iframe) {
    position: absolute !important;
    width: 0 !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    overflow: hidden !important;
    pointer-events: none !important;
}

/* Reset wrapper internal Streamlit di dalam sidebar */
section[data-testid="stSidebar"] [data-testid="stElementContainer"],
section[data-testid="stSidebar"] [data-testid="element-container"],
section[data-testid="stSidebar"] [data-testid="stMarkdown"],
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    margin: 0 !important;
    padding: 0 !important;
    min-height: 0 !important;
    width: 100% !important;
}

/* Header Brand di Sidebar */
.bta-sidebar-header {
    padding: 20px 16px 14px 16px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    margin-bottom: 4px;
}

/* Badge Admin di bagian atas sidebar */
.bta-sidebar-top-user {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-family: 'DM Sans', sans-serif;
    font-size: 12.5px;
    color: #FAF8F3 !important;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.09);
    padding: 8px 12px;
    border-radius: 8px;
    margin: 2px 12px 8px 12px;
    width: calc(100% - 24px);
    transition: border-color 0.25s ease, background-color 0.25s ease;
}
.bta-sidebar-top-user:hover {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(184, 106, 78, 0.45);
}
.bta-sidebar-user-dot {
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #6E9E56;
    box-shadow: 0 0 8px rgba(110, 158, 86, 0.7);
    margin-right: 8px;
}

/* Item navigasi tidak aktif (st.page_link) - animasi hover halus & area klik 100% */
section[data-testid="stSidebar"] [data-testid="stPageLink"] {
    padding: 0 !important;
    margin: 0 12px !important;
    width: calc(100% - 24px) !important;
    min-height: 41px !important;
    height: 41px !important;
    display: flex !important;
    align-items: center !important;
}
section[data-testid="stSidebar"] [data-testid="stPageLink"] > div,
section[data-testid="stSidebar"] [data-testid="stPageLink"] > div > div {
    width: 100% !important;
    max-width: 100% !important;
    height: 41px !important;
    padding: 0 !important;
    margin: 0 !important;
    display: flex !important;
    align-items: center !important;
}
section[data-testid="stSidebar"] a,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] {
    position: relative !important;
    color: #D5D6E0 !important;
    text-decoration: none !important;
    font-size: 14px !important;
    font-weight: 400 !important;
    line-height: 1.2 !important;
    height: 41px !important;
    min-height: 41px !important;
    max-height: 41px !important;
    padding: 0 32px 0 14px !important;
    margin: 0 !important;
    width: 100% !important;
    max-width: 100% !important;
    flex: 1 1 100% !important;
    display: flex !important;
    align-items: center !important;
    justify-content: flex-start !important;
    border-radius: 8px !important;
    border-left: 3px solid transparent !important;
    background: transparent !important;
    cursor: pointer !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    transition:
        padding-left 0.24s cubic-bezier(0.22, 1, 0.36, 1),
        color 0.2s ease,
        border-color 0.24s ease,
        background-color 0.24s ease,
        box-shadow 0.24s ease !important;
}

section[data-testid="stSidebar"] a::before,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]::before {
    content: "" !important;
    position: absolute !important;
    inset: 0 !important;
    background: linear-gradient(90deg, rgba(184, 106, 78, 0.24) 0%, rgba(201, 169, 107, 0.06) 100%) !important;
    transform: scaleX(0) !important;
    transform-origin: left center !important;
    transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1) !important;
    z-index: 0 !important;
    pointer-events: none !important;
}

section[data-testid="stSidebar"] a::after,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]::after {
    content: "›" !important;
    position: absolute !important;
    right: 13px !important;
    font-size: 17px !important;
    font-weight: 500 !important;
    color: #C9A96B !important;
    opacity: 0 !important;
    transform: translateX(-6px) !important;
    transition: opacity 0.22s ease, transform 0.24s cubic-bezier(0.22, 1, 0.36, 1) !important;
    z-index: 1 !important;
    pointer-events: none !important;
}

section[data-testid="stSidebar"] a:hover,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:hover {
    padding-left: 19px !important;
    border-left-color: #B86A4E !important;
    color: #FFFFFF !important;
    box-shadow: inset 0 0 0 1px rgba(184, 106, 78, 0.22) !important;
}
section[data-testid="stSidebar"] a:hover::before,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:hover::before {
    transform: scaleX(1) !important;
}
section[data-testid="stSidebar"] a:hover::after,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:hover::after {
    opacity: 1 !important;
    transform: translateX(0) !important;
}
section[data-testid="stSidebar"] a:active,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:active {
    background: rgba(184, 106, 78, 0.3) !important;
}

section[data-testid="stSidebar"] a > span,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] > span,
section[data-testid="stSidebar"] a [data-testid="stMarkdownContainer"],
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] [data-testid="stMarkdownContainer"] {
    position: relative !important;
    z-index: 1 !important;
    width: 100% !important;
    display: flex !important;
    align-items: center !important;
}
section[data-testid="stSidebar"] a p,
section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] p {
    font-size: 14px !important;
    line-height: 1.2 !important;
    margin: 0 !important;
    padding: 0 !important;
    white-space: nowrap !important;
}

/* Item navigasi aktif */
.bta-nav-active {
    position: relative;
    height: 41px;
    min-height: 41px;
    max-height: 41px;
    padding: 0 14px;
    margin: 0 12px;
    width: calc(100% - 24px);
    background: linear-gradient(90deg, rgba(184, 106, 78, 0.32) 0%, rgba(184, 106, 78, 0.08) 100%);
    color: #FFFFFF !important;
    border-left: 3px solid #B86A4E;
    box-shadow: inset 0 0 0 1px rgba(184, 106, 78, 0.28), 0 4px 12px rgba(0, 0, 0, 0.14);
    border-radius: 8px;
    font-size: 14px;
    font-weight: 600;
    line-height: 1.2;
    font-family: 'DM Sans', sans-serif;
    white-space: nowrap;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.bta-nav-active::after {
    content: "";
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #C9A96B;
    box-shadow: 0 0 8px rgba(201, 169, 107, 0.8);
}

/* Spacer fleksibel */
.bta-sidebar-spacer {
    flex: 1 1 auto;
    min-height: 12px;
}

/* Footer info di sidebar */
.bta-sidebar-footer {
    padding: 10px 16px 6px 16px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    margin-top: 4px;
}
.bta-sidebar-credit {
    font-family: 'DM Sans', sans-serif;
    font-size: 11px;
    color: #9A9BA8 !important;
    line-height: 1.45;
}

/* Tombol Logout di dalam sidebar */
section[data-testid="stSidebar"] .stButton {
    padding: 4px 16px 0 16px !important;
}
section[data-testid="stSidebar"] .stButton > button {
    width: 100% !important;
    background: rgba(184, 106, 78, 0.16) !important;
    color: #FAF8F3 !important;
    -webkit-text-fill-color: #FAF8F3 !important;
    border: 1px solid rgba(184, 106, 78, 0.45) !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    padding: 9px 14px !important;
    min-height: 40px !important;
    white-space: nowrap !important;
    box-shadow: none !important;
    transition: all 0.24s cubic-bezier(0.22, 1, 0.36, 1) !important;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background: #B86A4E !important;
    border-color: #C9A96B !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 16px rgba(184, 106, 78, 0.35) !important;
}
section[data-testid="stSidebar"] .stButton > button:active {
    transform: scale(0.98) !important;
}
section[data-testid="stSidebar"] .stButton > button * {
    color: #FAF8F3 !important;
    -webkit-text-fill-color: #FAF8F3 !important;
    white-space: nowrap !important;
}

/* =========================================================
   DESAIN TOMBOL BUKA & TUTUP SIDEBAR (BERSIH & INTERAKTIF)
   ========================================================= */
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"] {
    position: fixed !important;
    top: 12px !important;
    left: 14px !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    z-index: 999992 !important;
}
button[data-testid="stExpandSidebarButton"],
[data-testid="stExpandSidebarButton"] button,
[data-testid="collapsedControl"] button,
[data-testid="stSidebarCollapsedControl"] button {
    position: fixed !important;
    top: 12px !important;
    left: 14px !important;
    width: 40px !important;
    height: 40px !important;
    min-width: 40px !important;
    min-height: 40px !important;
    padding: 0 !important;
    border-radius: 11px !important;
    background: linear-gradient(135deg, #1A2238 0%, #273352 100%) !important;
    border: 1px solid rgba(201, 169, 107, 0.55) !important;
    box-shadow: 0 4px 14px rgba(26, 34, 56, 0.24) !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    cursor: pointer !important;
    z-index: 999992 !important;
    transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), background 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease !important;
}
button[data-testid="stExpandSidebarButton"]:hover,
[data-testid="stExpandSidebarButton"] button:hover,
[data-testid="collapsedControl"] button:hover,
[data-testid="stSidebarCollapsedControl"] button:hover {
    background: linear-gradient(135deg, #B86A4E 0%, #9E553B 100%) !important;
    border-color: #FAF8F3 !important;
    transform: translateX(2px) scale(1.05) !important;
    box-shadow: 0 6px 20px rgba(184, 106, 78, 0.42) !important;
}
button[data-testid="stExpandSidebarButton"]:active,
[data-testid="collapsedControl"] button:active,
[data-testid="stSidebarCollapsedControl"] button:active {
    transform: scale(0.95) !important;
}

/* Sembunyikan ikon bawaan & tampilkan ikon panah ganda (») presisi di tengah */
button[data-testid="stExpandSidebarButton"] > *,
[data-testid="stExpandSidebarButton"] button > *,
[data-testid="collapsedControl"] button > *,
[data-testid="stSidebarCollapsedControl"] button > * {
    display: none !important;
}
button[data-testid="stExpandSidebarButton"]::before,
[data-testid="stExpandSidebarButton"] button::before,
[data-testid="collapsedControl"] button::before,
[data-testid="stSidebarCollapsedControl"] button::before {
    content: "" !important;
    display: block !important;
    width: 8px !important;
    height: 8px !important;
    border-top: 2.2px solid #FAF8F3 !important;
    border-right: 2.2px solid #FAF8F3 !important;
    transform: rotate(45deg) !important;
    margin-left: -2px !important;
}
button[data-testid="stExpandSidebarButton"]::after,
[data-testid="stExpandSidebarButton"] button::after,
[data-testid="collapsedControl"] button::after,
[data-testid="stSidebarCollapsedControl"] button::after {
    content: "" !important;
    display: block !important;
    width: 8px !important;
    height: 8px !important;
    border-top: 2.2px solid #C9A96B !important;
    border-right: 2.2px solid #C9A96B !important;
    transform: rotate(45deg) !important;
    margin-left: -3px !important;
    transition: border-color 0.2s ease !important;
}
button[data-testid="stExpandSidebarButton"]:hover::after,
[data-testid="collapsedControl"] button:hover::after,
[data-testid="stSidebarCollapsedControl"] button:hover::after {
    border-color: #FAF8F3 !important;
}

/* Tombol tutup («) di dalam sidebar */
[data-testid="stSidebarHeader"] {
    padding: 10px 12px 2px 12px !important;
    min-height: 44px !important;
    display: flex !important;
    justify-content: flex-end !important;
}
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarHeader"] button {
    position: relative !important;
    width: 36px !important;
    height: 36px !important;
    min-width: 36px !important;
    min-height: 36px !important;
    padding: 0 !important;
    border-radius: 10px !important;
    background: rgba(184, 106, 78, 0.2) !important;
    border: 1px solid rgba(201, 169, 107, 0.45) !important;
    box-shadow: none !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    cursor: pointer !important;
    transition: background-color 0.22s ease, transform 0.22s ease, border-color 0.22s ease !important;
}
[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="stSidebarHeader"] button:hover {
    background: #B86A4E !important;
    border-color: #FAF8F3 !important;
    transform: translateX(-2px) !important;
}
[data-testid="stSidebarCollapseButton"] button > *,
[data-testid="stSidebarHeader"] button > * {
    display: none !important;
}
[data-testid="stSidebarCollapseButton"] button::before,
[data-testid="stSidebarHeader"] button::before {
    content: "" !important;
    display: block !important;
    width: 8px !important;
    height: 8px !important;
    border-bottom: 2.2px solid #FAF8F3 !important;
    border-left: 2.2px solid #FAF8F3 !important;
    transform: rotate(45deg) !important;
    margin-left: 3px !important;
}

/* =========================================================
   DESKTOP LEBAR (>= 992px): SIDEBAR DOCKED & TERKUNCI
   ========================================================= */
@media (min-width: 992px) {
    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"][aria-expanded="false"],
    section[data-testid="stSidebar"][aria-expanded="true"] {
        position: relative !important;
        width: 256px !important;
        min-width: 256px !important;
        max-width: 256px !important;
        transform: none !important;
        margin-left: 0 !important;
        opacity: 1 !important;
        visibility: visible !important;
        pointer-events: auto !important;
        box-shadow: none !important;
    }
    section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
    }
    [data-testid="stSidebarHeader"],
    [data-testid="stSidebarCollapseButton"],
    [data-testid="stExpandSidebarButton"],
    [data-testid="collapsedControl"],
    [data-testid="stSidebarCollapsedControl"] {
        display: none !important;
    }
}

/* =========================================================
   KOMPONEN UMUM & KONTEN UTAMA
   ========================================================= */
html { scroll-behavior: smooth !important; }
[data-testid="stMainBlockContainer"],
.main .block-container {
    width: 100% !important;
    max-width: 1400px !important;
    padding-top: 24px !important;
    padding-bottom: 48px !important;
    padding-left: 32px !important;
    padding-right: 32px !important;
    margin-left: auto !important;
    margin-right: auto !important;
}
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
    background: #1A2238 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 6px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    font-size: 14px !important;
    padding: 10px 18px !important;
    white-space: nowrap !important;
    min-width: fit-content !important;
    transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {
    background: #2A3450 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 16px rgba(26,34,56,0.18) !important;
}
.stButton > button *, .stFormSubmitButton > button *, .stDownloadButton > button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    white-space: nowrap !important;
}
.stTextInput input, .stTextArea textarea, .stNumberInput input, [data-baseweb="input"] input, [data-baseweb="textarea"] textarea {
    background: #FFFFFF !important;
    color: #1A2238 !important;
    -webkit-text-fill-color: #1A2238 !important;
    caret-color: #1A2238 !important;
    border: 1px solid #DDD6C7 !important;
    border-radius: 6px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
}
.stTextInput input:focus, .stTextArea textarea:focus, [data-baseweb="input"] input:focus {
    border-color: #B86A4E !important;
    box-shadow: 0 0 0 3px rgba(184, 106, 78, 0.12) !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder, [data-baseweb="input"] input::placeholder {
    color: #9B9B9B !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #9B9B9B !important;
}
input:-webkit-autofill, input:-webkit-autofill:hover, input:-webkit-autofill:focus, input:-webkit-autofill:active {
    -webkit-box-shadow: 0 0 0 1000px #FFFFFF inset !important;
    -webkit-text-fill-color: #1A2238 !important;
    caret-color: #1A2238 !important;
    background-color: #FFFFFF !important;
    transition: background-color 9999s ease-in-out 0s !important;
}
.stSelectbox, [data-testid="stSelectbox"] {
    width: 100% !important;
    max-width: 100% !important;
}
.stSelectbox [data-baseweb="select"] { background: #FFFFFF !important; border: 1px solid #DDD6C7 !important; border-radius: 6px !important; max-width: 100% !important; }
.stSelectbox [data-baseweb="select"] > div { background: #FFFFFF !important; }
.stSelectbox [data-baseweb="select"] div, .stSelectbox [data-baseweb="select"] span, .stSelectbox [data-baseweb="select"] input {
    color: #1A2238 !important;
    -webkit-text-fill-color: #1A2238 !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stSelectbox [data-baseweb="select"] svg { fill: #1A2238 !important; color: #1A2238 !important; }
[data-baseweb="popover"] { background: #FFFFFF !important; max-width: 94vw !important; }
[data-baseweb="popover"] [role="option"], [data-baseweb="popover"] li {
    color: #1A2238 !important;
    -webkit-text-fill-color: #1A2238 !important;
    background: #FFFFFF !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
}
[data-baseweb="popover"] [role="option"]:hover, [data-baseweb="popover"] li:hover { background: #F2EDE3 !important; }
.stRadio > div { gap: 6px !important; flex-wrap: wrap !important; }
.stRadio label, .stRadio label *, .stRadio label p, .stRadio label span {
    color: #1A2238 !important;
    -webkit-text-fill-color: #1A2238 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
}
.stCheckbox label, .stCheckbox label *, .stCheckbox label p {
    color: #1A2238 !important;
    -webkit-text-fill-color: #1A2238 !important;
    font-family: 'DM Sans', sans-serif !important;
}
label[data-testid="stWidgetLabel"], label[data-testid="stWidgetLabel"] *, label[data-testid="stWidgetLabel"] p {
    color: #1A2238 !important;
    -webkit-text-fill-color: #1A2238 !important;
    font-weight: 500 !important;
    font-size: 13px !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stSlider [data-baseweb="slider"] { padding-top: 10px !important; }
.stSlider label, .stSlider label *, .stSlider label p { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; }
[data-baseweb="slider"] [role="slider"] { transition: all 0.2s ease; }
[data-baseweb="slider"] [role="slider"]:hover { transform: scale(1.15); box-shadow: 0 0 0 6px rgba(184, 106, 78, 0.15); }
.stDataFrame { border: 1px solid #EDE8DD; border-radius: 8px; overflow: hidden; max-width: 100% !important; }
.streamlit-expanderHeader, [data-testid="stExpander"] summary {
    background: #FFFFFF !important;
    border: 1px solid #EDE8DD !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    padding: 14px 20px !important;
    color: #1A2238 !important;
    -webkit-text-fill-color: #1A2238 !important;
    transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
}
.streamlit-expanderHeader:hover, [data-testid="stExpander"] summary:hover { border-color: #B86A4E !important; background: #FDFBF6 !important; }
.streamlit-expanderHeader *, [data-testid="stExpander"] summary * { color: #1A2238 !important; -webkit-text-fill-color: #1A2238 !important; }
footer { visibility: hidden !important; }
#MainMenu { visibility: hidden !important; }
[data-testid="InputInstructions"], [data-testid="stFormSubmitInstructions"], .stTextInput small, .stPasswordInput small, .stTextArea small, .stNumberInput small, .stForm small, small[class*="Instructions"], div[data-testid="InputInstructions"] {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
    width: 0 !important;
    overflow: hidden !important;
}
[data-testid="stAlert"] p, [data-testid="stAlert"] span, [data-testid="stAlert"] div[data-testid="stMarkdownContainer"] *, [data-testid="stNotification"] p, [data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #1A2238 !important;
    -webkit-text-fill-color: #1A2238 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    font-size: 14px !important;
    opacity: 1 !important;
}
[data-testid="stAlert"] { border-radius: 8px !important; padding: 12px 16px !important; }
[data-testid="stAlertContentError"] *, div[data-testid="stAlert"][kind="error"] * { color: #A74E5F !important; -webkit-text-fill-color: #A74E5F !important; }

@keyframes fadeIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
@keyframes fadeInUp { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
@keyframes fadeInScale { from { opacity: 0; transform: scale(0.96); } to { opacity: 1; transform: scale(1); } }
[data-testid="stMainBlockContainer"],
.main .block-container { animation: fadeInUp 0.4s cubic-bezier(0.16, 1, 0.3, 1); }
[data-testid="stVerticalBlockBorderWrapper"] { transition: border-color 0.2s ease !important; margin: 10px 0 !important; max-width: 100% !important; }
[data-testid="stVerticalBlockBorderWrapper"]:hover { transform: none !important; box-shadow: none !important; border-color: #B86A4E !important; }
[data-testid="stHorizontalBlock"] { gap: 12px !important; max-width: 100% !important; }
[data-testid="stImage"] img { transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1); max-width: 100% !important; height: auto !important; }
[data-testid="stImage"] img:hover { transform: scale(1.02); }
.main img, section[data-testid="stMain"] img { max-width: 100% !important; height: auto !important; }
.js-plotly-plot, .plotly-graph-div { width: 100% !important; max-width: 100% !important; overflow: hidden !important; }
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: rgba(0, 0, 0, 0.05); }
::-webkit-scrollbar-thumb { background: rgba(184, 106, 78, 0.45); border-radius: 5px; }
::-webkit-scrollbar-thumb:hover { background: #B86A4E; }
::selection { background: rgba(184, 106, 78, 0.25); color: #1A2238; }
hr { animation: fadeIn 0.6s ease-out; }
[data-testid="stAlert"] { animation: fadeInScale 0.4s cubic-bezier(0.16, 1, 0.3, 1); }
button[kind="secondary"] { transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important; }
button[kind="secondary"]:hover { background: #B86A4E !important; color: #FFFFFF !important; border-color: #B86A4E !important; }
section[data-testid="stMain"] p,
section[data-testid="stMain"] div:not([style*="border-radius:999px"]),
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] div {
    overflow-wrap: break-word !important;
}
.bta-catalog-table span {
    white-space: nowrap !important;
    display: inline-block !important;
    overflow-wrap: normal !important;
}

/* =========================================================
   RESPONSIVE: LAYAR MENENGAH / SPLIT-SCREEN (<= 1200px)
   ========================================================= */
@media (max-width: 1200px) {
    [data-testid="stMainBlockContainer"],
    .main .block-container {
        padding-left: 22px !important;
        padding-right: 22px !important;
        max-width: 100% !important;
    }
    .stApp h1 { font-size: 36px !important; }
    .stApp h2 { font-size: 24px !important; }
    [data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
        gap: 10px !important;
    }
    [data-testid="stColumn"],
    [data-testid="column"] {
        flex: 1 1 200px !important;
        min-width: 180px !important;
    }
}

/* =========================================================
   RESPONSIVE: TABLET & SLIDE DRAWER OVERLAY (<= 991px)
   Efek redup memakai pure CSS box-shadow sehingga mustahil nyangkut
   ========================================================= */
@media (max-width: 991px) {
    section[data-testid="stSidebar"] {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        bottom: 0 !important;
        width: 268px !important;
        max-width: 82vw !important;
        min-width: 248px !important;
        margin-left: 0 !important;
        z-index: 999999 !important;
        will-change: transform !important;
        transition:
            transform 0.34s cubic-bezier(0.22, 1, 0.36, 1),
            box-shadow 0.34s ease,
            visibility 0.34s !important;
    }
    section[data-testid="stSidebar"][aria-expanded="false"] {
        transform: translateX(-105%) !important;
        visibility: hidden !important;
        pointer-events: none !important;
        box-shadow: none !important;
    }
    section[data-testid="stSidebar"][aria-expanded="true"] {
        transform: translateX(0) !important;
        visibility: visible !important;
        pointer-events: auto !important;
        box-shadow: 0 0 0 100vmax rgba(15, 20, 34, 0.45), 14px 0 36px rgba(10, 14, 26, 0.5) !important;
    }
    .bta-sidebar-header {
        padding: 8px 16px 12px 16px !important;
    }
    section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] [data-testid="stVerticalBlock"] {
        gap: 4px !important;
    }
    [data-testid="stHeader"] {
        height: 3.5rem !important;
    }
    [data-testid="stMainBlockContainer"],
    .main .block-container {
        padding-top: 3.8rem !important;
        padding-left: 20px !important;
        padding-right: 20px !important;
        max-width: 100% !important;
    }
}

/* =========================================================
   RESPONSIVE: MOBILE / HP (<= 768px)
   ========================================================= */
@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"],
    .main .block-container {
        padding-top: 3.7rem !important;
        padding-bottom: 32px !important;
        padding-left: 16px !important;
        padding-right: 16px !important;
        max-width: 100% !important;
    }
    .stApp h1 { font-size: 26px !important; line-height: 1.2 !important; margin-bottom: 6px !important; }
    .stApp h2 { font-size: 20px !important; line-height: 1.25 !important; margin-top: 16px !important; }
    .stApp h3 { font-size: 17px !important; margin-top: 12px !important; }
    section[data-testid="stMain"] p { font-size: 13.5px !important; line-height: 1.5 !important; }

    [data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
        gap: 8px !important;
        flex-wrap: wrap !important;
        width: 100% !important;
    }
    [data-testid="stColumn"],
    [data-testid="column"] {
        width: 100% !important;
        max-width: 100% !important;
        flex: 1 1 100% !important;
        min-width: 100% !important;
        margin-bottom: 6px !important;
    }

    span[style*="border-radius:999px"] {
        white-space: normal !important;
        max-width: 100% !important;
        font-size: 11.5px !important;
    }

    .main .stButton > button,
    section[data-testid="stMain"] .stButton > button,
    .stFormSubmitButton > button,
    .stDownloadButton > button {
        padding: 11px 16px !important;
        font-size: 14.5px !important;
        width: 100% !important;
        min-height: 44px !important;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover { transform: none !important; }
    .stTextInput input, .stTextArea textarea, [data-baseweb="input"] input, .stNumberInput input {
        font-size: 16px !important;
        padding: 11px 14px !important;
        min-height: 44px !important;
    }
    .stSelectbox [data-baseweb="select"] > div { min-height: 44px !important; font-size: 14.5px !important; }
    label[data-testid="stWidgetLabel"] { font-size: 13.5px !important; }
    [data-testid="stVerticalBlockBorderWrapper"]:hover { transform: none !important; }
    [data-testid="stImage"] img:hover { transform: none !important; }

    section[data-testid="stMain"] table {
        display: block !important;
        overflow-x: auto !important;
        white-space: nowrap !important;
        max-width: 100% !important;
        -webkit-overflow-scrolling: touch !important;
    }
    .bta-catalog-table { font-size: 11px !important; }
    .bta-catalog-table th, .bta-catalog-table td { padding: 8px 10px !important; font-size: 11px !important; }
    .bta-catalog-table img { width: 44px !important; height: 44px !important; }
    .bta-faq-scroll { max-height: 480px !important; }
    [data-testid="stMetricValue"] { font-size: 24px !important; }
    [data-testid="stMetricLabel"] { font-size: 12px !important; }
}

@media (max-width: 480px) {
    [data-testid="stMainBlockContainer"],
    .main .block-container {
        padding-left: 14px !important;
        padding-right: 14px !important;
        padding-top: 3.6rem !important;
    }
    .stApp h1 { font-size: 22px !important; }
    .stApp h2 { font-size: 18px !important; }
    .stApp h3 { font-size: 16px !important; }
    .bta-catalog-table th, .bta-catalog-table td { padding: 6px 8px !important; font-size: 10px !important; }
}

@media (hover: none) and (pointer: coarse) {
    .stButton > button:hover, .stFormSubmitButton > button:hover, [data-testid="stVerticalBlockBorderWrapper"]:hover,
    [data-testid="stImage"] img:hover, .streamlit-expanderHeader:hover {
        transform: none !important;
    }
}
</style>"""
    st.markdown(style_html, unsafe_allow_html=True)


def _inject_sidebar_drawer_behavior():
    """
    Tutup drawer sidebar pada layar kecil setelah berpindah halaman atau saat klik di luar sidebar,
    tanpa mengganggu klik navigasi st.page_link.
    """
    drawer_js = """
<script>
(function() {
    const parentWin = window.parent;
    const parentDoc = parentWin.document;
    const MOBILE_BP = 991;

    // Bersihkan elemen backdrop lama jika masih tertinggal di DOM
    const staleBackdrop = parentDoc.getElementById('bta-drawer-backdrop');
    if (staleBackdrop) staleBackdrop.remove();

    function closeSidebarIfMobile() {
        if (parentWin.innerWidth > MOBILE_BP) return;
        const sb = parentDoc.querySelector('section[data-testid="stSidebar"]');
        if (sb && sb.getAttribute('aria-expanded') === 'true') {
            const closeBtn = parentDoc.querySelector(
                '[data-testid="stSidebarCollapseButton"] button, [data-testid="stSidebarHeader"] button'
            );
            if (closeBtn) closeBtn.click();
        }
    }

    // Jika baru saja berpindah halaman lewat sidebar di layar kecil, tutup drawer otomatis
    if (parentWin.sessionStorage.getItem('bta_nav_clicked') === '1') {
        parentWin.sessionStorage.removeItem('bta_nav_clicked');
        setTimeout(closeSidebarIfMobile, 40);
    }

    if (!parentWin.__btaCleanDrawerAttached) {
        parentWin.__btaCleanDrawerAttached = true;

        parentDoc.addEventListener('click', function(e) {
            if (parentWin.innerWidth > MOBILE_BP) return;

            const sb = parentDoc.querySelector('section[data-testid="stSidebar"]');
            if (!sb || sb.getAttribute('aria-expanded') !== 'true') return;

            // Klik item aktif -> langsung tutup drawer
            if (e.target.closest('section[data-testid="stSidebar"] .bta-nav-active')) {
                closeSidebarIfMobile();
                return;
            }

            // Klik link halaman lain -> biarkan st.page_link berpindah halaman, lalu tutup di halaman baru
            if (e.target.closest('section[data-testid="stSidebar"] a, section[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]')) {
                parentWin.sessionStorage.setItem('bta_nav_clicked', '1');
                return;
            }

            // Klik di luar sidebar (area gelap) -> tutup drawer
            if (!sb.contains(e.target) && !e.target.closest('button[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"]')) {
                closeSidebarIfMobile();
            }
        });
    }
})();
</script>
"""
    components.html(drawer_js, height=0, width=0)


def render_sidebar(current_page: str = "home"):
    """
    Render custom sidebar navigation dengan animasi hover, slide drawer mobile, dan auto-close.
    """
    from utils.auth import logout

    nav_items = [
        ("home",        "Home / Overview",     str(DASHBOARD_DIR / "Home.py")),
        ("katalog",     "Katalog Produk",      str(DASHBOARD_DIR / "pages" / "1_Katalog_Produk.py")),
        ("analisis",    "Analisis Produk",     str(DASHBOARD_DIR / "pages" / "2_Analisis_Produk.py")),
        ("perputaran",  "Analitik Perputaran", str(DASHBOARD_DIR / "pages" / "3_Stok_dan_Penjualan.py")),
        ("prediksi",    "Prediksi Harga",      str(DASHBOARD_DIR / "pages" / "4_Prediksi_Harga.py")),
        ("rekomendasi", "Rekomendasi Mirip",   str(DASHBOARD_DIR / "pages" / "5_Rekomendasi_Mirip.py")),
        ("faq",         "FAQ Explorer",        str(DASHBOARD_DIR / "pages" / "6_FAQ_Explorer.py")),
    ]

    admin_user = st.session_state.get("admin_username", "admin")

    with st.sidebar:
        header_html = (
            '<div class="bta-sidebar-header">'
            '<div style="font-family:\'Instrument Serif\',serif;font-size:24px;color:#FAF8F3;line-height:1;">Tjah Ayoe</div>'
            '<div style="font-family:\'DM Sans\',sans-serif;font-size:10px;color:#B86A4E;letter-spacing:0.3em;text-transform:uppercase;margin-top:6px;">ANALYTICS STUDIO</div>'
            '</div>'
        )
        st.markdown(header_html, unsafe_allow_html=True)

        user_badge_html = (
            '<div class="bta-sidebar-top-user">'
            f'<span><span class="bta-sidebar-user-dot"></span>{admin_user}</span>'
            '<span style="color:#B86A4E;font-size:10px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;">Admin</span>'
            '</div>'
        )
        st.markdown(user_badge_html, unsafe_allow_html=True)

        for page_id, label, file_target in nav_items:
            if page_id == current_page:
                st.markdown(f'<div class="bta-nav-active">{label}</div>', unsafe_allow_html=True)
            else:
                st.page_link(file_target, label=label, use_container_width=True)

        st.markdown('<div class="bta-sidebar-spacer"></div>', unsafe_allow_html=True)

        footer_html = (
            '<div class="bta-sidebar-footer">'
            '<div class="bta-sidebar-credit">Data Science Specialist<br>Tim A26-CS280</div>'
            '</div>'
        )
        st.markdown(footer_html, unsafe_allow_html=True)

        if st.button("Logout", key=f"bta_sidebar_logout_{current_page}", use_container_width=True):
            logout()

        _inject_sidebar_drawer_behavior()


def render_breadcrumb(section: str, current: str):
    """Render breadcrumb di atas setiap halaman (flat HTML, aman di layar kecil)."""
    html = (
        '<div style="font-family:\'DM Sans\',sans-serif;font-size:11px;'
        'color:#B86A4E;letter-spacing:0.15em;text-transform:uppercase;'
        'margin-bottom:8px;display:flex;flex-wrap:wrap;align-items:center;gap:6px;">'
        f'<span>{section}</span>'
        '<span style="color:#CFCFD8;">/</span>'
        '<span style="color:#1A2238;text-transform:none;letter-spacing:0;'
        f'font-size:13px;">{current}</span>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)