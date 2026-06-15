import streamlit as st

st.title("ZTBL MCO Risk Tool")

land = st.number_input("Land Size")
repay = st.selectbox("Repayment", ["good","average","bad"])
crop = st.selectbox("Crop", ["wheat","rice","cotton"])
weather = st.selectbox("Weather", ["low","medium","high"])
yield_ = st.selectbox("Yield", ["stable","medium","unstable"])

def risk():
    land_score = 1 if land > 10 else 3 if land >= 5 else 5
    repay_score = 1 if repay == "good" else 3 if repay == "average" else 5
    crop_score = 2 if crop in ["wheat","rice"] else 3
    weather_score = 1 if weather == "low" else 3 if weather == "medium" else 5
    yield_score = 1 if yield_ == "stable" else 3 if yield_ == "medium" else 5
    return (land_score + repay_score + crop_score + weather_score + yield_score) / 5

if st.button("Check Risk"):
    score = risk()
    st.write("Risk Score:", score)

    if score <= 2.5:
        st.success("LOW RISK")
    elif score <= 3.5:
        st.warning("MEDIUM RISK")
    else:
        st.error("HIGH RISK")