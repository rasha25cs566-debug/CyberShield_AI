
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="wide"
)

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

# Load prepared data
y_train = pd.read_csv("prepared_data/y_train.csv")

# Count normal and attack traffic
normal_count = (y_train.iloc[:, 0] == 0).sum()
attack_count = (y_train.iloc[:, 0] == 1).sum()

total_count = len(y_train)




# Main Title
st.title("🛡️ CyberShield AI")

st.subheader("AI-Based Cybersecurity System")

st.write(
    "An intelligent system for detecting cyber attacks "
    "and distinguishing normal network traffic from malicious traffic."
)

st.divider()

# Sidebar Navigation
st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Choose a Page:",
    [
        "Home",
        "Dataset Upload",
        "Data Analysis",
        "Attack Detection",
        "Model Performance"
    ]
)


# Home Page
if page == "Home":

    st.header("Welcome to CyberShield AI")

    st.write(
        "CyberShield AI uses Machine Learning "
        "to detect suspicious network activities."
    )

    st.info("Protecting Networks Through Artificial Intelligence")

    st.subheader("System Overview")

    st.write(
        "CyberShield AI analyzes network traffic "
        "and uses Machine Learning to identify "
        "normal activities and potential cyber attacks."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Training Records", "125,973")

    with col2:
        st.metric("Testing Records", "22,544")

    with col3:
        st.metric("Input Features", "122")

    st.subheader("How It Works")

    st.write("1. Upload prepared network traffic data.")
    st.write("2. Analyze network traffic patterns.")
    st.write("3. Detect potential cyber attacks.")
    st.write("4. Evaluate Machine Learning performance.")


# Dataset Upload Page
elif page == "Dataset Upload":

    st.header("Dataset Upload")
    st.write("Upload your network traffic CSV file.")

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.success("Dataset uploaded successfully!")

            st.divider()
            st.subheader("File Information")

            file_size = uploaded_file.size / (1024 * 1024)

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("File Size", f"{file_size:.2f} MB")

            with col2:
                st.metric("Total Rows", f"{df.shape[0]:,}")

            with col3:
                st.metric("Total Columns", f"{df.shape[1]}")

            st.divider()

            st.subheader("Column Names")
            st.write(df.columns.tolist())

            st.divider()

            st.subheader("Dataset Preview")
            st.dataframe(df.head(), use_container_width=True)

        except Exception as e:
            st.error(f"Error reading CSV file: {e}")




# Data Analysis Page
elif page == "Data Analysis":

    st.header("Data Analysis")

    st.write("Explore and analyze network traffic data.")

    st.subheader("Network Traffic Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Records", f"{total_count:,}")

    with col2:
        st.metric("Normal Traffic", f"{normal_count:,}")

    with col3:
        st.metric("Attack Traffic", f"{attack_count:,}")

    st.divider()

    # Normal vs Attack
    st.subheader("Normal Traffic vs Attack Traffic")

    chart_data = pd.DataFrame({
        "Traffic Type": ["Normal", "Attack"],
        "Records": [normal_count, attack_count]
    })

    st.bar_chart(
        chart_data,
        x="Traffic Type",
        y="Records",
        color="#38BDF8"
    )
    st.subheader("Traffic Percentages")

    normal_percentage = (normal_count / total_count) * 100
    attack_percentage = (attack_count / total_count) * 100

    st.write(f"Normal Traffic: {normal_percentage:.2f}%")
    st.write(f"Attack Traffic: {attack_percentage:.2f}%")
    percentage_data = pd.DataFrame({
        "Traffic Type": ["Normal", "Attack"],
        "Percentage": [normal_percentage, attack_percentage]
    })

    st.bar_chart(
        percentage_data,
        x="Traffic Type",
        y="Percentage"
    )
    # Read Original Dataset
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

    raw_data = pd.read_csv(
        "data/KDDTrain+.txt",
        names=columns
    )
    st.subheader("Dataset Information")

    st.write("Dataset Shape:", raw_data.shape)

    st.write("Column Names:")
    st.write(raw_data.columns.tolist())

    st.write("First 5 Rows:")
    st.dataframe(raw_data.head())

    # Protocol Distribution
    st.divider()
    st.subheader("Protocol Distribution")

    protocol_counts = raw_data["protocol_type"].value_counts()

    st.bar_chart(protocol_counts)

    # Attack Types Distribution
    st.divider()
    st.subheader("Attack Types Distribution")

    attack_data = raw_data[raw_data["label"] != "normal"]

    attack_counts = attack_data["label"].value_counts()

    st.bar_chart(attack_counts)


# Attack Detection Page
elif page == "Attack Detection":

    st.header("Attack Detection")

    st.write("Upload a prepared CSV file to detect network attacks.")

    uploaded_file = st.file_uploader(
        "Upload Network Traffic CSV",
        type=["csv"]
    )

    if uploaded_file is not None:

        from predictor import validate_and_load_csv, predict_threats

        df, message = validate_and_load_csv(uploaded_file)

        if df is None:
            st.error(message)

        else:
            st.success("CSV file uploaded successfully!")

            results, summary = predict_threats(df)

            if results is None:
                st.error(summary)

            else:
                st.subheader("Detection Results")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Total Records", summary["total"])

                with col2:
                    st.metric("Normal Traffic", summary["normal"])

                with col3:
                    st.metric("Detected Attacks", summary["attacks"])

                st.subheader("Prediction Details")

                st.dataframe(results)

                st.download_button(
                    "Download Results",
                    results.to_csv(index=False),
                    "detection_results.csv",
                    "text/csv"
                )



# Model Performance Page
elif page == "Model Performance":

    st.header("Model Performance")

    import os
    import pandas as pd
    from predictor import load_model
    from sklearn.metrics import (
        accuracy_score,
        precision_score,
        recall_score,
        f1_score,
        confusion_matrix
    )

    st.write("Evaluate the trained AI model using test data.")

    base_dir = os.path.dirname(os.path.abspath(__file__))

    X_test = pd.read_csv(
        os.path.join(base_dir, "prepared_data", "X_test.csv")
    )

    y_test = pd.read_csv(
        os.path.join(base_dir, "prepared_data", "y_test.csv")
    ).iloc[:, 0].to_numpy().ravel()

    model = load_model()

    predictions = model.predict(X_test)

    # Evaluation Metrics
    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test, predictions,
        average="weighted",
        zero_division=0
    )

    recall = recall_score(
        y_test, predictions,
        average="weighted",
        zero_division=0
    )

    f1 = f1_score(
        y_test, predictions,
        average="weighted",
        zero_division=0
    )

    st.subheader("Evaluation Metrics")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Accuracy", f"{accuracy * 100:.2f}%")
        st.metric("Precision", f"{precision * 100:.2f}%")

    with col2:
        st.metric("Recall", f"{recall * 100:.2f}%")
        st.metric("F1-Score", f"{f1 * 100:.2f}%")

    # Confusion Matrix
    st.subheader("Confusion Matrix")

    cm = confusion_matrix(y_test, predictions, labels=[0, 1])

    cm_df = pd.DataFrame(
        cm,
        index=["Actual Normal", "Actual Attack"],
        columns=["Predicted Normal", "Predicted Attack"]
    )

    st.dataframe(cm_df)

    # Confusion Matrix Heatmap
    st.subheader("Confusion Matrix Heatmap")

    fig, ax = plt.subplots(figsize=(7, 5))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Normal", "Attack"],
        yticklabels=["Normal", "Attack"],
        ax=ax
    )

    ax.set_xlabel("Predicted Label")
    ax.set_ylabel("Actual Label")
    ax.set_title("Confusion Matrix")

    st.pyplot(fig)
    plt.close(fig)

    # Models Comparison
    st.subheader("Machine Learning Models Comparison")

    comparison_data = pd.DataFrame({
        "Model": [
            "Random Forest",
            "Decision Tree",
            "Logistic Regression"
        ],
        "Accuracy (%)": [76.50, 78.53, 74.36],
        "Precision (%)": [83.15, 83.97, 79.57],
        "Recall (%)": [76.50, 78.53, 74.36],
        "F1-Score (%)": [76.14, 78.33, 74.10]
    })

    st.dataframe(
        comparison_data,
        use_container_width=True,
        hide_index=True
    )

    st.success("Best Model: Decision Tree")
