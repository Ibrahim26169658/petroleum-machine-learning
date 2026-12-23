# PETROLEUM MACHINE LEARNING — USER MANUAL

Version 1.0.0

## 1. Introduction
This manual explains how to install, understand, operate, and test the Petroleum Machine Learning project.

## 2. Project Purpose
The project demonstrates three machine learning applications in petroleum engineering: oil production prediction, drilling failure classification, and well performance clustering.

## 3. System Requirements
- Python 3.8 or newer is the intended minimum, subject to dependency compatibility.
- pip package installer.
- Internet connection for initial installation.
- Sufficient memory to load the datasets and saved models.

## 4. Project Installation
Clone the repository:
```bash
git clone https://github.com/Ibrahim26169658/petroleum-machine-learning.git
cd petroleum-machine-learning
```

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## 5. Project Folder Structure
The project contains data, saved models, reports, source code, tests, and documentation. See the README project structure for the complete file listing.

## 6. Dataset Overview
The project uses 500 synthetic petroleum engineering records. The data is intended for educational demonstration, not as real field measurements.

## 7. Dataset Features
| Feature | Meaning |
|---|---|
| Well_Depth | Well depth |
| Reservoir_Pressure | Reservoir pressure |
| Permeability | Formation permeability |
| Porosity | Formation porosity |
| Water_Cut | Water cut |
| Mud_Weight | Drilling mud weight |
| RPM | Rotary speed |
| WOB | Weight on bit |
| Oil_Rate | Oil production rate |
| Drilling_Failure | Binary failure target |

## 8. Raw and Processed Data
`data/raw/petroleum_data.csv` contains the raw dataset. `data/processed/petroleum_data_cleaned.csv` contains the cleaned dataset. `data/processed/petroleum_data_with_clusters.csv` contains the dataset with cluster assignments.

Important: nine negative oil-rate values in the raw data were replaced with the median in the cleaned dataset. The original preprocessing code is not included. This operation is not currently reproducible from the repository.

## 9. Oil Production Prediction
The oil production model uses a RandomForestRegressor with 100 trees and a maximum depth of 10. It predicts Oil_Rate using eight engineering input features.

## 10. Drilling Failure Classification
The drilling failure model uses a RandomForestClassifier with 100 trees, a maximum depth of 8, and balanced class weights. It predicts the binary Drilling_Failure target.

## 11. Well Performance Clustering
The clustering component uses K-Means with three clusters. StandardScaler transforms Oil_Rate and Water_Cut before clustering.

## 12. Model Input Requirements
The oil production and drilling failure models require these eight columns in this order:
```text
Well_Depth
Reservoir_Pressure
Permeability
Porosity
Water_Cut
Mud_Weight
RPM
WOB
```

The clustering model requires Oil_Rate and Water_Cut. Supply numeric values, with the correct column names and order. Do not include target columns among prediction inputs.

## 13. Running the Main Application
From the repository root, run:
```bash
python main.py
```
The current main.py loads the cleaned dataset and displays dataset information and sample rows. It does not automatically train or evaluate the models.

## 14. Using Saved Model Functions
The functions in `src/models.py` are:
- `predict_oil_production(model_path, input_data)`
- `predict_drilling_failure(model_path, input_data)`
- `cluster_wells(model_path, scaler_path, input_data)`

Example usage:
```python
import pandas as pd
from src.models import predict_oil_production

sample = pd.DataFrame([
    [2436.35, 324.54, 45.18, 0.194, 27.24, 1.55, 140.72, 12.16]
], columns=[
    'Well_Depth', 'Reservoir_Pressure', 'Permeability', 'Porosity',
    'Water_Cut', 'Mud_Weight', 'RPM', 'WOB'
])

prediction = predict_oil_production(
    'models/oil_production_model.pkl', sample
)
print(prediction)
```

This example uses a sample input and demonstrates inference only. It does not establish prediction accuracy.

## 15. Model Evaluation
The evaluation module provides regression metrics (MAE, RMSE, R-squared) and classification metrics (accuracy, confusion matrix, and classification report). Evaluation must use data that was not used for training when measuring generalization.

## 16. Running Automated Tests
Run the test suite from the repository root:
```bash
python -m pytest -v
```
The audited repository currently contains three tests, all of which passed in the recorded verification run.

## 17. Reports and Visualizations
The project report is stored at `reports/project_report.json`. Three PNG figures are stored in `reports/reports/figures/`: oil prediction, drilling failure confusion matrix, and well performance clustering.

## 18. Troubleshooting
- File not found: confirm that the current working directory is the repository root.
- Missing package: install dependencies using `python -m pip install -r requirements.txt`.
- Feature mismatch: check input column names, number of columns, order, and numeric data types.
- Model loading error: check the model file path and installed library compatibility.
- Prediction error: confirm that the input contains the expected eight features or the two clustering features.

## 19. Limitations and Safety
- The dataset is synthetic.
- The original preprocessing and model-training scripts are absent.
- Historical reported metrics have not been independently reproduced.
- Full-dataset scores are in-sample results, not independent test results.
- The existing tests provide limited coverage.
- Pickle model files should only be loaded from trusted sources.
- This project is not certified petroleum engineering software and must not be used as the sole basis for field, drilling, production, or safety decisions.

## 20. Verification and Support
The audited status includes 500 dataset records, four saved model artifacts successfully loaded, successful inference checks, three valid PNG figures, a valid JSON report, and three passing automated tests.

Independent model evaluation, reproducible preprocessing, and reproducible model training remain pending.

## Document Information
Project: Petroleum Machine Learning
Version: 1.0.0
Institution: Bayero University Kano (BUK)
Department: Petroleum Engineering

**ENERGY FIRST. INNOVATION BEYOND.**
