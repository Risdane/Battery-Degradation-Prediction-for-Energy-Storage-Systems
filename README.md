
# Battery Degradation Prediction for Energy Storage Systems

## 📌 Project Overview
This project implements a **battery degradation prediction pipeline** to analyze and predict **lithium-ion battery aging behavior** using real experimental data from NASA.

The objective is to estimate **capacity fade**, **State of Health (SOH)**, and **Remaining Useful Life (RUL)** for batteries used in **electric vehicles, renewable energy storage systems, and grid-scale energy storage**.  
The methodology reflects **industry-grade battery analytics and predictive maintenance practices** commonly used in Battery Management Systems (BMS).

Each battery is treated as an **independent energy storage system**, enabling clear interpretation of degradation trends and realistic deployment scenarios.

---

## 📊 Results & Outputs

This section summarizes the key results of the project using saved plots and metrics generated from the analysis notebooks.  
All outputs are stored in the `results/` directory for easy review and reproducibility.

---

### 🔹 Exploratory Data Analysis

Saved plots:
- `results/plots/capacity_degradation_B0005.png`
- `results/plots/capacity_degradation_B0006.png`
- `results/plots/capacity_degradation_B0007.png`
- `results/plots/capacity_degradation_B0018.png`
- `results/plots/capacity_degradation_comparison.png`

These plots highlight:
- Progressive capacity fade over charge–discharge cycles  
- Non-linear lithium-ion aging behavior  
- Battery-to-battery variability in degradation rates  
- Clear identification of **End-of-Life (EOL)** at ~70% capacity  

---

### 🔹 Battery Capacity Degradation Prediction

![Actual vs Predicted Capacity](results/plots/actual_vs_predicted_capacity.png)

Saved metrics:
- `results/metrics/capacity_prediction_metrics.csv`

Key observations:
- Machine learning models accurately track long-term capacity degradation  
- Random Forest significantly outperforms a linear baseline  
- Predictions remain stable even during late-life battery cycles  

Metrics reported:
- Mean Absolute Error (MAE)  
- Root Mean Square Error (RMSE)  
- R² Score  

---

### 🔹 State of Health (SOH) Estimation

![Actual vs Predicted Battery State of Health](results/plots/soh_prediction_comparison.png)

Saved plot:
- `results/plots/soh_prediction_comparison.png`

SOH estimation results demonstrate:
- Reliable normalization of battery health across different batteries  
- Practical applicability for battery health monitoring and lifecycle planning  

SOH is a critical metric directly used in **Battery Management Systems (BMS)**.

---

### 🔹 Feature Importance & Interpretation

Saved plot:
- `results/plots/feature_importance.png`

Feature importance analysis indicates:
- Cycle count as the dominant degradation driver  
- Strong influence of impedance parameters (Re, Rct)  
- Secondary impact of temperature and discharge duration  

These findings align with known **electrochemical degradation mechanisms** in lithium-ion batteries.

---

## 🛠 Tools & Technologies
- Python  
- pandas, NumPy, SciPy  
- scikit-learn (Regression Models)  
- Battery degradation & time-series analysis  
- Data visualization (Matplotlib, Seaborn)  
- Jupyter Notebook  

---

## ▶️ How to Run
1. Place raw NASA battery `.mat` files inside `data/raw/`
2. Run notebooks in order:
   - `01_data_exploration.ipynb`
   - `02_feature_engineering.ipynb`
   - `03_model_training.ipynb`
3. Processed datasets will be saved in `data/processed/`
4. Generated plots and metrics will be saved automatically in `results/`

---

## 📂 Project Structure
```
Battery-Degradation-Prediction/
├── data/
│   ├── raw/
│   │   ├── B0005.mat
│   │   ├── B0006.mat
│   │   ├── B0007.mat
│   │   └── B0018.mat
│   └── processed/
│       └── battery_degradation_dataset.csv
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_engineering.ipynb
│   └── 03_model_training.ipynb
├── results/
│   ├── plots/
│   └── metrics/
├── src/
├── README.md
└── LICENSE
```

---

## 📌 Author
Akash Das
