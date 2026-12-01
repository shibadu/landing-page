"""
SOAR Study - Landing page
Run:  streamlit run soar_landing.py

Set the two dashboard URLs either in .streamlit/secrets.toml:

    DASH1_URL = "https://your-dashboard-1.streamlit.app"
    DASH2_URL = "https://your-dashboard-2.streamlit.app"

or edit the DASHBOARDS list below.
"""
import streamlit as st

st.set_page_config(page_title="SOAR Study Dashboards", page_icon="🧭", layout="centered")


def _url(key: str, default: str) -> str:
    try:
        return st.secrets.get(key, default)
    except Exception:  # no secrets file present
        return default


# ---- EDIT THESE ------------------------------------------------------------
DASHBOARDS = [
    {
        "icon": "📊",
        "title": "SOAR Study Dashboard",
        "desc": "Enrolment, retention, CONSORT flow, demographics and data quality checks.",
        "url": _url("DASH1_URL", "https://soar-study-dashboard.streamlit.app/"),
        "note": "",
    },
    {
        "icon": "📅",
        "title": "Appointments & Tracing Dashboard",
        "desc": "Appointment windows, missed visits, safety calls and tracing outcomes.",
        "url": _url("DASH2_URL", "https://soarappointment-dash.streamlit.app/"),
        "note": "🔒 Password required",
    },
]
# ----------------------------------------------------------------------------

st.markdown(
    """
    <style>
      /* hide Share / star / edit / GitHub / menu toolbar */
      [data-testid="stToolbar"], [data-testid="stAppToolbar"],
      [data-testid="stHeader"], [data-testid="stDecoration"],
      #MainMenu, header {display: none !important; visibility: hidden !important;}
      footer {visibility: hidden;}
      .block-container {max-width: 820px; padding-top: 3rem;}
      .soar-title {text-align:center; font-size:2.2rem; font-weight:700; margin-bottom:0;}
      .soar-sub   {text-align:center; color:#6b7280; margin-top:.25rem; margin-bottom:2rem;}
      .card {border:1px solid #e5e7eb; border-radius:14px; padding:1.2rem 1.3rem;
             height:100%; background:rgba(127,127,127,.05);}
      .card h3 {margin:.2rem 0 .4rem 0; font-size:1.15rem;}
      .card p  {color:#6b7280; font-size:.92rem; min-height:3.2rem;}
    </style>
    <div class="soar-title">SOAR Study</div>
    <div class="soar-sub">Smoking cessation and alcohol treatment among PLHIV in Nairobi<br>
    Select a dashboard to continue</div>
    """,
    unsafe_allow_html=True,
)

cols = st.columns(len(DASHBOARDS), gap="large")
for col, d in zip(cols, DASHBOARDS):
    with col:
        st.markdown(
            f"""<div class="card"><div style="font-size:2rem">{d['icon']}</div>
            <h3>{d['title']}</h3><p>{d['desc']}</p></div>""",
            unsafe_allow_html=True,
        )
        st.link_button("Open dashboard", d["url"], use_container_width=True)
        if d["note"]:
            st.caption(d["note"])

st.divider()
st.caption("Access is restricted to authorised SOAR study team members. "
           "Dashboards contain participant-level study data; do not share links outside the team.")
