# 🛍️ Customer Segmentation using Unsupervised Learning

## 📌 Project Overview

This project focuses on segmenting customers based on their purchasing behavior and demographic features using **unsupervised learning techniques**.
It helps businesses understand different customer groups and make data-driven decisions.

---

## 🚀 Features

* Data Preprocessing (handling missing values, encoding, scaling)
* Exploratory Data Analysis (EDA)
* Feature Engineering
* KMeans Clustering
* Agglomerative Clustering
* Elbow Method & Silhouette Score for optimal cluster selection
* PCA (Principal Component Analysis) for dimensionality reduction
* Interactive Web App using Streamlit

---

## 🧠 Machine Learning Pipeline

Raw Data → Data Cleaning → Feature Engineering → Scaling → PCA → Clustering (KMeans)

---

## 📊 Dataset Features

* Income
* Recency
* NumDealsPurchases
* NumWebPurchases
* NumCatalogPurchases
* NumStorePurchases
* NumWebVisitsMonth
* Complain
* Response
* Age
* Customer_tenure_days
* Total_spending
* Total_Children
* Living_With_Alone
* Living_With_Partner
* Education_Graduate
* Education_PostGraduate
* Education_Undergraduate

---

## 🛠️ Tech Stack

* Python 🐍
* Pandas, NumPy
* Scikit-learn
* Matplotlib, Seaborn
* Streamlit

---

## 📂 Project Structure

```
SmartCartClusteringSystem/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── pca.pkl
├── requirements.txt
├── README.md
```

---

## ▶️ How to Run Locally

1. Clone the repository:

```
git clone https://github.com/manishkumar969369/Bike-Rent.git
```

2. Navigate to the project folder:

```
cd SmartCartClusteringSystem
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Run the app:

```
streamlit run app.py
```

---

## 🌐 Deployment

This project is deployed using **Streamlit Cloud**.

---

## 📈 Output

The application:

* Takes customer input data
* Applies scaling and PCA transformation
* Predicts the customer cluster
* Provides insights about customer behavior

---

## 💡 Key Insights

* Identifies high-value customers
* Detects low-engagement users
* Helps in targeted marketing strategies
* Improves business decision-making

---

## 👨‍💻 Author

**Manish Kumar**
B.Tech CSE | Machine Learning Enthusiast

---

## ⭐ Acknowledgment

This project is part of my learning journey in Machine Learning and Unsupervised Learning.

---
