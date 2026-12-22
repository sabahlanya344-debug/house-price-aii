import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import folium
from streamlit_folium import st_folium

st.set_page_config(
    page_title="زانکۆی هەڵەبجە | سیستەمی زیرەکی نرخی خانووبەرە",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================= ULTRA-CLEAN & LUXURY ACADEMIC CSS =================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Noto Sans Arabic', sans-serif !important;
        direction: rtl;
        text-align: right;
    }

    .stApp {
        background: #0b1120;
        color: #f8fafc;
    }

    /* Labels & Inputs - Clean & Easy on the Eyes */
    label, .stSelectbox label, .stNumberInput label, div[data-testid="stCheckbox"] label {
        color: #e2e8f0 !important;
        font-size: 0.96rem !important;
        font-weight: 600 !important;
        margin-bottom: 6px !important;
    }

    h1, h2, h3, h4 {
        color: #ffffff !important;
        font-weight: 700 !important;
    }

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background-color: #162032 !important;
        border: 1px solid #2d3f59 !important;
        color: #f8fafc !important;
        border-radius: 10px !important;
        padding: 4px 8px !important;
        min-height: 44px !important;
    }

    div[data-baseweb="select"] > div:hover,
    div[data-baseweb="input"] > div:hover {
        border-color: #d4af37 !important;
    }

    input {
        color: #f8fafc !important;
        text-align: right;
    }

    /* University & Luxury Hero Banner */
    .exec-hero {
        position: relative;
        background: linear-gradient(105deg, rgba(11, 17, 32, 0.94) 38%, rgba(15, 23, 42, 0.65) 100%),
                    url('https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=1600&q=80') center/cover no-repeat;
        border: 1px solid rgba(212, 175, 55, 0.35);
        border-top: 4px solid #d4af37;
        border-radius: 22px;
        padding: 42px 44px;
        margin-bottom: 24px;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
    }

    .uni-badge {
        display: inline-block;
        background: rgba(212, 175, 55, 0.16);
        border: 1px solid rgba(212, 175, 55, 0.55);
        color: #fde047;
        padding: 6px 18px;
        border-radius: 999px;
        font-size: 0.9rem;
        font-weight: 700;
        margin-bottom: 14px;
    }

    .exec-title {
        font-size: 2.3rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 10px;
        line-height: 1.35;
    }

    .exec-gold {
        color: #f59e0b;
    }

    .exec-sub {
        color: #cbd5e1;
        font-size: 1.04rem;
        max-width: 780px;
        margin-bottom: 26px;
        line-height: 1.7;
    }

    /* Project Team Strip */
    .team-strip {
        display: flex;
        flex-wrap: wrap;
        gap: 16px;
        align-items: center;
        background: rgba(15, 23, 42, 0.85);
        backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-right: 4px solid #d4af37;
        padding: 14px 22px;
        border-radius: 14px;
        width: fit-content;
    }

    .team-item {
        font-size: 0.95rem;
        color: #e2e8f0;
    }

    .team-item strong {
        color: #fde047;
    }

    /* Form Cards */
    .form-card {
        background: #111a2e;
        border: 1px solid #1e2d45;
        border-radius: 16px;
        padding: 24px 28px;
        margin-bottom: 20px;
    }

    .form-card-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #f59e0b;
        margin-bottom: 16px;
        padding-bottom: 10px;
        border-bottom: 1px solid #1e2d45;
    }

    /* Result Box */
    .result-card {
        background: linear-gradient(135deg, #064e3b 0%, #0b1120 100%);
        border: 1.5px solid #10b981;
        border-radius: 20px;
        padding: 36px 28px;
        text-align: center;
        margin: 24px 0;
        box-shadow: 0 18px 40px rgba(16, 185, 129, 0.2);
    }

    .res-tag {
        font-size: 0.95rem;
        color: #6ee7b7;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .res-price {
        font-size: 3.2rem;
        font-weight: 800;
        color: #ffffff;
        direction: ltr;
        margin: 0;
    }

    .res-daftar {
        font-size: 1.45rem;
        font-weight: 700;
        color: #fde047;
        margin-top: 8px;
    }

    /* Button */
    div.stButton > button {
        background: linear-gradient(90deg, #d4af37 0%, #f59e0b 100%) !important;
        color: #0b1120 !important;
        font-weight: 800 !important;
        font-size: 1.12rem !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 15px 30px !important;
        width: 100% !important;
        box-shadow: 0 10px 25px rgba(212, 175, 55, 0.25) !important;
    }

    div.stButton > button:hover {
        background: linear-gradient(90deg, #fde047 0%, #fbbf24 100%) !important;
    }

    div[data-testid="stMetric"] {
        background: #111a2e;
        border: 1px solid #1e2d45;
        padding: 16px 20px;
        border-radius: 12px;
        text-align: center;
    }

    .map-legend {
        display: flex;
        gap: 22px;
        justify-content: center;
        background: #111a2e;
        border: 1px solid #1e2d45;
        padding: 12px 22px;
        border-radius: 12px;
        margin-bottom: 14px;
        font-size: 0.94rem;
    }

    .footer-box {
        text-align: center;
        color: #64748b;
        font-size: 0.88rem;
        margin-top: 36px;
        padding-top: 18px;
        border-top: 1px solid #1e2d45;
    }
</style>
""", unsafe_allow_html=True)

MODEL_PATH = "house_price_model_FINAL_80_PLUS.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

if not os.path.exists(MODEL_PATH):
    st.error("فایلی مۆدێلەکە نەدۆزرایەوە: " + MODEL_PATH)
    st.stop()

model = load_model()
ALL_FEATURES = list(model.feature_names_in_)

# ================= MAPPING DICTIONARIES =================
CITY_MAP = {"هەڵەبجەی شهید": 0, "سلێمانی": 1}

HALABJA_NB = {
    "کانی قولکە": 0, "شارەوانی": 1, "گۆران سیتی(زۆنی بی)": 2,
    "گۆران سیتی (زۆنی ئەی)": 3, "گۆران سیتی(زۆنی سی)": 4, "ئەندازیاران": 5,
    "پاشا": 6, "مامۆستایان": 7, "شەهیدان": 8, "بەختیاری": 9,
    "زەمەقی": 10, "کانی ئاشقان": 11, "مەجموعە": 33,
}

SULAIMANI_NB = {
    "جادەی ٣٠ م": 12, "ڕاپەڕین": 13, "تاسڵوجە": 14, "گۆیژە": 15,
    "ئازادی": 16, "کازیوە": 17, "چوارچرا": 18, "تووی مەلیک": 19,
    "عەقاری": 20, "چوارباخ": 21, "ئاشتی": 22, "کوردسات": 23,
    "ئیبراھیم ئەحمەد": 24, "زەرگەتە": 25, "قڕگە": 26, "وەڵۆبە": 27,
    "سەرچنار": 28, "مەجیدبەگ": 29, "شۆڕش": 31, "ڕاپەڕینی تازە": 32,
    "بەختیاری": 34,
}

HOUSE_TYPE_MAP = {
    "خانووی ئاسایی": 0, "خانوی مۆدێرن": 1,
    "خانوی مۆدێرنی ناو سیتی": 3, "خانوی ئاسای ناو سیتی": 4,
}
TITLE_DEED_MAP = {"سەنەدی تاپۆ (ملکی)": 1, "تاپۆی نیە بەس کێشەی بۆ دروست نابێ لە ئایندە": 0}
LAND_COND_MAP = {"زەوی تەخت": 1, "زەوی لێژ / لێژایی": 0}
STREET_INFO_MAP = {"قیرتاو": 0, "کۆنکرێت": 1, "لم و چەو": 2}
ORIENTATION_MAP = {"باشوور / قیبلە": 0, "باکوور": 1, "ڕۆژهەڵات": 3, "ڕۆژئاوا": 4}
POSITION_MAP = {"کۆڵانی کراوە": 0, "شەقامی سەرەکی": 1, "گۆشە / سەر دوو شەقام (دوو ڕوو)": 2, "کۆڵانی بنبەست": 3}
NOISE_MAP = {"بێدەنگ و هێمن": 0, "مامناوەند": 1, "قەرەباڵغ و پڕ دەنگودەنگ": 2}
VIEW_MAP = {"دیمەنی ئاسایی": 0, "دیمەنی کراوەی شاخ": 1, "دیمەنی شار": 2}
COMMERCIAL_MAP = {"تەنها بۆ نیشتەجێبوون": 0, "لە شەقامی بازرگانیدایە": 1, "گونجاوە بۆ دووکان یان ئۆفیس": 2}
BASEMENT_MAP = {"هیچکامیان": 0, "ژێرزەمینی تەواو": 1, "نیوە ژێرزەمین": 2, "کۆگا / مەخزەنی سەربەخۆ": 3}
AGE_MAP = {"نوێ / کلیل تەسلیم": 2, "کەمتر لە ٥ ساڵ": 1, "٥ تا ١٠ ساڵ": 0, "١٥ تا ٢٠ ساڵ": 3, "٢٠ ساڵ زیاتر": 4}
RENOVATION_MAP = {
    "کۆنە و پێویستی بە نۆژەنکردنەوە هەیە": 0, "نوێیە و پێویستی بە نۆژەنکردنەوە نییە": 1,
    "بەشێکی نۆژەنکراوەتەوە": 2, "بە تەواوی نۆژەنکراوەتەوە": 3,
}
QUALITY_MAP = {"سادە": 0, "مامناوەند": 1, "بەرز / لۆکس": 2}
FACADE_MAP = {
    "لەبغ": 0, "لەبغی جوانکاری": 1, "کاشی / سەرامیک": 2,
    "دیکۆری تورکی": 3, "بەردی ئاسایی": 4, "بەردی مەڕمەڕ": 5,
}

# کۆئۆردیناتی نەخشەی گەڕەکەکانی هەڵەبجە و سلێمانی
HALABJA_MAP_DATA = [
    {"name": "گۆران سیتی (زۆنی ئەی)", "lat": 35.1825, "lon": 45.9735, "avg_price": 115000, "tier": "بەرز"},
    {"name": "گۆران سیتی (زۆنی بی)", "lat": 35.1802, "lon": 45.9760, "avg_price": 98000, "tier": "بەرز"},
    {"name": "گۆران سیتی (زۆنی سی)", "lat": 35.1780, "lon": 45.9720, "avg_price": 82000, "tier": "مامناوەند"},
    {"name": "شارەوانی", "lat": 35.1778, "lon": 45.9862, "avg_price": 92000, "tier": "بەرز"},
    {"name": "ئەندازیاران", "lat": 35.1755, "lon": 45.9820, "avg_price": 85000, "tier": "مامناوەند"},
    {"name": "مامۆستایان", "lat": 35.1720, "lon": 45.9885, "avg_price": 76000, "tier": "مامناوەند"},
    {"name": "پاشا", "lat": 35.1795, "lon": 45.9910, "avg_price": 72000, "tier": "مامناوەند"},
    {"name": "بەختیاری", "lat": 35.1695, "lon": 45.9810, "avg_price": 68000, "tier": "هەرزان"},
    {"name": "کانی قولکە", "lat": 35.1740, "lon": 45.9960, "avg_price": 58000, "tier": "هەرزان"},
    {"name": "شەهیدان", "lat": 35.1670, "lon": 45.9890, "avg_price": 55000, "tier": "هەرزان"},
    {"name": "زەمەقی", "lat": 35.1620, "lon": 45.9750, "avg_price": 52000, "tier": "هەرزان"},
    {"name": "کانی ئاشقان", "lat": 35.1650, "lon": 45.9980, "avg_price": 49000, "tier": "هەرزان"},
]

SULAIMANI_MAP_DATA = [
    {"name": "بەختیاری", "lat": 35.5680, "lon": 45.4120, "avg_price": 210000, "tier": "بەرز"},
    {"name": "عەقاری", "lat": 35.5630, "lon": 45.4250, "avg_price": 195000, "tier": "بەرز"},
    {"name": "گۆیژە", "lat": 35.5750, "lon": 45.4500, "avg_price": 185000, "tier": "بەرز"},
    {"name": "تووی مەلیک", "lat": 35.5665, "lon": 45.4420, "avg_price": 175000, "tier": "بەرز"},
    {"name": "ئازادی", "lat": 35.5590, "lon": 45.4490, "avg_price": 150000, "tier": "مامناوەند"},
    {"name": "چوارچرا", "lat": 35.5520, "lon": 45.4100, "avg_price": 135000, "tier": "مامناوەند"},
    {"name": "کازیوە", "lat": 35.5480, "lon": 45.4620, "avg_price": 120000, "tier": "مامناوەند"},
    {"name": "ئیبراھیم ئەحمەد", "lat": 35.5730, "lon": 45.3980, "avg_price": 110000, "tier": "مامناوەند"},
    {"name": "ڕاپەڕین", "lat": 35.5710, "lon": 45.3520, "avg_price": 85000, "tier": "هەرزان"},
    {"name": "تاسڵوجە", "lat": 35.5700, "lon": 45.2800, "avg_price": 75000, "tier": "هەرزان"},
    {"name": "قڕگە", "lat": 35.5320, "lon": 45.4350, "avg_price": 72000, "tier": "هەرزان"},
    {"name": "وەڵۆبە", "lat": 35.5280, "lon": 45.4500, "avg_price": 68000, "tier": "هەرزان"},
]

# ================= EXECUTIVE UNIVERSITY HERO =================
st.markdown("""
<div class="exec-hero">
    <div class="uni-badge">🎓 زانکۆی هەڵەبجە — University of Halabja</div>
    <div class="exec-title">پلاتفۆرمی زیرەکی خەمڵاندنی نرخی خانووبەرە <span class="exec-gold">| AI Real Estate</span></div>
    <div class="exec-sub">سیستەمێکی ئەکادیمی و پێشکەوتوو بۆ خەمڵاندنی وردی نرخی خانوو لە هەردوو شاری هەڵەبجەی شهید و سلێمانی، بە پشتبەستن بە زیرەکیی دەستکرد (Machine Learning) و نەخشەی زیندووی جوگرافی.</div>
    <div class="team-strip">
        <div class="team-item">👥 <strong>ئامادەکردنی:</strong> شاکاڵ ، لەنیا ، سارا</div>
        <div class="team-item">|</div>
        <div class="team-item">👨‍🏫 <strong>سەرپەرشتیار:</strong> مامۆستا محمد</div>
    </div>
</div>
""", unsafe_allow_html=True)

tab_predict, tab_map, tab_about = st.tabs([
    "🔮 خەمڵاندنی نرخی خانوو",
    "🗺️ نەخشەی زیندووی نرخەکان",
    "📊 دەربارەی پڕۆژە"
])

# ================= TAB 1: PREDICT (CLEAN & ORGANIZED) =================
with tab_predict:
    # Card 1: Location & Type
    st.markdown('<div class="form-card"><div class="form-card-title">١. شوێن و جۆری خانوو</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        city_ku = st.selectbox("شار", list(CITY_MAP.keys()))
    with c2:
        nb_dict = HALABJA_NB if city_ku == "هەڵەبجەی شهید" else SULAIMANI_NB
        nb_ku = st.selectbox("گەڕەک", list(nb_dict.keys()))
    with c3:
        house_type_ku = st.selectbox("جۆری خانوو", list(HOUSE_TYPE_MAP.keys()))
    st.markdown('</div>', unsafe_allow_html=True)

    # Card 2: Area & Structure
    st.markdown('<div class="form-card"><div class="form-card-title">٢. ڕووبەر، نهۆم و ژوورەکان</div>', unsafe_allow_html=True)
    d1, d2, d3 = st.columns(3)
    with d1:
        land_area = st.number_input("ڕووبەری زەوی (م²)", min_value=20.0, max_value=5000.0, value=200.0, step=10.0)
        num_floors = st.number_input("ژمارەی نهۆمەکان", min_value=1, max_value=6, value=1, step=1)
    with d2:
        built_up_area = st.number_input("ڕووبەری بیناکراو (م²)", min_value=20.0, max_value=5000.0, value=160.0, step=10.0)
        total_rooms = st.number_input("کۆی گشتی ژوورەکان", min_value=1, max_value=20, value=5, step=1)
    with d3:
        bed_room = st.number_input("ژمارەی ژووری نوستن", min_value=0, max_value=10, value=2, step=1)
        baths = st.number_input("ژمارەی حەمام و تەوالێت", min_value=1, max_value=10, value=2, step=1)
    st.markdown('</div>', unsafe_allow_html=True)

    # Card 3: Quality & Legal
    st.markdown('<div class="form-card"><div class="form-card-title">٣. سەنەد، تەمەن و کوالێتیی خانوو</div>', unsafe_allow_html=True)
    q1, q2, q3 = st.columns(3)
    with q1:
        title_deed_ku = st.selectbox("جۆری سەنەد (تاپۆ)", list(TITLE_DEED_MAP.keys()))
    with q2:
        age_ku = st.selectbox("تەمەنی خانوو", list(AGE_MAP.keys()), index=2)
    with q3:
        quality_ku = st.selectbox("کوالێتیی بیناسازی", list(QUALITY_MAP.keys()), index=1)
    st.markdown('</div>', unsafe_allow_html=True)

    # Optional Details (Hidden by default so the screen stays super clean!)
    with st.expander("⚙️ تایبەتمەندییە وردەکان و خزمەتگوزارییەکان (ئەگەر دەتەوێت دەستکاریان بکەیت)"):
        a1, a2, a3 = st.columns(3)
        with a1:
            house_width = st.number_input("پانیی ڕووکاری خانوو (مەتر)", min_value=1.0, max_value=100.0, value=10.0, step=0.5)
            house_length = st.number_input("درێژیی خانوو (مەتر)", min_value=1.0, max_value=100.0, value=20.0, step=0.5)
            street_width = st.number_input("پانیی شەقام (مەتر)", min_value=4, max_value=60, value=10, step=1)
            land_cond_ku = st.selectbox("بارودۆخی زەوی", list(LAND_COND_MAP.keys()))
            street_info_ku = st.selectbox("زانیاری شەقام", list(STREET_INFO_MAP.keys()))
            orientation_ku = st.selectbox("ئاڕاستەی خانوو", list(ORIENTATION_MAP.keys()))
            position_ku = st.selectbox("شوێنی خانوو لەسەر شەقام", list(POSITION_MAP.keys()))

        with a2:
            noise_ku = st.selectbox("ئاستی قەرەباڵغی و ژاوەژاو", list(NOISE_MAP.keys()), index=1)
            view_ku = st.selectbox("دیمەنی خانوو", list(VIEW_MAP.keys()))
            commercial_ku = st.selectbox("توانای بازرگانی", list(COMMERCIAL_MAP.keys()))
            basement_ku = st.selectbox("ژێرزەمین یان کۆگا", list(BASEMENT_MAP.keys()))
            renovation_ku = st.selectbox("دۆخی نۆژەنکردنەوە", list(RENOVATION_MAP.keys()), index=1)
            facade_ku = st.selectbox("جۆری ڕووکاری دەرەوە", list(FACADE_MAP.keys()), index=1)
            holll = st.number_input("ژمارەی هۆڵ", min_value=0, max_value=5, value=1, step=1)
            kitchen = st.number_input("ژمارەی مەتبەخ", min_value=0, max_value=4, value=1, step=1)
            guest_room = st.number_input("ژمارەی ژووری میوان", min_value=0, max_value=4, value=1, step=1)

        with a3:
            st.markdown("خزمەتگوزارییە بەردەستەکان:")
            open_plan = st.checkbox("مەتبەخی ئۆپن (Open-plan)")
            gypsum = st.checkbox("سەقفی مەغربی / گەبس", value=True)
            hardwood = st.checkbox("زەوی تەختە / پارکت")
            attic = st.checkbox("هەورەبان")
            double_glazed = st.checkbox("دەرگا و پەنجەرەی عەزل")
            garage = st.checkbox("گەراج", value=True)
            yard = st.checkbox("حەوشە", value=True)
            garden = st.checkbox("باخچە")
            solar = st.checkbox("سیستەمی وزەی خۆر")
            gas = st.checkbox("سیستەمی گازی ناوەندی")
            heating = st.checkbox("شوفاژ / بۆیلەر")
            water_well = st.checkbox("بیر / ئاوی سەربەخۆ")
            near_service = st.slider("ژمارەی خزمەتگوزارییە نزیکەکان", 0, 5, 3)

    st.write("")
    if st.button("✨ خەمڵاندنی نرخی خانووەکە"):
        input_dict = {
            "City": CITY_MAP[city_ku],
            "Neighborhood": nb_dict[nb_ku],
            "Neigborhood": nb_dict[nb_ku],
            "House type": HOUSE_TYPE_MAP[house_type_ku],
            "Land area": land_area,
            "House width": house_width,
            "House length": house_length,
            "Land condition": LAND_COND_MAP[land_cond_ku],
            "Built-up area": built_up_area,
            "Title deed": TITLE_DEED_MAP[title_deed_ku],
            "Street width": street_width,
            "Street information": STREET_INFO_MAP[street_info_ku],
            "House orientation": ORIENTATION_MAP[orientation_ku],
            "Property location / Position on the street": POSITION_MAP[position_ku],
            "Neighborhood noise and traffic level": NOISE_MAP[noise_ku],
            "House view": VIEW_MAP[view_ku],
            "Commercial potential of the location": COMMERCIAL_MAP[commercial_ku],
            "Number of floors": num_floors,
            "Total number of rooms": total_rooms,
            "Bed room": bed_room,
            "Holll": holll,
            "Open-plan living area": 1 if open_plan else 0,
            "Kitchen": kitchen,
            "Guest room": guest_room,
            "Number of bathrooms and toilets": baths,
            "Availability of a basement or storage room": BASEMENT_MAP[basement_ku],
            "Property age": AGE_MAP[age_ku],
            "Renovation status": RENOVATION_MAP[renovation_ku],
            "Build quality": QUALITY_MAP[quality_ku],
            "E xterior facade type": FACADE_MAP[facade_ku],
            "Gypsum ceiling": 1 if gypsum else 0,
            "Hardwood flooring": 1 if hardwood else 0,
            "Attic": 2 if attic else 0,
            "Double-glazed windows": 2 if double_glazed else 0,
            "Garage": 1 if garage else 0,
            "Yard": 1 if yard else 0,
            "Garden": 2 if garden else 0,
            "Solar power system": 3 if solar else 0,
            "Gas system": 4 if gas else 0,
            "Central heating system": 5 if heating else 0,
            "Water well": 1 if water_well else 0,
            "Near public service": near_service,
        }

        # یەکسانکردنی ناوی ستوونەکان بۆ نەهێشتنی هەڵەی \n و سپەیسی زیادە
        clean_input = {k.strip(): v for k, v in input_dict.items()}

        row_data = {}
        for col in ALL_FEATURES:
            clean_col = col.strip()
            if clean_col in clean_input:
                row_data[col] = clean_input[clean_col]
            else:
                row_data[col] = np.nan

        input_df = pd.DataFrame([row_data])

        # هەژمارکردنی تایبەتمەندییە ئەندازیارییەکان بە شێوەیەکی سەلامەت
        land = float(input_dict["Land area"])
        built = float(input_dict["Built-up area"])
        rooms = float(input_dict["Total number of rooms"])
        bths = float(input_dict["Number of bathrooms and toilets"])
        beds = float(input_dict["Bed room"])
        floors = float(input_dict["Number of floors"]) if float(input_dict["Number of floors"]) != 0 else np.nan

        if "area_ratio" in ALL_FEATURES:
            input_df["area_ratio"] = built / (land if land != 0 else np.nan)
        if "total_area_sum" in ALL_FEATURES:
            input_df["total_area_sum"] = land + built
        if "total_rooms_baths" in ALL_FEATURES:
            input_df["total_rooms_baths"] = rooms + bths
        if "beds_per_floor" in ALL_FEATURES:
            input_df["beds_per_floor"] = beds / floors

        input_df = input_df[ALL_FEATURES]

        try:
            pred_usd = max(0.0, float(model.predict(input_df)[0]))
            pred_daftar = pred_usd / 10000.0

            html_box = (
                '<div class="result-card">'
                '<div class="res-tag">نرخی خەمڵێنراوی بازاڕ</div>'
                '<div class="res-price">$' + f'{pred_usd:,.0f}' + '</div>'
                '<div class="res-daftar">نزیکەی ' + f'{pred_daftar:,.2f}' + ' دەفتەر</div>'
                '</div>'
            )
            st.markdown(html_box, unsafe_allow_html=True)

            area_ratio_val = built / (land if land != 0 else 1)
            total_area_val = land + built
            total_rb_val = rooms + bths
            beds_floor_val = beds / (float(num_floors) if float(num_floors) != 0 else 1)

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("ڕێژەی بینا بۆ زەوی", f"{area_ratio_val:.2f}")
            m2.metric("کۆی گشتی ڕووبەر", f"{total_area_val:,.0f} م²")
            m3.metric("کۆی ژوور و حەمام", f"{total_rb_val:.0f}")
            m4.metric("ژووری نوستن بۆ هەر نهۆمێک", f"{beds_floor_val:.2f}")
        except Exception as e:
            st.error("هەڵە لە کاتی پێشبینیکردن: " + str(e))

# ================= TAB 2: REAL STREET & BUILDING MAP =================
with tab_map:
    st.markdown('<div class="form-card"><div class="form-card-title">🗺️ نەخشەی زیندووی شەقام، خانوو و ئاستی نرخەکان</div>', unsafe_allow_html=True)
    map_city = st.radio("شارێک هەڵبژێرە:", ["هەڵەبجەی شهید", "سلێمانی"], horizontal=True)

    st.markdown("""
    <div class="map-legend">
        <span>🔴 <strong>سوور:</strong> ناوچەی نرخی بەرز</span>
        <span>🟠 <strong>پرتەقاڵی:</strong> ناوچەی نرخی مامناوەند</span>
        <span>🟢 <strong>سەوز:</strong> ناوچەی نرخی گونجاو / هەرزان</span>
    </div>
    """, unsafe_allow_html=True)

    if map_city == "هەڵەبجەی شهید":
        center = [35.1745, 45.9840]
        points = HALABJA_MAP_DATA
        zoom_lvl = 14
    else:
        center = [35.5600, 45.4100]
        points = SULAIMANI_MAP_DATA
        zoom_lvl = 12

    m = folium.Map(location=center, zoom_start=zoom_lvl, tiles="OpenStreetMap")

    for p in points:
        if p["tier"] == "بەرز":
            color = "#dc2626"
        elif p["tier"] == "مامناوەند":
            color = "#d97706"
        else:
            color = "#16a34a"

        popup_html = f"""
        <div style="font-family:sans-serif; direction:rtl; text-align:right; min-width:165px;">
            <strong style="font-size:15px; color:#0f172a;">{p['name']}</strong><br>
            <span>ئاستی نرخ: <strong style="color:{color};">{p['tier']}</strong></span><br>
            <span>تێکڕای نرخ: <strong>${p['avg_price']:,.0f}</strong></span><br>
            <span>نزیکەی <strong>{p['avg_price']/10000:.1f} دەفتەر</strong></span>
        </div>
        """
        folium.CircleMarker(
            location=[p["lat"], p["lon"]],
            radius=13,
            popup=folium.Popup(popup_html, max_width=240),
            tooltip=f"{p['name']} — {p['avg_price']/10000:.1f} دەفتەر ({p['tier']})",
            color=color,
            weight=2,
            fill=True,
            fill_color=color,
            fill_opacity=0.82
        ).add_to(m)

    st_folium(m, width=1200, height=540)
    st.markdown('</div>', unsafe_allow_html=True)

# ================= TAB 3: ABOUT PROJECT =================
with tab_about:
    st.markdown('<div class="form-card"><div class="form-card-title">📊 دەربارەی پڕۆژەکە</div>', unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("### 🎓 زانکۆی هەڵەبجە — University of Halabja")
        st.markdown("- خاوەنی پڕۆژە: شاکاڵ ، لەنیا ، سارا")
        st.markdown("- سەرپەرشتیار: مامۆستا محمد")
        st.markdown("- مۆدێلی بەکارهاتوو: Gradient Boosting Regressor")
    with col_b:
        st.markdown("### ⚙️ تایبەتمەندییە ئەندازیارییەکان")
        st.markdown("- **area_ratio:** ڕووبەری بیناکراو ÷ ڕووبەری زەوی")
        st.markdown("- **total_area_sum:** ڕووبەری زەوی + ڕووبەری بیناکراو")
        st.markdown("- **total_rooms_baths:** کۆی ژوورەکان + حەمام و تەوالێت")
        st.markdown("- **beds_per_floor:** ژووری نوستن ÷ ژمارەی نهۆمەکان")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="footer-box">
    زانکۆی هەڵەبجە (University of Halabja) • ئامادەکردنی: شاکاڵ، لەنیا، سارا • سەرپەرشتیار: مامۆستا محمد
</div>
""", unsafe_allow_html=True)
