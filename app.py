import streamlit as st
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

st.image("snu_mark.jpg", width=200)

# --- 페이지 기본 설정 ---
st.set_page_config(
    page_title="SNU Lunar Lab - RGB Analyzer",
    page_icon="🌕",
    layout="centered"
)

# --- 서울대 느낌 CSS (톤 다운, 단정) ---
st.markdown("""
<style>
/* 전체 폭 약간 좁혀서 더 '문서' 느낌 */
.block-container { padding-top: 2rem; max-width: 860px; }

/* 타이틀 */
h1, h2, h3 { letter-spacing: -0.3px; }

/* 카드 느낌 박스 */
.snu-card {
  border: 1px solid rgba(0,0,0,0.08);
  border-radius: 14px;
  padding: 16px 18px;
  background: rgba(255,255,255,0.65);
  box-shadow: 0 2px 14px rgba(0,0,0,0.04);
}

/* 작은 캡션 */
.snu-caption {
  color: rgba(0,0,0,0.6);
  font-size: 0.92rem;
}

/* 강조 배지 */
.snu-badge {
  display:inline-block;
  padding: 4px 10px;
  border-radius: 999px;
  border: 1px solid rgba(0,0,0,0.10);
  background: rgba(0,0,0,0.03);
  font-size: 0.85rem;
}
</style>
""", unsafe_allow_html=True)

st.title("🌕 SNU Lunar Lab - RGB Analyzer")

st.write("월식 사진을 업로드하면 붉은 정도를 분석합니다.")

uploaded_file = st.file_uploader("사진 업로드", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="업로드된 이미지", use_container_width=True)

    # numpy 변환
    img_array = np.array(image)

    # 중앙 20% 크롭
    h, w, _ = img_array.shape
    crop = img_array[int(h*0.4):int(h*0.6), int(w*0.4):int(w*0.6)]

    # 평균 RGB
    r = np.mean(crop[:,:,0])
    g = np.mean(crop[:,:,1])
    b = np.mean(crop[:,:,2])

    total = r + g + b
    redness = r / total if total != 0 else 0

    st.subheader("📊 분석 결과")
    st.write(f"R: {r:.1f}, G: {g:.1f}, B: {b:.1f}")
    st.write(f"붉음 지표 (R/(R+G+B)): {redness:.3f}")

    # 그래프
    fig, ax = plt.subplots()
    ax.bar(["R", "G", "B"], [r, g, b])
    st.pyplot(fig)

    # 해설
    if redness > 0.4:
        st.success("붉은색이 강하게 나타난 상태입니다 (개기월식에 가까움)")
    elif redness > 0.33:
        st.info("붉은빛이 점점 증가하는 단계입니다")
    else:

        st.warning("아직 붉은색이 약한 상태입니다")


