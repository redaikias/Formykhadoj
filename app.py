import streamlit as st
import random

# 1. إعدادات الصفحة لتظهر كأنها تطبيق جوال وردي
st.set_page_config(page_title="لأجل خديجة", page_icon="❤️", layout="centered")

# 2. لمسات التصميم (CSS) - قلوب خلفية ونبض وألوان
st.markdown("""
    <style>
    @import url('https://googleapis.com');
    .stApp {
        background-color: #fff0f5;
        background-image: url("https://transparenttextures.com");
    }
    .main-title { color: #ad1457; text-align: center; font-family: 'Tajawal'; font-size: 30px; }
    .heart-pulse { text-align: center; font-size: 70px; animation: pulse 1.5s infinite; }
    @keyframes pulse { 0% {transform: scale(1);} 50% {transform: scale(1.1);} 100% {transform: scale(1);} }
    .message-box {
        background: white; padding: 20px; border-radius: 20px; border: 2px solid #f8bbd0;
        text-align: center; font-size: 20px; color: #880e4f; font-family: 'Tajawal';
        box-shadow: 0px 4px 10px rgba(0,0,0,0.05);
    }
    .stButton>button {
        width: 100%; border-radius: 25px; height: 3.5em; background-color: #f06292;
        color: white; border: none; font-weight: bold; font-family: 'Tajawal';
    }
    </style>
    """, unsafe_allow_html=True)

# 3. محتوى الرسائل والآيات (كامل)
ALL_LOVE = [
    "خديجة.. يا قطعة من قلبي، وجودك هو عافيتي ❤️",
    "سلامة قلبك يا حبيبتي، كل دقة فيه تعني لي حياة.",
    "أنتِ أقوى مما تظنين، وأنا معكِ في كل خطوة.",
    "الدنيا نورت بخروجك، لا تحرمينا من ابتسامتك.",
    "استندي عليّ، فأنا هنا لأجلك دائماً وأبداً.",
    "كل يوم يمر وأنتِ بخير هو عيد لقلبي.",
    "خذي نفساً عميقاً.. أنا هنا، ولن أترك يدكِ أبداً."
]

ALL_QURAN = [
    "﴿أَلَا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ﴾",
    "﴿فَإِنَّ مَعَ الْعُسْرِ يُسْرًا﴾",
    "﴿وَاصْبِرْ لِحُكْمِ رَبِّكَ فَإِنَّكَ بِأَعْيُنِنَا﴾",
    "﴿إِنَّ رَبِّي لَطِيفٌ لِّمَا يَشَاءُ﴾",
    "﴿وَإِذَا مَرِضْتُ فَهو يَشْفِينِ﴾"
]

# 4. إدارة الذاكرة (عشان ما تتكرر الرسائل)
if 'seen_love' not in st.session_state: st.session_state.seen_love = []
if 'seen_quran' not in st.session_state: st.session_state.seen_quran = []
if 'current_text' not in st.session_state: st.session_state.current_text = "أهلاً بكِ يا نبض قلبي"

# 5. الواجهة
st.markdown("<div class='main-title'>❤️ خديجة.. حبيبتي ❤️</div>", unsafe_allow_html=True)
st.markdown("<div class='heart-pulse'>💓</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    if st.button("رسالة حب ❤️"):
        rem = [m for m in ALL_LOVE if m not in st.session_state.seen_love]
        if rem:
            choice = random.choice(rem)
            st.session_state.seen_love.append(choice)
            st.session_state.current_text = choice
        else:
            st.session_state.current_text = "خلصت الرسائل، بس حبي لكِ دائم ❤️"

with col2:
    if st.button("آية للصبر 📖"):
        rem = [q for q in ALL_QURAN if q not in st.session_state.seen_quran]
        if rem:
            choice = random.choice(rem)
            st.session_state.seen_quran.append(choice)
            st.session_state.current_text = choice
        else:
            st.session_state.current_text = "انتهت الآيات، الله يحفظ قلبك ✨"

st.markdown(f"<div class='message-box'>{st.session_state.current_text}</div>", unsafe_allow_html=True)
