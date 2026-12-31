# 🌊 FloodGuard India

### Intelligent Rainfall-Based Flood Monitoring & District-Level Risk Assessment System

**A Data Science Project | Data Science Project Competition – Dec'26**

FloodGuard India is a data-driven flood-risk assessment prototype that integrates historical rainfall observations, flood-event records, district-level geographical information and machine learning to support district-wise flood-risk analysis.

The platform combines rainfall analytics, historical flood impact visualisation, GIS mapping and a Random Forest Positive–Unlabelled (PU) learning model in an interactive Streamlit dashboard.

> **Important:** FloodGuard is a historical, relative flood-risk assessment prototype. It is not a real-time flood warning or emergency alert system.

---

## 🚀 Key Features

- **Interactive India Flood Map:** District-level geographical visualisation and relative risk ranking.
- **Rainfall Analytics:** Historical rainfall analysis with antecedent rainfall windows.
- **Machine Learning:** Random Forest model using Positive–Unlabelled learning.
- **Historical Flood Analysis:** Exploration of recorded flood events and their impacts.
- **Batch Risk Scoring:** Upload district-day rainfall features through CSV.
- **Data Visualisation:** Interactive charts, geographical insights and downloadable reports.

## 🖥️ Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming |
| Pandas & NumPy | Data processing |
| Xarray | NetCDF rainfall processing |
| Scikit-learn | Machine learning |
| GeoPandas | Geospatial processing |
| Plotly | Interactive visualisation |
| Streamlit | Web application |
| Joblib | Model storage and loading |

## 📊 Datasets Used

| Dataset | Purpose |
|---|---|
| IMD Rainfall Data (2015–2025) | Historical rainfall analysis |
| India Flood Inventory v3 | Historical flood-event records |
| District_FloodedArea.csv | District-level affected area |
| District_FloodImpact.csv | Historical flood impacts |
| DFSI.csv | District flood severity information |
| Local Government Directory (LGD) | Administrative district identification |
| District Boundary KMZ/GPKG | District-level GIS mapping |

### Data Processing

The project includes:

- Missing-value and data-quality inspection.
- District-name and LGD-code standardisation.
- Rainfall feature engineering.
- Historical flood-data integration.
- Geographical boundary matching.
- District-day modelling dataset preparation.

Refer to `reports/` for data-quality and evaluation documentation.

## 🤖 Machine Learning Methodology

**Algorithm:** Random Forest

**Learning approach:** Positive–Unlabelled (PU) Learning

### Input Features

- 1-day antecedent rainfall
- 3-day antecedent rainfall
- 7-day antecedent rainfall
- 14-day antecedent rainfall
- 30-day antecedent rainfall
- District state and seasonal information

### Temporal Evaluation

| Stage | Period |
|---|---|
| Training | 2015–2021 |
| Validation | 2022 |
| Holdout Testing | 2023 |

### Evaluation Findings

The latest notebook evaluation reported the following top-10% known-positive capture on the 2023 holdout dataset:

| Method | Known-positive capture |
|---|---:|
| FloodGuard ML model | 43.3% |
| 7-day rainfall baseline | 42.4% |
| State-and-month baseline | 49.7% |

The current notebook-trained model did not outperform the state-and-month baseline in this evaluation.

The model produces **relative risk-ranking scores**, not calibrated probabilities of flooding. Unlabelled observations must not be interpreted as confirmed flood-free records.

The website's saved `.joblib` model is a separate model artifact. Its results must be evaluated and reported separately from notebook retraining results.

## 🗺️ Geographical Coverage

The latest district-boundary review identified **331 matched district polygons out of 733 available boundary features**.

Unmatched districts may appear without risk scores. A missing score does not indicate zero flood risk.

Geographical matching and district-reference coverage remain areas for improvement.

## ⚙️ Installation and Local Execution

### Requirements

- Python 3.11 or 3.12
- Recommended RAM: 8 GB or more for notebook processing
- Windows, Linux or macOS

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/FloodGuard-India.git
cd FloodGuard-India
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Launch FloodGuard

```bash
streamlit run app.py
```

Open the application at:

`http://localhost:8501`

## 📁 Project Structure

```text
FloodGuard-India/
│
├── app.py
├── config.py
├── README.md
├── requirements.txt
├── requirements-notebook.txt
├── verify_model.py
│
├── data/
│   ├── rainfall/
│   ├── flood_inventory/
│   ├── boundaries/
│   └── reference/
│
├── models/
│   └── FloodGuard_PU_RandomForest_Model.joblib
│
├── notebooks/
│   └── FloodGuard_India_Rainfall_Analysis_FINAL.ipynb
│
├── reports/
│   ├── ML_Evaluation_Report.txt
│   ├── Data_Quality_Report.txt
│   └── Execution_Report.txt
│
└── tests/
```

Actual filenames and directory paths should match the files included in the repository.

## 📓 Running the Jupyter Notebook

Install notebook dependencies:

```bash
pip install -r requirements-notebook.txt
```

The notebook requires the following input datasets:

- Both original IMD `.nc` rainfall files.
- Four flood-related CSV datasets.
- LGD district reference CSV.
- District boundary KML/KMZ or GPKG.
- Historical LGD Parquet file for the relevant historical-code analysis.

Place the files in the paths specified in the notebook's configuration.

**Important:** The original NetCDF files are not bundled in this repository. The historical LGD Parquet file must also be supplied for the corresponding analysis sections.

The notebook was previously executed through cell 554 of 663. Restart and Run All on a system with at least 8 GB RAM is recommended.

## 📈 Current Project Status

| Component | Status |
|---|---|
| Rainfall data processing | Developed |
| Historical flood-data integration | Integrated |
| GIS district mapping | Available |
| Random Forest model | Trained |
| Temporal model evaluation | Completed |
| Streamlit dashboard | Developed |
| Notebook analysis | Available |
| Browser and mobile compatibility | Project testing |
| Deployment configuration | Available |

## 🔮 Future Scope

- Improve geographical matching across all districts.
- Improve ML performance against simple baseline methods.
- Integrate verified real-time rainfall feeds.
- Improve district-level data completeness.
- Enhance mobile and browser experience.
- Develop enhanced flood-risk decision-support capabilities.
- Expand deployment and accessibility.

## ⚠️ Limitations and Responsible Use

FloodGuard is a research prototype and must not be used as the sole basis for evacuation, rescue or emergency-management decisions.

Its predictions depend on historical observations, recorded event labels, geographical coverage and model limitations.

The application does not currently provide verified real-time flood warnings.

Additional data limitations include:

- Rainfall observations from February to December 2019 are missing.
- Some district boundary polygons do not have matched model records.
- Feature importance indicates model associations, not causation.
- Historical data ends in 2023 for the model evaluation and risk-ranking scope.

## 📚 Data Sources and Attribution

The project uses datasets from:

- India Meteorological Department (IMD).
- India Flood Inventory v3.
- Local Government Directory, Ministry of Panchayati Raj.
- Supplied district boundary and geographical reference data.

Please consult the original dataset documentation and licensing terms before redistributing source datasets.

## 👩‍💻 Author and Project Information

**Project:** FloodGuard India

**Competition:** Data Science Project Competition – Dec'26

**Developed by:** [Neha Tiwari]

**Institution:** [Imarticus Learning]


---

### Towards Smarter, Data-Driven Flood Risk Assessment for India 🌊
