"""Streamlit dashboard starter. Run with: streamlit run src/api/dashboard.py"""
import streamlit as st

st.set_page_config(page_title='Resume Relevance', layout='wide')

st.title('Resume vs JD — Quick Demo')

jd = st.text_area('Job Description')
resume = st.text_area('Resume')

if st.button('Score'):
    st.write('Scoring not implemented in demo. Hook to backend / local scorer.')
