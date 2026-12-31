# FloodGuard India
Historical district-level relative flood-risk ranking. Not a live warning system.

## Run
1. Extract the ZIP and open a terminal in `FloodGuard_India/`.
2. Use Python 3.11 or 3.12: `python -m venv .venv`, activate it, then `pip install -r requirements.txt`
3. `streamlit run app.py`

## Data
Boundaries and the four flood CSVs are included. The app uses the prepared Parquet rainfall file.

## Notebook
`pip install -r requirements-notebook.txt`. Put these beside the notebook (or in `data/`): both .nc files, the four flood CSVs,
the LGD district CSV, the district KML or KMZ, and the LGD history Parquet. Then Restart & Run All.
Use a computer with at least 8 GB RAM (a 4 GB machine ran out of memory). Set `MANUAL_PATHS` in the first cell if a file is elsewhere.

## ML model
Use the ML page for one district or CSV batch upload (download the template there). Scores are ranks, not probabilities.
Label = known flood within the next 7 days. Read `reports/ML_Evaluation_Report.txt`: a state-month average beats the model on 2023.
Re-check: `python verify_model.py FloodGuard_ML_Development_Dataset.csv FloodGuard_2023_Holdout_Risk_Scores.csv`

## Troubleshooting
- Model load errors: install exactly scikit-learn 1.7.2.
- Grey or empty map: choose the correct LGD district code column.
- Missing data file message: check the folder and file name above.

## Deploy (Streamlit Community Cloud)
Push this folder to GitHub (all files are under 100 MB), then on share.streamlit.io choose New app, the repo and `app.py`,
and select Python 3.12. Only load the .joblib from a source you trust. Check you may publish the datasets.
