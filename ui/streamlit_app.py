import streamlit as st
import requests

st.set_page_config(page_title="多 Agent 求职助手", layout="wide")

st.title("多 Agent 求职助手")
st.write("输入岗位 JD 和简历内容，自动完成岗位分析、简历分析、项目改写、面试题生成和最终总结。")

jd_text = st.text_area("岗位 JD", height=220)
resume_text = st.text_area("简历内容", height=320)

if st.button("开始分析"):
    if not jd_text.strip() or not resume_text.strip():
        st.warning("请先填写岗位 JD 和简历内容")
    else:
        with st.spinner("分析中，请稍等..."):
            response = requests.post(
                "http://127.0.0.1:8000/analyze",
                json={
                    "jd_text": jd_text,
                    "resume_text": resume_text
                },
                timeout=300
            )

            data = response.json()

        st.success("分析完成")

        with st.expander("岗位分析", expanded=True):
            st.write(data["jd_analysis"])

        with st.expander("简历分析", expanded=True):
            st.write(data["resume_analysis"])

        with st.expander("项目改写", expanded=True):
            st.write(data["rewrite_result"])

        with st.expander("面试题", expanded=False):
            st.write(data["interview_result"])

        with st.expander("最终总结", expanded=True):
            st.write(data["summary_result"])