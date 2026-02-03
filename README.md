# Multi-Object Tracking on MOT17

This project presents a comparative study of multi-object tracking approaches on the MOT17 benchmark.

## Models Included
- Naive nearest-neighbor tracker (baseline)
- Kalman Filter + Hungarian matching (classical ML)
- DeepSORT (deep learning–based tracker)

## Interactive Demo
The deployed application allows users to:
- Select a tracking model
- Visualize tracking outputs on the same video sequence
- Compare identity consistency and robustness

## Dataset
- MOT17
- Sequence: MOT17-02-FRCNN

## Deployment
The application is deployed using Streamlit on Hugging Face Spaces and serves precomputed inference outputs for stability and reproducibility.

## Notes
- No training is performed in the deployed app
- All inference was performed offline
