import hashlib
import hmac
import os
from pathlib import Path
import time
import streamlit as st

DASHBOARD_DIR = Path(__file__).resolve().parent.parent
DEFAULT_ADMIN_USER = "admin"
DEFAULT_ADMIN_PASS = "asah2026"
SESSION_TTL_SECONDS = 60 * 60 * 12  # Berlaku 12 jam


def _ensure_secrets_file():
    """Buat .streamlit/secrets.toml kosong jika belum ada agar st.secrets tidak memunculkan error UI."""
    candidates = [
        DASHBOARD_DIR / ".streamlit" / "secrets.toml",
        Path.home() / ".streamlit" / "secrets.toml",
    ]
    if any(path.is_file() for path in candidates):
        return
    try:
        target = DASHBOARD_DIR / ".streamlit" / "secrets.toml"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("# Streamlit secrets configuration\n", encoding="utf-8")
    except Exception:
        pass


_ensure_secrets_file()


def _load_local_env():
    """Muat variabel dari file .env di folder project jika tersedia."""
    env_path = DASHBOARD_DIR / ".env"
    if not env_path.is_file():
        return
    try:
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val
    except Exception:
        pass


def _get_credentials() -> tuple[str, str]:
    """Ambil kredensial admin dari .env / env var, secrets.toml, atau default."""
    _load_local_env()
    _ensure_secrets_file()

    username = (
        os.getenv("BTA_ADMIN_USER")
        or os.getenv("BTA_ADMIN_USERNAME")
        or os.getenv("ADMIN_USERNAME")
    )
    password = (
        os.getenv("BTA_ADMIN_PASS")
        or os.getenv("BTA_ADMIN_PASSWORD")
        or os.getenv("ADMIN_PASSWORD")
    )

    try:
        if not username:
            for key in ("BTA_ADMIN_USER", "BTA_ADMIN_USERNAME", "ADMIN_USERNAME"):
                if key in st.secrets:
                    username = str(st.secrets[key])
                    break
        if not password:
            for key in ("BTA_ADMIN_PASS", "BTA_ADMIN_PASSWORD", "ADMIN_PASSWORD"):
                if key in st.secrets:
                    password = str(st.secrets[key])
                    break
    except Exception:
        pass

    return (username or DEFAULT_ADMIN_USER, password or DEFAULT_ADMIN_PASS)


def _get_signing_secret() -> bytes:
    """Kunci internal untuk menandatangani token sesi."""
    user, pwd = _get_credentials()
    seed = f"bta-studio-auth::{user}::{pwd}"
    return hashlib.sha256(seed.encode("utf-8")).digest()


def _create_session_token(username: str) -> str:
    """Buat token sesi bertanda tangan HMAC dengan masa berlaku."""
    expiry = int(time.time()) + SESSION_TTL_SECONDS
    payload = f"{username}.{expiry}"
    sig = hmac.new(_get_signing_secret(), payload.encode("utf-8"), hashlib.sha256).hexdigest()[:24]
    return f"{payload}.{sig}"


def _verify_session_token(token: str) -> str | None:
    """Validasi token sesi; kembalikan username jika sah, atau None jika tidak valid."""
    if not token or token.count(".") != 2:
        return None
    username, expiry_str, sig = token.split(".")
    if not expiry_str.isdigit() or int(expiry_str) < int(time.time()):
        return None
    payload = f"{username}.{expiry_str}"
    expected_sig = hmac.new(_get_signing_secret(), payload.encode("utf-8"), hashlib.sha256).hexdigest()[:24]
    if hmac.compare_digest(sig, expected_sig):
        return username
    return None


def _sync_token_to_url(token: str | None):
    """Simpan atau hapus token sesi di query_params agar bertahan saat F5."""
    try:
        if token:
            if st.query_params.get("session") != token:
                st.query_params["session"] = token
        else:
            if "session" in st.query_params:
                del st.query_params["session"]
    except Exception:
        pass


def _read_token_from_url() -> str | None:
    """Baca token sesi dari query_params saat halaman baru dimuat / refresh."""
    try:
        val = st.query_params.get("session")
        if isinstance(val, list):
            return val[0] if val else None
        return val
    except Exception:
        return None


def _set_authenticated_state(username: str, token: str):
    """Set seluruh key session_state autentikasi secara konsisten."""
    st.session_state["authenticated"] = True
    st.session_state["is_authenticated"] = True
    st.session_state["admin_username"] = username
    st.session_state["username"] = username
    st.session_state["session_token"] = token
    _sync_token_to_url(token)


def check_authentication() -> bool:
    """Cek apakah admin sudah login (dari session_state atau token URL saat F5)."""
    if st.session_state.get("authenticated") or st.session_state.get("is_authenticated"):
        username = st.session_state.get("admin_username") or st.session_state.get("username") or DEFAULT_ADMIN_USER
        token = st.session_state.get("session_token") or _create_session_token(username)
        _set_authenticated_state(username, token)
        return True

    url_token = _read_token_from_url()
    verified_user = _verify_session_token(url_token) if url_token else None
    if verified_user:
        _set_authenticated_state(verified_user, url_token)
        return True

    return False


def login_form():
    """Render form login admin bersih tanpa tombol sidebar dan pas satu layar."""
    login_css = """<style>
section[data-testid="stSidebar"],
[data-testid="stSidebar"],
[data-testid="stHeader"],
[data-testid="stExpandSidebarButton"],
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"],
button[kind="headerNoPadding"] {
    display: none !important;
    visibility: hidden !important;
}
[data-testid="stMainBlockContainer"],
.main .block-container {
    padding-top: 12px !important;
    padding-bottom: 16px !important;
    max-width: 960px !important;
}
</style>"""
    st.markdown(login_css, unsafe_allow_html=True)

    header_html = (
        '<div style="text-align:center;margin-top:-12px;margin-bottom:12px;">'
        '<div style="font-family:\'Instrument Serif\',Georgia,serif;font-size:38px;color:#1A2238;line-height:1.05;">Batik Tjah Ayoe</div>'
        '<div style="font-family:\'DM Sans\',sans-serif;font-size:11px;font-weight:600;color:#B86A4E;letter-spacing:0.32em;text-transform:uppercase;margin-top:5px;">ADMIN</div>'
        '<div style="font-family:\'Instrument Serif\',Georgia,serif;font-style:italic;font-size:26px;color:#1A2238;margin-top:12px;line-height:1.15;">Masuk ke dashboard</div>'
        '<p style="font-family:\'DM Sans\',sans-serif;font-size:13px;color:#6B6B6B;max-width:440px;margin:6px auto 0 auto;line-height:1.45;">'
        'Khusus admin Batik Tjah Ayoe untuk memantau katalog, performa, dan prediksi harga.'
        '</p>'
        '</div>'
    )
    st.markdown(header_html, unsafe_allow_html=True)

    _, col_center, _ = st.columns([1, 1.5, 1])
    with col_center:
        with st.form("bta_admin_login_form", clear_on_submit=False):
            username_input = st.text_input("Username", placeholder="Masukkan username admin")
            password_input = st.text_input("Password", type="password", placeholder="Masukkan password")
            submitted = st.form_submit_button("Masuk ke Dashboard", use_container_width=True)

            if submitted:
                valid_user, valid_pass = _get_credentials()
                if username_input.strip() == valid_user and password_input == valid_pass:
                    token = _create_session_token(valid_user)
                    _set_authenticated_state(valid_user, token)
                    st.rerun()
                else:
                    st.error("Username atau password tidak sesuai.")

    st.stop()


def logout():
    """Hapus sesi login dan arahkan kembali ke halaman login."""
    for key in ("authenticated", "is_authenticated", "admin_username", "username", "session_token"):
        st.session_state.pop(key, None)
    _sync_token_to_url(None)
    st.rerun()


def require_auth() -> bool:
    if not check_authentication():
        login_form()
    return True