CYBERSHIELD AI
Data Preparation

Project Goal
The goal of this project is to detect cyber attacks and distinguish normal network traffic from attack traffic using Machine Learning.

Prepared Data
The prepared_data folder contains four CSV files:

X_train.csv: Training features (125,973 rows and 122 columns).

X_test.csv: Testing features (22,544 rows and 122 columns).

y_train.csv: Training target labels.

y_test.csv: Testing target labels.

Target Labels

0 = Normal Traffic

1 = Attack Traffic

Data Preparation Steps

Loaded the NSL-KDD training and testing datasets.

Checked missing values and duplicate rows.

Converted categorical features using One-Hot Encoding.

Aligned training and testing feature columns.

Prepared X and y for Machine Learning.

Load Prepared Data Using Python

import pandas as pd

X_train = pd.read_csv("prepared_data/X_train.csv")
X_test = pd.read_csv("prepared_data/X_test.csv")

y_train = pd.read_csv("prepared_data/y_train.csv").squeeze()
y_test = pd.read_csv("prepared_data/y_test.csv").squeeze()

The prepared data is ready for Machine Learning model training and evaluation.