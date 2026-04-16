import streamlit as st
from datetime import date, datetime
from korean_lunar_calendar import KoreanLunarCalendar

st.set_page_config(page_title="세모계 - 세상의 모든 계산기", page_icon="🔢", layout="centered")

st.title("🔢 세모계")
st.caption("세상의 모든 계산기")

st.divider()

st.subheader("📅 나이 계산기")

birthday = st.date_input("생년월일을 선택하세요", value=date(1990, 1, 1), min_value=date(1900, 1, 1), max_value=date.today())

if st.button("계산하기"):
    today = date.today()

    # 한국 나이
    korean_age = today.year - birthday.year + 1

    # 만 나이
    full_age = today.year - birthday.year
    if (today.month, today.day) < (birthday.month, birthday.day):
        full_age -= 1

    # 다음 생일까지
    next_birthday = birthday.replace(year=today.year)
    if next_birthday < today:
        next_birthday = birthday.replace(year=today.year + 1)
    days_left = (next_birthday - today).days

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("한국 나이", f"{korean_age}세")
    with col2:
        st.metric("만 나이", f"{full_age}세")
    with col3:
        st.metric("생일까지", f"{days_left}일")


st.subheader("🐯 띠 계산기")

띠_목록 = ["쥐", "소", "호랑이", "토끼", "용", "뱀", "말", "양", "원숭이", "닭", "개", "돼지"]
띠_이모지 = ["🐭", "🐮", "🐯", "🐰", "🐲", "🐍", "🐴", "🐑", "🐵", "🐔", "🐶", "🐷"]

birth_year = st.number_input("출생년도를 입력하세요", min_value=1900, max_value=date.today().year, value=1990, step=1)

if st.button("계산하기", key="띠계산"):
    idx = (birth_year - 4) % 12
    띠 = 띠_목록[idx]
    이모지 = 띠_이모지[idx]

    st.success(f"{birth_year}년생은 **{이모지} {띠}띠** 입니다!")

    st.divider()

st.subheader("⭐ 별자리 계산기")

별자리_목록 = [
    ("염소자리", "♑", (1,1), (1,19)),
    ("물병자리", "♒", (1,20), (2,18)),
    ("물고기자리", "♓", (2,19), (3,20)),
    ("양자리", "♈", (3,21), (4,19)),
    ("황소자리", "♉", (4,20), (5,20)),
    ("쌍둥이자리", "♊", (5,21), (6,21)),
    ("게자리", "♋", (6,22), (7,22)),
    ("사자자리", "♌", (7,23), (8,22)),
    ("처녀자리", "♍", (8,23), (9,22)),
    ("천칭자리", "♎", (9,23), (10,22)),
    ("전갈자리", "♏", (10,23), (11,22)),
    ("사수자리", "♐", (11,23), (12,21)),
    ("염소자리", "♑", (12,22), (12,31)),
]

col1, col2 = st.columns(2)
with col1:
    star_month = st.selectbox("월", range(1, 13), format_func=lambda x: f"{x}월")
with col2:
    star_day = st.number_input("일", min_value=1, max_value=31, value=1, step=1)

if st.button("계산하기", key="별자리계산"):
    import calendar
    max_day = calendar.monthrange(2000, star_month)[1]
    if star_day > max_day:
        st.error(f"{star_month}월은 {max_day}일까지만 있습니다.")
    else:
        결과 = None
        for 이름, 기호, 시작, 끝 in 별자리_목록:
            if (star_month, star_day) >= 시작 and (star_month, star_day) <= 끝:
                결과 = (이름, 기호)
                break
        if 결과:
            st.success(f"{star_month}월 {star_day}일은 **{결과[1]} {결과[0]}** 입니다!")
        else:
            st.error("날짜를 다시 확인해주세요.")

st.divider()

st.subheader("💑 띠별 궁합")

궁합_데이터 = {
    ("쥐","용"): 95, ("쥐","원숭이"): 90, ("쥐","소"): 85,
    ("소","뱀"): 95, ("소","닭"): 90, ("소","쥐"): 85,
    ("호랑이","말"): 95, ("호랑이","개"): 90, ("호랑이","돼지"): 85,
    ("토끼","양"): 95, ("토끼","돼지"): 90, ("토끼","개"): 85,
    ("용","쥐"): 95, ("용","원숭이"): 90, ("용","닭"): 85,
    ("뱀","소"): 95, ("뱀","닭"): 90, ("뱀","원숭이"): 85,
    ("말","호랑이"): 95, ("말","개"): 90, ("말","양"): 85,
    ("양","토끼"): 95, ("양","돼지"): 90, ("양","말"): 85,
    ("원숭이","쥐"): 95, ("원숭이","용"): 90, ("원숭이","뱀"): 85,
    ("닭","소"): 95, ("닭","뱀"): 90, ("닭","용"): 85,
    ("개","호랑이"): 95, ("개","말"): 90, ("개","토끼"): 85,
    ("돼지","토끼"): 95, ("돼지","양"): 90, ("돼지","호랑이"): 85,
}

col1, col2 = st.columns(2)
with col1:
    내띠 = st.selectbox("내 띠", 띠_목록, key="내띠")
with col2:
    상대띠 = st.selectbox("상대방 띠", 띠_목록, key="상대띠")

if st.button("궁합보기", key="궁합계산"):
    점수 = 궁합_데이터.get((내띠, 상대띠)) or 궁합_데이터.get((상대띠, 내띠)) or 70

    if 점수 >= 90:
        등급 = "최고의 궁합 💕"
    elif 점수 >= 85:
        등급 = "좋은 궁합 😊"
    else:
        등급 = "무난한 궁합 🙂"

    st.metric("궁합 점수", f"{점수}점")
    st.success(f"{내띠}띠 + {상대띠}띠 = **{등급}**")

    
# ==================== D-Day 계산기 ====================

st.subheader("📅 D-Day 계산기")

today = datetime.today().date()

target_date = st.date_input(
        "목표 날짜를 선택하세요",
        value=today,
        min_value=date(1900, 1, 1),
        max_value=date(2100, 12, 31),
    )

delta = (target_date - today).days

st.markdown("---")

if delta > 0:
    label = f"D - {delta}"
    msg = f"목표일까지 **{delta}일** 남았습니다."
elif delta == 0:
    label = "D - DAY"
    msg = "🎉 오늘이 바로 그 날입니다!"
else:
    label = f"D + {abs(delta)}"
    msg = f"목표일로부터 **{abs(delta)}일** 지났습니다."

st.metric(label="", value=label)
st.info(msg)

# ── 음력 ↔ 양력 변환기 ──────────────────────────────────────────
st.subheader("🌙 음력 ↔ 양력 변환기")


conv_mode = st.radio(
    "변환 방향 선택",
    ["양력 → 음력", "음력 → 양력"],
    horizontal=True,
    key="conv_mode"
)

cal = KoreanLunarCalendar()

if conv_mode == "양력 → 음력":
    solar_input = st.date_input(
        "양력 날짜",
        value=date.today(),
        min_value=date(1000, 2, 13),
        max_value=date(2050, 12, 31),
        key="solar_input"
    )
    if st.button("음력으로 변환", key="to_lunar"):
        cal.setSolarDate(solar_input.year, solar_input.month, solar_input.day)
        lunar_str = cal.LunarIsoFormat()
        is_leap = cal.isIntercalation
        parts = lunar_str.replace(" Intercalation", "").split("-")
        ly, lm, ld = int(parts[0]), int(parts[1]), int(parts[2])
        leap_label = " (윤달)" if is_leap else ""
        st.metric("음력 날짜", f"{ly}년 {lm}월 {ld}일{leap_label}")
        if is_leap:
            st.info("☑️ 윤달입니다.")

else:
    col1, col2, col3 = st.columns(3)
    with col1:
        lunar_year = st.number_input("음력 연도", min_value=1000, max_value=2050,
                                     value=date.today().year, step=1, key="lunar_year")
    with col2:
        lunar_month = st.number_input("음력 월", min_value=1, max_value=12,
                                      value=date.today().month, step=1, key="lunar_month")
    with col3:
        lunar_day = st.number_input("음력 일", min_value=1, max_value=30,
                                    value=1, step=1, key="lunar_day")

    is_intercalation = st.checkbox("윤달 여부", key="is_intercalation")

    if st.button("양력으로 변환", key="to_solar"):
        try:
            cal.setLunarDate(int(lunar_year), int(lunar_month), int(lunar_day), is_intercalation)
            solar_str = cal.SolarIsoFormat()
            if solar_str == "0000-00-00":
                st.error("❌ 유효하지 않은 음력 날짜입니다. 날짜를 확인해주세요.")
            else:
                sy, sm, sd = map(int, solar_str.split("-"))
                result_date = date(sy, sm, sd)
                leap_label = " (윤달)" if is_intercalation else ""
                st.metric("양력 날짜", f"{sy}년 {sm}월 {sd}일")
                st.info(f"📅 음력 {int(lunar_year)}년 {int(lunar_month)}월 {int(lunar_day)}일{leap_label} → 양력 {result_date.strftime('%Y년 %m월 %d일 (%A)')}")
        except Exception:
            st.error("❌ 유효하지 않은 음력 날짜입니다. 날짜를 확인해주세요.")

            st.divider()

st.divider()

st.subheader("🎌 공휴일 계산기")
st.caption("※ 대체공휴일 등 일부 항목은 참고용입니다.")
import holidays
from collections import defaultdict

KR_HOLIDAY_NAMES = {
    "New Year's Day": "새해 첫날",
    "Korean New Year's Day": "설날",
    "Korean New Year Holiday": "설날 연휴",
    "The day preceding Korean New Year": "설날 연휴",
    "Independence Movement Day": "삼일절",
    "Children's Day": "어린이날",
    "Buddha's Birthday": "부처님 오신 날",
    "Memorial Day": "현충일",
    "Liberation Day": "광복절",
    "Chuseok": "추석",
    "Chuseok Holiday": "추석 연휴",
    "The day preceding Chuseok": "추석 전날",
    "National Foundation Day": "개천절",
    "Hangul Day": "한글날",
    "Christmas Day": "크리스마스",
    "Substitute Holiday": "대체공휴일",
    "Korean New Year": "설날",
    "Local Election Day": "지방선거",
    "The second day of Korean New Year": "설날 연휴",
    "Constitution Day": "제헌절",
}

def kr_name(eng):
    for k, v in KR_HOLIDAY_NAMES.items():
        if k in eng:
            return v
    return eng

mode = st.radio("기능 선택", ["특정 날짜 확인", "연간 공휴일 목록"], horizontal=True, key="hol_mode")

if mode == "특정 날짜 확인":
    check_date = st.date_input("날짜 선택", key="hol_check")
    if st.button("확인", key="hol_btn"):
        kr_holidays = holidays.KR(years=check_date.year)
        if check_date in kr_holidays:
            st.success(f"✅ {check_date} 는 **{kr_name(kr_holidays[check_date])}** 입니다.")
        else:
            st.info(f"❌ {check_date} 는 공휴일이 아닙니다.")

else:
    year = st.number_input("연도", min_value=2000, max_value=2100,
                           value=2025, step=1, key="hol_year")
    if st.button("조회", key="hol_list_btn"):
        kr_holidays = holidays.KR(years=int(year))
        by_month = defaultdict(list)
        for d, name in sorted(kr_holidays.items()):
            by_month[d.month].append((d, name))
        for month in sorted(by_month):
            st.markdown(f"**{month}월**")
            for d, name in by_month[month]:
                dow = ["월","화","수","목","금","토","일"][d.weekday()]
                st.write(f"　{d.strftime('%m/%d')} ({dow}) — {kr_name(name)}")