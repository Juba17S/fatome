import html
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import streamlit as st

# ========= عدّل هنا فقط =========
NAME = "فاطمة"
SENDER = "SF17©"
MESSAGE = """كل عام وانتِ بخير فطومة.
اول يوم بالسنة صار احلى لان هو يومج.
اتمنى هاي السنة تجيب لج راحة وفرح وكل شي تتمنينه
يا بسكوتايه يا ام طول النستله."""
REASONS = [
    ("😄", "ضحكتج تخلي القمر ينور"),
    ("🤍", "قلبج طيب"),
    ("🌟", "وجودج يفرق"),
    ("🤝", "البست فرند"),
]
# ================================

HERE = Path(__file__).parent

st.set_page_config(page_title=f"عيد ميلاد سعيد {NAME}", page_icon="🎂")

st.markdown("""
<style>
.stApp {background: linear-gradient(160deg, #2b1055, #7b2f6f 60%, #d65a7a);}
.stApp, .stApp h1, .stApp h2, .stApp h3, .stApp p {
    color: #fff; direction: rtl; text-align: center;
}
.stButton {display: flex; justify-content: center;}
.stButton button {background: #ff6fa5 !important; border-color: #fff !important;}
.card {background: rgba(255,255,255,.14); border-radius: 18px;
       padding: 18px; margin: 10px 0; font-size: 1.2rem; line-height: 2;}
.big {font-size: 6rem; line-height: 1.3;}
</style>
""", unsafe_allow_html=True)


def card(text, cls="card"):
    st.markdown(f'<div class="{cls}" dir="rtl" style="text-align:center">{text}</div>',
                unsafe_allow_html=True)


def scene(mode):
    page = (HERE / "scene.html").read_text(encoding="utf-8")
    # المشهد خلفية على كل الشاشة، والنصوص والأزرار فوكه
    touch = "none" if mode == "party" else "auto"  # حتى الصفحة تنسحب بالموبايل
    st.markdown(f"""<style>
    iframe[data-testid="stIFrame"] {{position: fixed; top: 0; left: 0;
        width: 100vw !important; height: 100vh !important; height: 100dvh !important;
        max-width: none; border: 0; z-index: 0; pointer-events: {touch};}}
    [data-testid="stElementContainer"]:not(:has(iframe)) {{position: relative; z-index: 1;}}
    [data-testid="stMarkdownContainer"] {{pointer-events: none; text-shadow: 0 2px 8px #000;}}
    [data-testid="stElementContainer"]:has(iframe) {{height: 0 !important; min-height: 0; flex: 0 0 0px !important;}}
    [data-testid="stElementContainer"]:has(button) {{width: 100% !important;}}
    [data-testid="stButton"] {{display: flex; justify-content: center;}}
    [data-testid="stHeader"] {{background: transparent;}}
    </style>""", unsafe_allow_html=True)
    st.iframe(page.replace("__MODE__", mode), height=460)


def space(vh):
    st.markdown(f'<div style="height:{vh}vh"></div>', unsafe_allow_html=True)


now = datetime.now(ZoneInfo("Asia/Baghdad"))
preview = st.query_params.get("preview") == "1"

# قبل نص الليل يوم 31/12 تظهر شاشة العدّاد
if now.month == 12 and now.day == 31 and not preview:
    st.title(f"🎁 {NAME}، اكو هدية تنتظرج")

    @st.fragment(run_every=1)
    def countdown():
        t = datetime.now(ZoneInfo("Asia/Baghdad"))
        if not (t.month == 12 and t.day == 31):
            st.rerun()
        midnight = t.replace(year=t.year + 1, month=1, day=1,
                             hour=0, minute=0, second=0, microsecond=0)
        left = int((midnight - t).total_seconds())
        h, rest = divmod(left, 3600)
        m, s = divmod(rest, 60)
        card(f"تنفتح بعد<br><b dir='ltr'>{h:02}:{m:02}:{s:02}</b>")

    countdown()
    scene("gift")
    st.stop()

if "opened" not in st.session_state:
    st.session_state.opened = False
    st.session_state.blown = False

if not st.session_state.opened:
    scene("gift")
    st.title(f"{NAME}، هاي الج")
    space(52)
    if st.button("افتحي الهدية ✨", type="primary"):
        st.session_state.opened = True
        st.rerun()
    st.stop()

st.title(f"🎉 عيد ميلاد سعيد {NAME} 🎉")

if not st.session_state.blown:
    scene("lit")
    space(40)
    st.subheader("غمضي عيونج، تمني امنية، وبعدين طفي الشمعة")
    if st.button("طفي الشمعة 🌬️", type="primary"):
        st.session_state.blown = True
        st.rerun()
    st.stop()

scene("party")
space(58)
st.subheader("ان شاء الله تتحقق امنيتج 🤍")

photo = HERE / "photo.jpg"
if photo.exists():
    st.image(str(photo))

card(html.escape(MESSAGE).replace("\n", "<br>"))

st.subheader("ليش انتِ مميزة؟")
for icon, reason in REASONS:
    card(f"{icon} {html.escape(reason)}")

song = HERE / "song.mp3"
if song.exists():
    st.audio(str(song))

card(f"من: {html.escape(SENDER)} 💌")
