import streamlit as st
import pandas as pd
from optimizer import generate_priority_schedules

st.title("Traffic-Aware Traffic Light Optimizer")
st.write("Upload traffic CSV to generate priority-based traffic light schedules (3 min for heavier side, 1 min for lighter side).")

uploaded_file = st.file_uploader("Upload traffic CSV", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Uploaded Traffic Data:")
    st.dataframe(df)

    if st.button("Generate Priority Schedules"):
        temp_path = "data/temp_traffic.csv"
        df.to_csv(temp_path, index=False)

        schedules = generate_priority_schedules(data_path=temp_path,
                                                start_time="08:00",
                                                n_intervals=6)

        st.write("Priority-Based Traffic Light Schedules:")
        st.json(schedules)
