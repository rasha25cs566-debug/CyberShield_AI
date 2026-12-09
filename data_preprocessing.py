
import pandas as pd

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #0B1120;
        color: #E2E8F0;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    h1, h2, h3 {
        color: #38BDF8 !important;
    }

    p, label {
        color: #CBD5E1;
    }

    div[data-testid="stMetric"] {
        background-color: #1E293B;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    hr {
        border-color: #334155;
    }
</style>
""", unsafe_allow_html=True)


# Column names
columns = [
    'duration', 'protocol_type', 'service', 'flag',
    'src_bytes', 'dst_bytes', 'land', 'wrong_fragment',
    'urgent', 'hot', 'num_failed_logins', 'logged_in',
    'num_compromised', 'root_shell', 'su_attempted',
    'num_root', 'num_file_creations', 'num_shells',
    'num_access_files', 'num_outbound_cmds',
    'is_host_login', 'is_guest_login', 'count',
    'srv_count', 'serror_rate', 'srv_serror_rate',
    'rerror_rate', 'srv_rerror_rate', 'same_srv_rate',
    'diff_srv_rate', 'srv_diff_host_rate',
    'dst_host_count', 'dst_host_srv_count',
    'dst_host_same_srv_rate', 'dst_host_diff_srv_rate',
    'dst_host_same_src_port_rate',
    'dst_host_srv_diff_host_rate',
    'dst_host_serror_rate', 'dst_host_srv_serror_rate',
    'dst_host_rerror_rate', 'dst_host_srv_rerror_rate',
    'label', 'difficulty'
]

# Load dataset
data = pd.read_csv(
    "data/KDDTrain+.txt",
    names=columns
)
# Load testing dataset
test_data = pd.read_csv(
    "data/KDDTest+.txt",
    names=columns
)

print("\nTesting Dataset Shape:", test_data.shape)

# Dataset information
print("Dataset loaded successfully!")
print("Dataset Shape:", data.shape)

print("\nColumn Names:")
print(data.columns.tolist())

print("\nDataset Information:")
data.info()

print("\nMissing Values:")
print(data.isnull().sum().sum())

print("\nDuplicate Rows:")
print(data.duplicated().sum())
print("\nCategorical Columns:")
print(data.select_dtypes(include='str').columns.tolist())
print("\nComparing Categorical Columns:")

for col in ['protocol_type', 'service', 'flag']:

    print("\nColumn:", col)
    print("Training:", data[col].nunique())
    print("Testing:", test_data[col].nunique())

    unseen = set(test_data[col].unique()) - set(data[col].unique())

    print("Unseen values in Testing:", unseen)
    # Encoding categorical features

categorical_cols = [
    'protocol_type',
    'service',
    'flag'
]

train_encoded = pd.get_dummies(
    data,
    columns=categorical_cols,
    dtype=int
)

test_encoded = pd.get_dummies(
    test_data,
    columns=categorical_cols,
    dtype=int
)

# Make sure both datasets have the same columns
test_encoded = test_encoded.reindex(
    columns=train_encoded.columns,
    fill_value=0
)

print("\nAfter Encoding:")
print("Training Shape:", train_encoded.shape)
print("Testing Shape:", test_encoded.shape)
# Prepare target labels

y_train = data['label'].apply(
    lambda x: 0 if x == 'normal' else 1
)

y_test = test_data['label'].apply(
    lambda x: 0 if x == 'normal' else 1
)

# Prepare features

X_train = train_encoded.drop(
    columns=['label', 'difficulty']
)

X_test = test_encoded.drop(
    columns=['label', 'difficulty']
)

print("\nFinal Prepared Data:")
print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

print("\nTraining Labels:")
print(y_train.value_counts())

print("\nTesting Labels:")
print(y_test.value_counts())

print("\nFeatures Data Types:")
print(X_train.dtypes.value_counts())

print("\nMissing Values:")
print(X_train.isnull().sum().sum())

import os

# Create folder for prepared data
os.makedirs("prepared_data", exist_ok=True)

# Save prepared datasets

X_train.to_csv("prepared_data/X_train.csv", index=False)
X_test.to_csv("prepared_data/X_test.csv", index=False)

y_train.to_csv("prepared_data/y_train.csv", index=False)
y_test.to_csv("prepared_data/y_test.csv", index=False)

print("\nPrepared data saved successfully!")

# Verify saved files

print("\nChecking saved files:")

print(pd.read_csv("prepared_data/X_train.csv").shape)
print(pd.read_csv("prepared_data/X_test.csv").shape)

print(pd.read_csv("prepared_data/y_train.csv").shape)
print(pd.read_csv("prepared_data/y_test.csv").shape)

