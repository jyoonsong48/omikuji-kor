import streamlit as st
import random
from PIL import Image
# 한글ver
# streamlit run omikuji_kor.py

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Gaegu&display=swap');
            
* {
  font-family: "Gaegu", sans-serif;
  font-weight: 400;
  font-style: normal;
}

</style>
""", unsafe_allow_html=True)


luck = {
    "대대길 (大大吉, 다이다이키치)": {"image": Image.open("대대길.png"), "weight": 1},
    "대길 (大吉, 다이키치)":   {"image": Image.open("대길.png"),   "weight": 15},
    "길 (吉, 키치)":     {"image": Image.open("길.png"),     "weight": 30},
    "소길 (小吉, 쇼키치)":   {"image": Image.open("소길.png"),   "weight": 25},
    "흉 (凶, 쿄)":     {"image": Image.open("흉.png"),     "weight": 20},
    "대흉 (大凶, 다이쿄)":   {"image": Image.open("대흉.png"),   "weight": 9},
}
lucks  = list(luck.keys())
weights = [v["weight"] for v in luck.values()]

lucky_colours_dict = {
    "#FF4B4B": "빨간색",
    "#1C67FF": "파란색",
    "#00E676": "초록색",
    "#FFD600": "노란색",
    "#9C27B0": "보라색",
    "#FF4081": "핑크색",
    "#FFFFFF": "하얀색",
    "#212121": "검은색"
}

lucky_colours = ["#FF4B4B", "#1C67FF", "#00E676", "#FFD600", "#9C27B0", "#FF4081", "#FFFFFF", "#212121"]
needs_bg = ["#FFD600", "FFFFFF"]

todays_luck = random.choices(lucks, weights=weights, k=1)[0]

st.set_page_config(
    page_title = "오늘의 운세: 오미쿠지", # 이름 바꾸기...
    page_icon = "🎐",
    initial_sidebar_state= None,
    menu_items={
        "Report a bug" : "https://mail.google.com/mail/?view=cm&to=jyoon.song48@gmail.com&su=%5BBug%20Report%5D&body=%5BPlease%20describe%20a%20bug%20or%20copy%26paste%20error%20message%20here.%5D",
        "About" : """오늘의 운세를 알려주는 오미쿠지 사이트입니다! 제비 디자인은 게임 단간론파에서 영감 받았습니다. 우뿌뿌~~ ╾━╤デ╦︻ʕ•⩊彡ʔ
        \n 자세한 설명은 여기로: https://github.com/jyoonsong48/omikuji-kor/blob/main/README.md"""}
)

st.title("오늘의 운세를 뽑아보세요!")

clicked = st.button("버튼 클릭해서 오늘의 운세 보기 🎋", use_container_width=True)

if not clicked:
    with st.expander("오미쿠지가 뭔가요?"):
        st.write("""오미쿠지(御神籤)는 일본의 신사나 절에서 길흉(吉凶)을 점치기 위해 뽑는 운세 종이입니다. 
                 대길처럼 좋은 운세는 잘 간직하기 위해 가져오는 경우가 많고 (제비 사진을 다운로드 해보세요), 흉(凶)이 나왔을 때는 나쁜 운을 멀리한다는 의미로 지정된 장소나 나뭇가지에 묶어두고 옵니다(새로고침 해서 버리기!).""")

if clicked:
    with st.spinner("오미쿠지 열어보는 중 ..."):
        st.image(luck[todays_luck]["image"])
        st.subheader(f"{todays_luck}!")
        if todays_luck != "흉 (凶, 쿄)":
            st.write(f"오늘의 럭키 넘버: {random.randint(1, 50)}")
        else:
            st.write("오늘의 럭키 넘버: 11037")
        lucky_colour= random.choices(lucky_colours, k=1)[0]        
        if lucky_colour in needs_bg:
            colour = f"<span style='color: {lucky_colour}; background-color: #333; padding: 4px 8px; border-radius: 4px;'> 오늘의 럭키 색깔: {lucky_colours_dict[lucky_colour]} </span>"
        elif lucky_colour == "#212121":
            colour = f"<span style='color: {lucky_colour}; background-color: #FFFFFF; padding: 4px 8px; border-radius: 4px;'> 오늘의 럭키 색깔: {lucky_colours_dict[lucky_colour]} </span>"
        else:
            colour = f"<span style='color: {lucky_colour};'> 오늘의 럭키 색깔: {lucky_colours_dict[lucky_colour]} </span>"
        st.markdown(colour, unsafe_allow_html=True)
        with st.expander("확률이 궁금해요!"):
            st.write("""
                     ??? : 1%
                     \n 대길 : 15%
                     \n 길 : 30%
                     \n 소길 : 25%
                     \n 흉 : 20%
                     \n 대흉 : 9%
                     """)
