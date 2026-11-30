
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import base64
from pathlib import Path
import streamlit.components.v1 as components

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Haven | Discover Your Dream Home",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "final_house_price_model.pkl"

# =========================================================
# LOAD MODEL
# =========================================================

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    bundle = load_model()
    model = bundle["model"]
    preprocessor = bundle["preprocessor"]
    model_name = bundle["model_name"]
except Exception as e:
    st.error(f"Could not load the trained model: {e}")
    st.stop()

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');

:root {
    --cream: #f5f1e9;
    --sage: #a6ad91;
    --dark: #263c32;
    --forest: #344c3d;
    --olive: #737c5b;
    --white: #fffdf8;
}

html {
    scroll-behavior: smooth;
}

.stApp {
    background: var(--cream);
    color: var(--dark);
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1450px;
    padding-top: 1rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--dark);
}

p, label, span, div {
    font-family: 'DM Sans', sans-serif;
}

.hero {
    position: relative;
    min-height: 540px;
    border-radius: 25px;
    overflow: hidden;
    display: flex;
    align-items: center;
    padding: 65px;
    background:
        linear-gradient(90deg,
        rgba(20,35,27,.83),
        rgba(20,35,27,.25)),
        url('https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=2000&q=85');
    background-size: cover;
    background-position: center;
    margin-top: 22px;
    animation: fadeIn 1.2s ease;
}

.hero-content {
    max-width: 650px;
    color: white;
}

.hero-kicker {
    text-transform: uppercase;
    letter-spacing: 4px;
    font-size: 12px;
    font-weight: 600;
    color: #dce2c9;
    margin-bottom: 22px;
}

.hero h1 {
    color: white !important;
    font-size: clamp(42px, 6vw, 76px);
    line-height: 1.08;
    margin-bottom: 20px;
}

.hero p {
    color: #f0eee6;
    font-size: 16px;
    line-height: 1.8;
    max-width: 510px;
}

.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 38px;
    margin-top: 60px;
    margin-bottom: 8px;
}

.section-subtitle {
    color: #747a6d;
    margin-bottom: 25px;
}

.photo-card {
    border-radius: 18px;
    overflow: hidden;
    background: var(--white);
    box-shadow: 0 5px 20px rgba(30,45,35,.07);
    margin-bottom: 20px;
    transition: transform .3s ease, box-shadow .3s ease;
}

.photo-card:hover {
    transform: translateY(-7px);
    box-shadow: 0 14px 30px rgba(30,45,35,.13);
}

.photo-card img {
    width: 100%;
    height: 245px;
    object-fit: cover;
    display: block;
}

.photo-caption {
    padding: 16px 18px;
}

.photo-caption h3 {
    font-size: 20px;
    margin: 0 0 5px;
}

.photo-caption p {
    font-size: 12px;
    color: #7b806f;
    margin: 0;
}

.stat-card {
    background: #e8e9dc;
    border-radius: 18px;
    padding: 25px;
    min-height: 130px;
}

.stat-number {
    font-family: 'Playfair Display', serif;
    font-size: 30px;
    color: var(--forest);
    font-weight: 600;
}

.stat-label {
    font-size: 12px;
    letter-spacing: 1px;
    color: #727a69;
    text-transform: uppercase;
}

.stButton > button {
    background: var(--forest);
    color: white;
    border: none;
    border-radius: 30px;
    padding: 13px 25px;
    font-weight: 600;
    transition: all .25s ease;
}

.stButton > button:hover {
    background: var(--olive);
    color: white;
    transform: translateY(-2px);
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    background: #fffdf8;
    border-radius: 10px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #fffdf8;
    border: 1px solid #e6e4d9;
    border-radius: 18px;
    padding: 18px;
}

div[data-testid="stFileUploader"] {
    background: #e9eadf;
    border: 1px dashed #8b9579;
    border-radius: 14px;
    padding: 15px;
}

hr {
    border-color: #dedfd3;
}

.footer {
    text-align: center;
    padding: 35px 10px;
    color: #777d70;
    font-size: 12px;
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(15px);}
    to {opacity: 1; transform: translateY(0);}
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# OPENING DOOR ANIMATION
# =========================================================

if "intro_seen" not in st.session_state:
    st.session_state.intro_seen = False

if not st.session_state.intro_seen:

    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
    * {box-sizing:border-box;}
    body {
        margin:0;
        background:#263c32;
        overflow:hidden;
        font-family:Georgia,serif;
    }
    .scene {
        height:550px;
        width:100%;
        position:relative;
        display:flex;
        perspective:1600px;
        overflow:hidden;
        background:
        radial-gradient(ellipse at center, #71816c, #263c32 75%);
    }
    .welcome {
        position:absolute;
        z-index:1;
        top:40%;
        width:100%;
        text-align:center;
        color:#f5f1e9;
    }
    .welcome h1 {
        font-size:clamp(32px,6vw,65px);
        font-weight:normal;
        margin:0;
        letter-spacing:3px;
    }
    .welcome p {
        letter-spacing:5px;
        text-transform:uppercase;
        font:11px Arial;
        margin-top:18px;
        color:#e2e3d5;
    }
    .door {
        position:absolute;
        top:0;
        width:50%;
        height:100%;
        background:
        linear-gradient(90deg, #182a22, #435d49 48%, #25392d);
        border:8px solid #17271f;
        box-shadow:inset 0 0 25px #17271f;
        z-index:3;
        transition:transform 2.5s cubic-bezier(.7,0,.2,1);
        transform-style:preserve-3d;
    }
    .left {
        left:0;
        transform-origin:left;
    }
    .right {
        right:0;
        transform-origin:right;
    }
    .panel {
        position:absolute;
        inset:8%;
        border:2px solid #9a9b77;
        box-shadow:inset 0 0 15px #17271f;
    }
    .panel:after {
        content:"";
        position:absolute;
        inset:8%;
        border:1px solid #899176;
    }
    .handle {
        position:absolute;
        top:50%;
        width:13px;
        height:55px;
        background:linear-gradient(90deg,#c5a86b,#f1dda1,#927447);
        border-radius:10px;
    }
    .left .handle {right:12px;}
    .right .handle {left:12px;}
    .open .left {transform:rotateY(-105deg);}
    .open .right {transform:rotateY(105deg);}
    .hint {
        position:absolute;
        bottom:22px;
        z-index:4;
        width:100%;
        text-align:center;
        color:#eee8d7;
        font:10px Arial;
        letter-spacing:4px;
    }
    </style>
    </head>
    <body>
    <div class="scene" id="scene">
      <div class="welcome">
        <h1>Welcome to Haven</h1>
        <p>A place to find your next beginning</p>
      </div>
      <div class="door left">
        <div class="panel"></div><div class="handle"></div>
      </div>
      <div class="door right">
        <div class="panel"></div><div class="handle"></div>
      </div>
      <div class="hint">YOUR HOME JOURNEY BEGINS HERE</div>
    </div>
    <script>
    setTimeout(() => {
        document.getElementById("scene").classList.add("open");
    }, 900);
    </script>
    </body>
    </html>
    """, height=550, scrolling=False)

    st.session_state.intro_seen = True

# =========================================================
# NAVIGATION
# =========================================================

st.markdown("""
<div style="display:flex;justify-content:space-between;
align-items:center;padding:10px 5px;">
<div style="font-family:Georgia;font-size:30px;color:#344c3d;">
HAVEN<span style="color:#929b79;">.</span>
</div>
<div style="font-size:12px;letter-spacing:2px;color:#64715e;">
A HOME DISCOVERY EXPERIENCE
</div>
</div>
""", unsafe_allow_html=True)

nav = st.radio(
    "Navigation",
    ["Home", "Explore", "Predict", "About"],
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown("---")

# =========================================================
# HOME PAGE
# =========================================================

if nav == "Home":

    st.markdown("""
    <div class="hero">
      <div class="hero-content">
        <div class="hero-kicker">Find a place to call yours</div>
        <h1>Every home tells a story.</h1>
        <p>
        Discover beautiful spaces, explore the details that make a house
        special, and uncover an estimated value with our machine learning
        experience.
        </p>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Spaces to fall in love with</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">A little inspiration for your next beginning.</div>',
                unsafe_allow_html=True)

    photos = [
        ("Modern Sanctuary",
         "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=900"),
        ("Warm Minimalism",
         "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=900"),
        ("Quiet Luxury",
         "https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?w=900"),
        ("The Green Escape",
         "https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?w=900"),
        ("Open Living",
         "https://images.unsplash.com/photo-1600607687644-c7171b42498f?w=900"),
        ("A New Perspective",
         "https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?w=900")
    ]

    cols = st.columns(3)

    for i, (name, url) in enumerate(photos):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="photo-card">
            <img src="{url}">
            <div class="photo-caption">
            <h3>{name}</h3>
            <p>HOME INSPIRATION · HAVEN COLLECTION</p>
            </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">A smarter way to explore homes</div>',
                unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="stat-card">
        <div class="stat-number">01</div>
        <div class="stat-label">Explore home features</div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="stat-card">
        <div class="stat-number">02</div>
        <div class="stat-label">Enter property details</div>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="stat-card">
        <div class="stat-number">03</div>
        <div class="stat-label">Discover estimated value</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="footer">
    HAVEN · A MACHINE LEARNING HOUSE PRICE ESTIMATION PROJECT<br><br>
    Built with curiosity, data and a vision for better home discovery.
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# EXPLORE PAGE
# =========================================================

elif nav == "Explore":

    st.markdown('<div class="section-title">Explore the details</div>',
                unsafe_allow_html=True)

    st.write(
        "A home's value is influenced by its location, size, condition, "
        "quality and many other features."
    )

    feature_groups = {
        "Location": [
            "Neighborhood", "MS Zoning", "Lot Area", "Lot Shape",
            "Land Contour", "Lot Config"
        ],
        "Building": [
            "House Style", "Bldg Type", "Year Built", "Overall Qual",
            "Overall Cond", "House Age"
        ],
        "Interior": [
            "Gr Liv Area", "Bedroom AbvGr", "Full Bath",
            "Kitchen Qual", "TotRms AbvGrd"
        ],
        "Garage and outdoor": [
            "Garage Cars", "Garage Area", "Wood Deck SF",
            "Open Porch SF", "Total Porch Area"
        ]
    }

    for group, features in feature_groups.items():
        with st.expander(group):
            st.write(", ".join(features))

    st.info(
        "The model uses the Ames Housing dataset, containing historical "
        "house sales from Ames, Iowa, USA (2006–2010)."
    )

# =========================================================
# PREDICTION PAGE
# =========================================================

elif nav == "Predict":

    st.markdown("<div class='section-title'>Discover your home's value</div>",
                unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Enter property details to receive an estimated sale price.</div>',
        unsafe_allow_html=True
    )

    st.warning(
        "This model was trained on historical Ames, Iowa house sales "
        "from 2006–2010. Results are educational estimates in USD, "
        "not current market valuations."
    )

    st.subheader("Choose your prediction method")

    mode = st.radio(
        "Prediction type",
        ["Individual property", "Upload CSV"],
        horizontal=True
    )

    # -----------------------------------------------------
    # INDIVIDUAL PROPERTY
    # -----------------------------------------------------

    if mode == "Individual property":

        st.write("Enter the property details below.")

        defaults = {
            "MS SubClass": "20",
            "MS Zoning": "RL",
            "Lot Frontage": 70.0,
            "Lot Area": 10000,
            "Street": "Pave",
            "Alley": "None",
            "Lot Shape": "Reg",
            "Land Contour": "Lvl",
            "Utilities": "AllPub",
            "Lot Config": "Inside",
            "Land Slope": "Gtl",
            "Neighborhood": "NAmes",
            "Condition 1": "Norm",
            "Condition 2": "Norm",
            "Bldg Type": "1Fam",
            "House Style": "1Story",
            "Overall Qual": 6,
            "Overall Cond": 5,
            "Year Built": 2000,
            "Year Remod/Add": 2000,
            "Roof Style": "Gable",
            "Roof Matl": "CompShg",
            "Exterior 1st": "VinylSd",
            "Exterior 2nd": "VinylSd",
            "Mas Vnr Type": "None",
            "Mas Vnr Area": 0,
            "Exter Qual": "TA",
            "Exter Cond": "TA",
            "Foundation": "PConc",
            "Bsmt Qual": "TA",
            "Bsmt Cond": "TA",
            "Bsmt Exposure": "No",
            "BsmtFin Type 1": "Unf",
            "BsmtFin SF 1": 0,
            "BsmtFin Type 2": "Unf",
            "BsmtFin SF 2": 0,
            "Bsmt Unf SF": 1000,
            "Total Bsmt SF": 1000,
            "Heating": "GasA",
            "Heating QC": "Ex",
            "Central Air": "Y",
            "Electrical": "SBrkr",
            "1st Flr SF": 1000,
            "2nd Flr SF": 0,
            "Low Qual Fin SF": 0,
            "Gr Liv Area": 1500,
            "Bsmt Full Bath": 0,
            "Bsmt Half Bath": 0,
            "Full Bath": 2,
            "Half Bath": 0,
            "Bedroom AbvGr": 3,
            "Kitchen AbvGr": 1,
            "Kitchen Qual": "TA",
            "TotRms AbvGrd": 6,
            "Functional": "Typ",
            "Fireplaces": 0,
            "Fireplace Qu": "None",
            "Garage Type": "Attchd",
            "Garage Yr Blt": 2000,
            "Garage Finish": "Unf",
            "Garage Cars": 2,
            "Garage Area": 400,
            "Garage Qual": "TA",
            "Garage Cond": "TA",
            "Paved Drive": "Y",
            "Wood Deck SF": 0,
            "Open Porch SF": 30,
            "Enclosed Porch": 0,
            "3Ssn Porch": 0,
            "Screen Porch": 0,
            "Pool Area": 0,
            "Pool QC": "None",
            "Fence": "None",
            "Misc Feature": "None",
            "Misc Val": 0,
            "Mo Sold": 6,
            "Yr Sold": 2010,
            "Sale Type": "WD",
            "Sale Condition": "Normal"
        }

        numeric_fields = [
            "Lot Frontage", "Lot Area", "Overall Qual", "Overall Cond",
            "Year Built", "Year Remod/Add", "Mas Vnr Area",
            "BsmtFin SF 1", "BsmtFin SF 2", "Bsmt Unf SF",
            "Total Bsmt SF", "1st Flr SF", "2nd Flr SF",
            "Low Qual Fin SF", "Gr Liv Area", "Bsmt Full Bath",
            "Bsmt Half Bath", "Full Bath", "Half Bath",
            "Bedroom AbvGr", "Kitchen AbvGr", "TotRms AbvGrd",
            "Fireplaces", "Garage Yr Blt", "Garage Cars",
            "Garage Area", "Wood Deck SF", "Open Porch SF",
            "Enclosed Porch", "3Ssn Porch", "Screen Porch",
            "Pool Area", "Misc Val", "Mo Sold", "Yr Sold"
        ]

        categorical_fields = [
            col for col in preprocessor.feature_names_in_
            if col not in numeric_fields
            and col not in [
                "House Age", "Years Since Remodel",
                "Total Bathrooms", "Total Porch Area",
                "Total Finished Bsmt"
            ]
        ]

        with st.form("house_prediction_form"):

            input_data = {}

            st.markdown("### Location and property")

            cols = st.columns(3)

            for i, field in enumerate([
                "Neighborhood", "MS Zoning", "MS SubClass",
                "Lot Area", "Lot Frontage", "Lot Shape",
                "Overall Qual", "Overall Cond", "House Style"
            ]):
                with cols[i % 3]:
                    if field in numeric_fields:
                        input_data[field] = st.number_input(
                            field,
                            value=float(defaults[field]),
                            step=1.0
                        )
                    else:
                        input_data[field] = st.text_input(
                            field,
                            value=str(defaults[field])
                        )

            st.markdown("### Building and interior")

            cols = st.columns(3)

            for i, field in enumerate([
                "Year Built", "Year Remod/Add", "Gr Liv Area",
                "1st Flr SF", "2nd Flr SF", "Bedroom AbvGr",
                "Full Bath", "Half Bath", "Kitchen Qual",
                "TotRms AbvGrd"
            ]):
                with cols[i % 3]:
                    if field in numeric_fields:
                        input_data[field] = st.number_input(
                            field,
                            value=float(defaults[field]),
                            step=1.0
                        )
                    else:
                        input_data[field] = st.text_input(
                            field,
                            value=str(defaults[field])
                        )

            st.markdown("### Basement and garage")

            cols = st.columns(3)

            for i, field in enumerate([
                "Total Bsmt SF", "BsmtFin SF 1", "Bsmt Unf SF",
                "Garage Cars", "Garage Area", "Garage Yr Blt"
            ]):
                with cols[i % 3]:
                    input_data[field] = st.number_input(
                        field,
                        value=float(defaults[field]),
                        step=1.0
                    )

            with st.expander("Additional property details"):
                remaining = [
                    c for c in preprocessor.feature_names_in_
                    if c not in input_data
                    and c not in [
                        "House Age", "Years Since Remodel",
                        "Total Bathrooms", "Total Porch Area",
                        "Total Finished Bsmt"
                    ]
                ]

                cols = st.columns(3)

                for i, field in enumerate(remaining):
                    with cols[i % 3]:
                        if field in numeric_fields:
                            input_data[field] = st.number_input(
                                field,
                                value=float(defaults[field]),
                                step=1.0
                            )
                        else:
                            input_data[field] = st.text_input(
                                field,
                                value=str(defaults.get(field, "None"))
                            )

            submitted = st.form_submit_button(
                "Estimate house price",
                use_container_width=True
            )

        if submitted:

            row = pd.DataFrame([input_data])

            row["MS SubClass"] = row["MS SubClass"].astype(str)

            row["House Age"] = (
                row["Yr Sold"] - row["Year Built"]
            ).clip(lower=0)

            row["Years Since Remodel"] = (
                row["Yr Sold"] - row["Year Remod/Add"]
            ).clip(lower=0)

            row["Total Bathrooms"] = (
                row["Full Bath"]
                + 0.5 * row["Half Bath"]
                + row["Bsmt Full Bath"]
                + 0.5 * row["Bsmt Half Bath"]
            )

            row["Total Porch Area"] = (
                row["Open Porch SF"]
                + row["Enclosed Porch"]
                + row["3Ssn Porch"]
                + row["Screen Porch"]
            )

            row["Total Finished Bsmt"] = (
                row["BsmtFin SF 1"] + row["BsmtFin SF 2"]
            )

            expected = list(preprocessor.feature_names_in_)
            row = row[expected]

            try:
                transformed = preprocessor.transform(row)
                prediction = model.predict(transformed)[0]

                st.success("Your estimate is ready!")

                st.markdown(f"""
                <div style="background:#e5e9db;padding:35px;
                border-radius:20px;text-align:center;margin-top:20px;">
                <div style="font-size:13px;letter-spacing:3px;
                color:#65715c;">ESTIMATED SALE PRICE</div>
                <div style="font-family:Georgia;font-size:48px;
                color:#344c3d;margin:15px;">${prediction:,.0f}</div>
                <div style="font-size:12px;color:#727a69;">
                Linear Regression · Ames Housing dataset
                </div>
                </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"Prediction failed: {e}")

    # -----------------------------------------------------
    # CSV BATCH PREDICTION
    # -----------------------------------------------------

    else:

        st.write(
            "Upload a CSV containing the original Ames Housing input "
            "columns. The application will calculate the engineered "
            "features automatically."
        )

        uploaded = st.file_uploader(
            "Upload your house dataset",
            type=["csv"]
        )

        if uploaded is not None:

            try:
                data = pd.read_csv(uploaded)

                st.write("Uploaded dataset preview")
                st.dataframe(data.head(), use_container_width=True)

                if st.button("Predict all house prices"):

                    data["MS SubClass"] = data["MS SubClass"].astype(str)

                    data["House Age"] = (
                        data["Yr Sold"] - data["Year Built"]
                    ).clip(lower=0)

                    data["Years Since Remodel"] = (
                        data["Yr Sold"] - data["Year Remod/Add"]
                    ).clip(lower=0)

                    data["Total Bathrooms"] = (
                        data["Full Bath"]
                        + 0.5 * data["Half Bath"]
                        + data["Bsmt Full Bath"]
                        + 0.5 * data["Bsmt Half Bath"]
                    )

                    data["Total Porch Area"] = (
                        data["Open Porch SF"]
                        + data["Enclosed Porch"]
                        + data["3Ssn Porch"]
                        + data["Screen Porch"]
                    )

                    data["Total Finished Bsmt"] = (
                        data["BsmtFin SF 1"] + data["BsmtFin SF 2"]
                    )

                    expected = list(preprocessor.feature_names_in_)

                    missing = [c for c in expected if c not in data.columns]

                    if missing:
                        st.error(
                            "Your CSV is missing required columns: "
                            + ", ".join(missing)
                        )
                    else:
                        transformed = preprocessor.transform(data[expected])
                        predictions = model.predict(transformed)

                        result = data.copy()
                        result["Predicted Sale Price (USD)"] = predictions

                        st.success(
                            f"Successfully predicted {len(result)} houses!"
                        )

                        st.dataframe(
                            result,
                            use_container_width=True
                        )

                        csv = result.to_csv(index=False).encode("utf-8")

                        st.download_button(
                            "Download predictions",
                            data=csv,
                            file_name="haven_house_predictions.csv",
                            mime="text/csv"
                        )

            except Exception as e:
                st.error(f"Unable to process CSV: {e}")

# =========================================================
# ABOUT PAGE
# =========================================================

elif nav == "About":

    st.markdown('<div class="section-title">Behind the experience</div>',
                unsafe_allow_html=True)

    st.write("""
    Haven is a machine learning based house price estimation project.

    It uses the Ames Housing dataset, which contains historical residential
    property sales from Ames, Iowa, USA, between 2006 and 2010.

    The project explores data preprocessing, feature engineering,
    regression model comparison, model evaluation and deployment.
    """)

    st.subheader("Model information")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="stat-card">
        <div class="stat-number">2,930</div>
        <div class="stat-label">Dataset records</div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="stat-card">
        <div class="stat-number">84</div>
        <div class="stat-label">Original input features</div>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="stat-card">
        <div class="stat-number">5</div>
        <div class="stat-label">Engineered features</div>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("Selected model")
    st.write(model_name)

    st.write("""
    The final Linear Regression model achieved an R² score of 0.8639
    on the held-out test split during the project's evaluation.

    This is an educational prototype. Its historical data should not
    be used as a representation of current real estate market prices.
    """)

    st.markdown("""
    <div class="footer">
    HAVEN · HOUSE PRICE ESTIMATION · MACHINE LEARNING
    </div>
    """, unsafe_allow_html=True)
