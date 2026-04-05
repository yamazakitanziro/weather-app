import streamlit as st
import requests

st.title('날씨 정보 수집기')
city = st.text_input("도시 이름을 입력하세요 (영어로)")

if city:
    url = f"https://wttr.in/{city}?format=j1"
    response = requests.get(url).json()
    current = response['current_condition'][0]
    
    st.metric("기온", f"{current['temp_C']}°C")
    st.metric("습도", f"{current['humidity']}%")
    st.metric("날씨", current['weatherDesc'][0]['value'])
