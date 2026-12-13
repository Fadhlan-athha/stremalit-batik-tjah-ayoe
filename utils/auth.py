"""
Modul autentikasi sederhana untuk Dashboard Admin Batik Tjah Ayoe.
Credential hardcoded untuk MVP capstone.
"""
import streamlit as st

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "asah2026"


def check_authentication():
    """Cek apakah user sudah login."""
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    return st.session_state.authenticated


def _login_scoped_css():
    """CSS khusus halaman login - form terpusat, autofill tidak biru, responsive di mobile.
    Juga hide sidebar container & tombol toggle supaya tidak muncul garis dark navy di kiri."""
    css = """
<style>
[data-testid="stSidebar"], section[data-testid="stSidebar"], [data-testid="collapsedControl"], [data-testid="stSidebarCollapsedControl"], [data-testid="stSidebarHeader"], [data-testid="stSidebarCollapseButton"] { display: none !important; visibility: hidden !important; width: 0 !important; min-width: 0 !important; }
.main .block-container { padding-left: 1rem !important; padding-right: 1rem !important; max-width: 100% !important; }
.bta-login-wrap { max-width: 440px; margin: 0 auto; padding: 0 16px; }
.bta-login-brand { text-align: center; padding: 32px 0 20px 0; }
.bta-login-brand-title { font-family: 'Instrument Serif', serif; font-size: 44px; color: #1A2238; line-height: 1; letter-spacing: -0.02em; }
.bta-login-brand-sub { font-family: 'DM Sans', sans-serif; font-size: 11px; color: #B86A4E; letter-spacing: 0.3em; text-transform: uppercase; margin-top: 8px; }
.bta-login-heading { text-align: center; padding: 0 0 24px 0; }
.bta-login-heading-main { font-family: 'Instrument Serif', serif; font-size: 28px; color: #1A2238; line-height: 1.25; font-style: italic; }
.bta-login-heading-sub { font-family: 'DM Sans', sans-serif; font-size: 13px; color: #6B6B6B; margin-top: 10px; line-height: 1.5; }
form input, form input:-webkit-autofill, form input:-webkit-autofill:hover, form input:-webkit-autofill:focus, form input:-webkit-autofill:active { -webkit-box-shadow: 0 0 0 1000px #FFFFFF inset !important; -webkit-text-fill-color: #1A2238 !important; caret-color: #1A2238 !important; background-color: #FFFFFF !important; color: #1A2238 !important; transition: background-color 9999s ease-in-out 0s !important; }
@media (max-width: 768px) {
.bta-login-wrap { padding: 0 12px; }
.bta-login-brand { padding: 18px 0 14px 0; }
.bta-login-brand-title { font-size: 32px; }
.bta-login-brand-sub { font-size: 10px; letter-spacing: 0.25em; }
.bta-login-heading { padding: 0 0 16px 0; }
.bta-login-heading-main { font-size: 22px; }
.bta-login-heading-sub { font-size: 13px; }
}
@media (max-width: 480px) {
.bta-login-brand-title { font-size: 28px; }
.bta-login-heading-main { font-size: 20px; }
}
</style>
"""
    st.markdown(css, unsafe_allow_html=True)


def login_form():
    """Render form login editorial dengan branding BTA, responsive di mobile."""
    _login_scoped_css()

    brand_html = (
        '<div class="bta-login-wrap">'
        '<div class="bta-login-brand">'
        '<div class="bta-login-brand-title">Tjah Ayoe</div>'
        '<div class="bta-login-brand-sub">ANALYTICS STUDIO</div>'
        '</div>'
        '<div class="bta-login-heading">'
        '<div class="bta-login-heading-main">Masuk ke dashboard</div>'
        '<div class="bta-login-heading-sub">Khusus admin Batik Tjah Ayoe untuk memantau katalog, performa, dan prediksi harga.</div>'
        '</div>'
        '</div>'
    )
    st.markdown(brand_html, unsafe_allow_html=True)

    col_left, col_center, col_right = st.columns([1, 2, 1])

    with col_center:
        with st.form("login_form", clear_on_submit=False):
            username = st.text_input(
                "Username",
                placeholder="Masukkan username admin",
                label_visibility="visible"
            )
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Masukkan password",
                label_visibility="visible"
            )

            submitted = st.form_submit_button(
                "Masuk ke Dashboard",
                use_container_width=True,
                type="primary"
            )

            if submitted:
                if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
                    st.session_state.authenticated = True
                    st.session_state.admin_username = username
                    st.rerun()
                else:
                    st.error("Username atau password salah. Silakan coba lagi.")


def logout():
    """Logout user dan clear session state."""
    st.session_state.authenticated = False
    if "admin_username" in st.session_state:
        del st.session_state.admin_username
    st.rerun()
