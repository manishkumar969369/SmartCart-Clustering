import streamlit as st
import numpy as np
import pickle

# ------------------ LOAD FILES ------------------
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
pca = pickle.load(open("pca.pkl", "rb"))

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Customer Segmentation", layout="wide")

st.title("🛍️ Customer Segmentation App")
st.write("Enter customer details to predict cluster")

# ------------------ INPUT UI ------------------
col1, col2 = st.columns(2)

with col1:
    income = st.number_input("Income")
    recency = st.number_input("Recency")
    deals = st.number_input("NumDealsPurchases")
    web = st.number_input("NumWebPurchases")
    catalog = st.number_input("NumCatalogPurchases")
    store = st.number_input("NumStorePurchases")
    visits = st.number_input("NumWebVisitsMonth")
    complain = st.selectbox("Complain", [0, 1])
    response = st.selectbox("Response", [0, 1])

with col2:
    age = st.number_input("Age")
    tenure = st.number_input("Customer Tenure (days)")
    spending = st.number_input("Total Spending")
    children = st.number_input("Total Children")
    living_alone = st.selectbox("Living Alone", [0, 1])
    living_partner = st.selectbox("Living with Partner", [0, 1])
    edu_grad = st.selectbox("Graduate", [0, 1])
    edu_post = st.selectbox("PostGraduate", [0, 1])
    edu_under = st.selectbox("Undergraduate", [0, 1])

# ------------------ PREDICTION ------------------
if st.button("Predict Cluster"):

    try:
        # Input array (MUST match training order)
        data = np.array([[income, recency, deals, web, catalog, store,
                          visits, complain, response, age, tenure,
                          spending, children, living_alone, living_partner,
                          edu_grad, edu_post, edu_under]])

        # Step 1: Scaling
        data_scaled = scaler.transform(data)

        # Step 2: PCA transformation
        data_pca = pca.transform(data_scaled)

        # Step 3: Prediction
        cluster = model.predict(data_pca)

        st.success(f"🎯 Predicted Cluster: {cluster[0]}")

        # ------------------ INTERPRETATION ------------------
        if cluster[0] == 0:
            st.info("💰 High income, high spending customers")
        elif cluster[0] == 1:
            st.info("📉 Low income, low engagement customers")
        elif cluster[0] == 2:
            st.info("🛒 Frequent buyers with moderate spending")
        elif cluster[0] == 3:
            st.info("💤 New or inactive customers")

    except Exception as e:
        st.error(f"Error: {e}")

# ------------------ DEBUG (OPTIONAL) ------------------
# Uncomment if deployment issue
# import os
# st.write("Files in directory:", os.listdir())