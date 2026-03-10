import streamlit as st
import json
from eligibility import check_eligibility, format_results_telugu, format_results_english

# Page config
st.set_page_config(
    page_title="Telugu Farming Assistant | తెలుగు వ్యవసాయ సహాయకుడు",
    page_icon="🌾",
    layout="centered"
)

# Custom CSS for rural-friendly UI (big fonts, green theme)
st.markdown("""
<style>
    .main { background-color: #f0f7e6; }
    .title { 
        font-size: 2rem; 
        color: #2d6a2d; 
        font-weight: bold; 
        text-align: center;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #4a7c4a;
        text-align: center;
    }
    .result-box {
        background-color: #ffffff;
        border-left: 5px solid #2d6a2d;
        padding: 20px;
        border-radius: 10px;
        font-size: 1.1rem;
        white-space: pre-wrap;
    }
    .scheme-card {
        background: white;
        border-radius: 12px;
        padding: 15px;
        margin: 10px 0;
        border: 2px solid #a8d5a2;
        box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="title">🌾 తెలుగు వ్యవసాయ సహాయకుడు</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Telugu Farming Assistant | Government Scheme Eligibility Checker</p>', unsafe_allow_html=True)
st.markdown("---")

# Language toggle
lang = st.radio("భాష ఎంచుకోండి / Choose Language:", ["తెలుగు (Telugu)", "English"], horizontal=True)
is_telugu = lang == "తెలుగు (Telugu)"

# Labels based on language
labels = {
    "name": "మీ పేరు / Your Name" if is_telugu else "Your Name",
    "land": "భూమి ఎకరాలు / Land in Acres" if is_telugu else "Land in Acres",
    "income": "వార్షిక ఆదాయం (₹) / Annual Income" if is_telugu else "Annual Income (₹)",
    "crop": "పంట రకం / Crop Type" if is_telugu else "Crop Type",
    "state": "రాష్ట్రం / State" if is_telugu else "State",
    "district": "జిల్లా / District" if is_telugu else "District",
    "button": "🔍 అర్హత తనిఖీ చేయండి / Check Eligibility" if is_telugu else "🔍 Check Eligibility",
    "result_title": "✅ మీకు అర్హత ఉన్న పథకాలు:" if is_telugu else "✅ Your Eligible Schemes:",
}

st.markdown("### 📝 మీ వివరాలు నమోదు చేయండి / Enter Your Details")

# Input form
col1, col2 = st.columns(2)

with col1:
    farmer_name = st.text_input(labels["name"], placeholder="రాజు / Raju")
    land_acres = st.number_input(labels["land"], min_value=0.1, max_value=500.0, value=2.0, step=0.5)
    state = st.selectbox(labels["state"], ["Andhra Pradesh", "Telangana"])

with col2:
    annual_income = st.number_input(labels["income"], min_value=0, max_value=2000000, value=80000, step=5000)
    crop_type = st.selectbox(labels["crop"], [
        "paddy / వరి",
        "cotton / పత్తి",
        "groundnut / వేరుశనగ",
        "maize / మొక్కజొన్న",
        "wheat / గోధుమ",
        "vegetables / కూరగాయలు",
        "fruits / పండ్లు"
    ])

# AP Districts
ap_districts = ["Vijayawada", "Guntur", "Visakhapatnam", "Tirupati", "Kakinada",
                 "Nellore", "Kurnool", "Rajahmundry", "West Godavari", "East Godavari",
                 "Krishna", "Prakasam", "Srikakulam", "Vizianagaram", "Chittoor"]
ts_districts = ["Hyderabad", "Warangal", "Nizamabad", "Karimnagar", "Khammam",
                "Nalgonda", "Medak", "Rangareddy", "Adilabad", "Mahabubnagar"]

district_list = ap_districts if state == "Andhra Pradesh" else ts_districts
district = st.selectbox(labels["district"], district_list)

st.markdown("---")

# Check eligibility button
if st.button(labels["button"], use_container_width=True):
    if farmer_name.strip() == "":
        farmer_name = "రైతు" if is_telugu else "Farmer"

    # Extract crop name (before /)
    crop_clean = crop_type.split("/")[0].strip()

    # Run eligibility check
    eligible_schemes = check_eligibility(
        land_acres=land_acres,
        annual_income=annual_income,
        crop_type=crop_clean,
        state=state
    )

    st.markdown(f"### {labels['result_title']}")

    if not eligible_schemes:
        st.warning("ఏ పథకాలకూ అర్హత లేదు. సమీప వ్యవసాయ కార్యాలయాన్ని సంప్రదించండి." if is_telugu
                   else "No eligible schemes found. Please visit your nearest agriculture office.")
    else:
        st.success(f"🎉 {len(eligible_schemes)} పథకాలు కనుగొనబడ్డాయి!" if is_telugu
                   else f"🎉 {len(eligible_schemes)} schemes found!")

        for scheme in eligible_schemes:
            with st.expander(f"✅ {scheme['telugu_name']} — {scheme['amount']}" if is_telugu
                             else f"✅ {scheme['name']} — {scheme['amount']}"):
                if is_telugu:
                    st.markdown(f"**వివరాలు:** {scheme['telugu_description']}")
                else:
                    st.markdown(f"**Details:** {scheme['description']}")
                st.markdown(f"**🌐 Apply at:** `{scheme['apply_at']}`")
                st.markdown(f"**💰 Benefit:** {scheme['amount']}")

        # Show full formatted result
        st.markdown("---")
        st.markdown("### 📋 పూర్తి వివరాలు / Full Details")
        if is_telugu:
            st.markdown(f'<div class="result-box">{format_results_telugu(eligible_schemes, farmer_name)}</div>',
                        unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="result-box">{format_results_english(eligible_schemes, farmer_name)}</div>',
                        unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align:center; color: gray; font-size: 0.9rem;'>
    🌾 Built for AP & Telangana Farmers | డేటా: india.gov.in, ap.gov.in, telangana.gov.in<br>
    Made with ❤️ by Manugula Sai Karthik
</div>
""", unsafe_allow_html=True)
