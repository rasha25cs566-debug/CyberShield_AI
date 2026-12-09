import pandas as pd

# Column names of NSL-KDD dataset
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
    'diff_srv_rate', 'srv_diff_host_rate', 'dst_host_count',
    'dst_host_srv_count', 'dst_host_same_srv_rate',
    'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
    'dst_host_srv_diff_host_rate', 'dst_host_serror_rate',
    'dst_host_srv_serror_rate', 'dst_host_rerror_rate',
    'dst_host_srv_rerror_rate', 'label', 'difficulty'
]

# Read training data
data = pd.read_csv(
    'data/KDDTrain+.txt',
    names=columns
)

# Display dataset information
print("First 5 rows:")
print(data.head())

print("\nDataset Shape:")
print(data.shape)

print("\nColumn Names:")
print(data.columns.tolist())
# Count each type of network traffic
print("\nTraffic Labels Distribution:")
print(data['label'].value_counts())
# Plot traffic labels distribution
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

data['label'].value_counts().plot(kind='bar')

plt.title('Network Traffic Distribution')
plt.xlabel('Traffic Type')
plt.ylabel('Number of Records')

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig('traffic_distribution.png')

plt.show()

# Binary Traffic Classification

data['traffic_type'] = data['label'].apply(
    lambda x: 'Normal' if x == 'normal' else 'Attack'
)

traffic_counts = data['traffic_type'].value_counts()

print("\nNormal vs Attack:")
print(traffic_counts)


print("\nTraffic Percentages:")
print(data['traffic_type'].value_counts(normalize=True) * 100)
print("END OF PROGRAM")
