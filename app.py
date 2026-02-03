import streamlit as st

st.set_page_config(
    page_title="Multi-Object Tracking on MOT17",
    layout="wide"
)

st.title("Multi-Object Tracking on MOT17")
st.caption("Comparison of Naive, Classical, and Deep Learning Trackers")

model = st.selectbox(
    "Select Tracking Model",
    ["naive", "kalman", "deepsort"]
)

st.video(f"videos/{model}_tracking.mp4")

st.markdown("""
## Model Overview

**Naive Tracker**
- Nearest-neighbor association
- No motion model
- Baseline reference

**Kalman + Hungarian**
- Motion-based classical tracking
- Online state estimation
- Improved ID stability

**DeepSORT**
- Deep appearance embeddings
- Motion + learned association
- Best identity consistency
""")

st.markdown("""
## Dataset
- MOT17 (pedestrian tracking benchmark)
- Sequence: MOT17-02-FRCNN
""")
