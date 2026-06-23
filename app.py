# ==========================================================
# SHOPPER SPECTRUM
# Customer Segmentation and Product Recommendation System
# ==========================================================

# ==========================================================
# IMPORT LIBRARIES
# ==========================================================

import streamlit as st
import pandas as pd
import numpy as np
import pickle

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛒",
    layout="wide"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:40px;
    font-weight:bold;
    color:#1f77b4;
}

.sub-title{
    text-align:center;
    font-size:18px;
    color:gray;
}

.segment-card{
    padding:20px;
    border-radius:10px;
    text-align:center;
    font-size:22px;
    font-weight:bold;
    color:white;
}

.high{
    background-color:#28a745;
}

.regular{
    background-color:#007bff;
}

.occasional{
    background-color:#fd7e14;
}

.risk{
    background-color:#dc3545;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# TITLE
# ==========================================================

st.markdown(
    "<div class='main-title'>🛒 Shopper Spectrum</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-title'>Customer Segmentation & Product Recommendation System</div>",
    unsafe_allow_html=True
)

st.markdown("---")

# ==========================================================
# LOAD SAVED MODELS
# ==========================================================

@st.cache_resource
def load_models():

    with open("cluster_model.pkl", "rb") as file:
        cluster_model = pickle.load(file)

    with open("scaler.pkl", "rb") as file:
        scaler = pickle.load(file)

    with open("cluster_mapping.pkl", "rb") as file:
        cluster_mapping = pickle.load(file)

    with open("product_similarity.pkl", "rb") as file:
        product_similarity_df = pickle.load(file)

    with open("product_list.pkl", "rb") as file:
        product_list = pickle.load(file)

    return (
        cluster_model,
        scaler,
        cluster_mapping,
        product_similarity_df,
        product_list
    )

(
    cluster_model,
    scaler,
    cluster_mapping,
    product_similarity_df,
    product_list
) = load_models()

# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.title("📌 Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "🎯 Product Recommendation",
        "👥 Customer Segmentation"
    ]
)

# ==========================================================
# PRODUCT RECOMMENDATION FUNCTION
# ==========================================================

def recommend_products(product_name, top_n=5):

    if product_name not in product_similarity_df.columns:
        return None

    similarity_scores = product_similarity_df[
        product_name
    ]

    similarity_scores = similarity_scores.sort_values(
        ascending=False
    )

    similarity_scores = similarity_scores.iloc[
        1:top_n+1
    ]

    recommendations = pd.DataFrame({

        "Recommended Product":
        similarity_scores.index,

        "Similarity Score":
        similarity_scores.values.round(4)

    })

    return recommendations

# ==========================================================
# CUSTOMER SEGMENT PREDICTION FUNCTION
# ==========================================================

def predict_segment(
    recency,
    frequency,
    monetary
):

    input_data = pd.DataFrame({

        "Recency":[recency],

        "Frequency":[frequency],

        "Monetary":[monetary]

    })

    # Apply same transformation used during training

    input_data = np.log1p(input_data)

    # Scaling

    scaled_data = scaler.transform(
        input_data
    )

    # Predict Cluster

    cluster = cluster_model.predict(
        scaled_data
    )[0]

    segment = cluster_mapping.get(
        cluster,
        "Unknown"
    )

    return segment

# ==========================================================
# PRODUCT RECOMMENDATION PAGE
# ==========================================================

if page == "🎯 Product Recommendation":

    st.header("🎯 Product Recommendation System")

    st.write(
        "Select a product and get the top 5 similar products based on customer purchase history."
    )

    selected_product = st.selectbox(
        "Choose Product",
        sorted(product_list)
    )

    if st.button("🔍 Get Recommendations"):

        recommendations = recommend_products(
            selected_product
        )

        if recommendations is not None:

            st.success(
                f"Top 5 Recommendations for: {selected_product}"
            )

            st.dataframe(
                recommendations,
                use_container_width=True
            )

            st.markdown("### Recommended Products")

            for _, row in recommendations.iterrows():

                st.info(
                    f"📦 {row['Recommended Product']}  | Similarity Score: {row['Similarity Score']}"
                )

# ==========================================================
# CUSTOMER SEGMENTATION PAGE
# ==========================================================

elif page == "👥 Customer Segmentation":

    st.header("👥 Customer Segmentation")

    st.write(
        "Enter Recency, Frequency and Monetary values to identify customer segment."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        recency = st.number_input(
            "Recency (Days)",
            min_value=0,
            value=10
        )

    with col2:

        frequency = st.number_input(
            "Frequency",
            min_value=1,
            value=5
        )

    with col3:

        monetary = st.number_input(
            "Monetary",
            min_value=0.0,
            value=1000.0
        )

    if st.button("📊 Predict Segment"):

        segment = predict_segment(
            recency,
            frequency,
            monetary
        )

        st.markdown("---")

        if segment == "High-Value":

            st.markdown(
                """
                <div class="segment-card high">
                🌟 HIGH VALUE CUSTOMER
                </div>
                """,
                unsafe_allow_html=True
            )

            st.success(
                "These customers purchase frequently, spend significantly, and are highly valuable to the business."
            )

        elif segment == "Regular":

            st.markdown(
                """
                <div class="segment-card regular">
                👍 REGULAR CUSTOMER
                </div>
                """,
                unsafe_allow_html=True
            )

            st.success(
                "These customers purchase consistently and contribute steady revenue."
            )

        elif segment == "Occasional":

            st.markdown(
                """
                <div class="segment-card occasional">
                🛍 OCCASIONAL CUSTOMER
                </div>
                """,
                unsafe_allow_html=True
            )

            st.warning(
                "These customers purchase infrequently and may respond well to promotional campaigns."
            )

        elif segment == "At-Risk":

            st.markdown(
                """
                <div class="segment-card risk">
                ⚠️ AT-RISK CUSTOMER
                </div>
                """,
                unsafe_allow_html=True
            )

            st.error(
                "These customers have not purchased recently and require retention strategies."
            )

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.caption(
    "Shopper Spectrum | Customer Segmentation & Product Recommendation System"
)