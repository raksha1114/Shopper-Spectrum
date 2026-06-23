# 🛒 Shopper Spectrum: Customer Segmentation and Product Recommendation in E-Commerce

## 📌 Overview

Shopper Spectrum is an end-to-end Machine Learning project that combines **Customer Segmentation** and **Product Recommendation** for an e-commerce business.

The project analyzes customer transaction data to:

- Segment customers using RFM Analysis and K-Means Clustering.
- Recommend similar products using Item-Based Collaborative Filtering.
- Generate actionable business insights for marketing and customer retention.
- Deploy the solution through an interactive Streamlit web application.

---

## 🎯 Problem Statement

The e-commerce industry generates massive amounts of transaction data daily. Extracting meaningful insights from this data can help businesses understand customer behavior, improve customer engagement, and increase sales.

This project focuses on:

1. **Customer Segmentation**
   - Identify customer groups based on purchasing behavior.

2. **Product Recommendation**
   - Recommend products based on customer purchase history.

---

## 🚀 Business Use Cases

- Customer Segmentation for Targeted Marketing
- Personalized Product Recommendations
- Customer Retention Programs
- Inventory Optimization
- Cross-Selling and Upselling
- Revenue Growth Strategies

---

## 📊 Dataset Information

The dataset contains transaction records from an online retail business.

| Feature | Description |
|----------|-------------|
| InvoiceNo | Transaction Number |
| StockCode | Product Code |
| Description | Product Name |
| Quantity | Quantity Purchased |
| InvoiceDate | Transaction Date & Time |
| UnitPrice | Price Per Unit |
| CustomerID | Unique Customer ID |
| Country | Customer Location |
| TotalAmount | Total Transaction Value |

---

## 🔄 Project Workflow

### 1. Data Collection & Understanding
- Dataset Exploration
- Data Type Analysis
- Missing Value Detection
- Duplicate Record Analysis

### 2. Data Preprocessing
- Removed Missing Customer IDs
- Removed Cancelled Transactions
- Removed Invalid Quantities and Prices
- Created TotalAmount Feature

### 3. Exploratory Data Analysis (EDA)

Performed the following analyses:

- Transaction Volume by Country
- Revenue by Country
- Top Selling Products
- Top Revenue Generating Products
- Purchase Trends Over Time
- Daily Sales Trends
- Hourly Purchase Trends
- Monetary Distribution Per Transaction
- Boxplot for Outlier Detection
- Customer Spending Distribution

### 4. RFM Analysis

Customer behavior was analyzed using:

- **Recency (R)** – Days since last purchase
- **Frequency (F)** – Number of purchases
- **Monetary (M)** – Total spending

### 5. Customer Segmentation

#### Feature Engineering
- RFM Calculation
- Log Transformation
- Feature Scaling

#### Clustering Technique
- K-Means Clustering
- Elbow Method
- Silhouette Score Evaluation

#### Customer Segments

| Segment | Description |
|----------|-------------|
| High-Value | Frequent and high-spending customers |
| Regular | Consistent purchasers |
| Occasional | Infrequent buyers |
| At-Risk | Customers with low recent activity |

---

## 🛍️ Product Recommendation System

### Approach Used

**Item-Based Collaborative Filtering**

### Methodology

1. Created a Customer-Product Matrix.
2. Converted purchase history into binary values.
3. Computed product similarity using Cosine Similarity.
4. Returned Top 5 similar products.

### Example Recommendation

**Input Product**

```text
WHITE HANGING HEART T-LIGHT HOLDER
```

**Recommended Products**

```text
RED HANGING HEART T-LIGHT HOLDER
CANDLEHOLDER PINK HANGING HEART
HEART OF WICKER LARGE
HEART OF WICKER SMALL
WOODEN PICTURE FRAME WHITE FINISH
```

---

## 📈 Model Evaluation

### Customer Segmentation
- Elbow Method
- Silhouette Score
- Cluster Profiling

### Recommendation System
- Cosine Similarity Analysis
- Product Similarity Matrix

---

## 💻 Streamlit Application

### 🎯 Product Recommendation Module

Features:
- Product Selection
- Top 5 Similar Product Recommendations
- Similarity Scores

### 👥 Customer Segmentation Module

Inputs:
- Recency
- Frequency
- Monetary

Outputs:
- High-Value Customer
- Regular Customer
- Occasional Customer
- At-Risk Customer

---

## 📁 Project Structure

```text
Shopper_Spectrum/
│
├── app.py
├── Shopper_Spectrum.ipynb
│
├── cluster_model.pkl
├── scaler.pkl
├── cluster_mapping.pkl
├── product_similarity.pkl
├── product_list.pkl
│
├── requirements.txt
├── README.md
│
└── screenshots/
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Shopper-Spectrum.git
```

### Navigate to Project Directory

```bash
cd Shopper-Spectrum
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit App

```bash
streamlit run app.py
```

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Streamlit
- Pickle

---

## 📌 Key Insights

- The United Kingdom generated the highest transaction volume and revenue.
- Customer spending behavior was highly skewed.
- Four meaningful customer segments were identified.
- High-Value customers contributed significantly to overall revenue.
- The recommendation system effectively identified related products based on purchase history.

---

## 🔮 Future Enhancements

- Hybrid Recommendation Systems
- Customer Churn Prediction
- Customer Lifetime Value Prediction
- Deep Learning-Based Recommendations
- Real-Time Recommendation Engine
- Cloud Deployment

---

## 👨‍💻 Author

**Raksha H M**

AI & Machine Learning Enthusiast

- GitHub: https://github.com/raksha1114

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.
