"""홈쇼핑 분석 대시보드 — Streamlit 껍데기.

화면과 숫자는 Vercel에 배포된 정적 사이트를 그대로 띄운다.
이 앱은 계산하지 않는다. 숫자를 바꾸려면 원래 프로젝트에서
파이프라인 → 검증 → publish 후 사이트 저장소를 push한다.
"""
import streamlit as st
import streamlit.components.v1 as components

BASE = "https://my-analytics-marketing-site.vercel.app/"

PAGES = {
    "판단 · 제안": [
        ("주간 리뷰", "review.html"),
        ("목표 페이스", "forecast.html"),
        ("일정과 영향", "events.html"),
        ("이슈와 대응안", "plan.html"),
        ("승인한 제안", "proposal/index.html"),
    ],
    "분석": [
        ("개요", "index.html"),
        ("변화 판정", "change.html"),
        ("기여도 분석", "segments.html"),
        ("실험 현황", "experiments.html"),
    ],
    "데이터": [
        ("데이터 품질", "quality.html"),
        ("추이", "trends.html"),
        ("지표 정의 · 계보", "definitions.html"),
    ],
}

st.set_page_config(page_title="홈쇼핑 분석 대시보드", page_icon="📺", layout="wide")

with st.sidebar:
    st.title("홈쇼핑 분석 대시보드")
    group = st.radio("묶음", list(PAGES), horizontal=False)
    labels = [label for label, _ in PAGES[group]]
    label = st.radio("화면", labels)
    path = dict(PAGES[group])[label]
    height = st.slider("화면 높이(px)", 800, 4000, 1800, step=100)
    st.divider()
    st.caption(
        "화면과 숫자는 원래 대시보드와 같습니다. "
        "AI 제안 받기 단추는 이 PC의 Claude Code가 필요해 여기서는 동작하지 않고, "
        "승인해서 고정한 제안만 볼 수 있습니다."
    )

url = BASE + path
st.markdown(f"**{label}** · [새 창에서 열기]({url})")
components.iframe(url, height=height, scrolling=True)
