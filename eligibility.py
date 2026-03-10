import json

# Load schemes database
def load_schemes():
    with open("schemes.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["schemes"]

# Main eligibility checker function
def check_eligibility(land_acres, annual_income, crop_type, state, category="all"):
    """
    Check which government schemes a farmer is eligible for.
    
    Parameters:
        land_acres   : float  - How many acres of land the farmer has
        annual_income: int    - Annual income in rupees
        crop_type    : str    - Type of crop (paddy, wheat, cotton, etc.)
        state        : str    - State (Andhra Pradesh / Telangana)
        category     : str    - Social category (SC/ST/BC/OC)
    
    Returns:
        list of eligible schemes
    """
    schemes = load_schemes()
    eligible = []

    for scheme in schemes:
        e = scheme["eligibility"]

        # Check land size
        if not (e["min_land_acres"] <= land_acres <= e["max_land_acres"]):
            continue

        # Check income
        if annual_income > e["max_income"]:
            continue

        # Check state
        if e["states"] != ["all"] and state not in e["states"]:
            continue

        # Check crop type
        if e["crops"] != ["all"] and crop_type.lower() not in e["crops"]:
            continue

        # If all checks pass, farmer is eligible
        eligible.append(scheme)

    return eligible


# Format results in Telugu for display/voice
def format_results_telugu(eligible_schemes, farmer_name="రైతు"):
    if not eligible_schemes:
        return f"{farmer_name} గారికి ప్రస్తుత వివరాల ఆధారంగా ఏ పథకాలకూ అర్హత లేదు. దయచేసి సమీప వ్యవసాయ కార్యాలయాన్ని సంప్రదించండి."

    result = f"🌾 {farmer_name} గారికి అర్హత ఉన్న పథకాలు:\n\n"
    for i, scheme in enumerate(eligible_schemes, 1):
        result += f"{i}. {scheme['telugu_name']} ({scheme['name']})\n"
        result += f"   💰 సహాయం: {scheme['amount']}\n"
        result += f"   📋 వివరాలు: {scheme['telugu_description']}\n"
        result += f"   🌐 దరఖాస్తు చేయండి: {scheme['apply_at']}\n\n"

    result += f"మొత్తం {len(eligible_schemes)} పథకాలకు అర్హత ఉంది. వెంటనే దరఖాస్తు చేయండి!"
    return result


# Format results in English for display
def format_results_english(eligible_schemes, farmer_name="Farmer"):
    if not eligible_schemes:
        return f"{farmer_name} is not eligible for any schemes based on current details. Please visit your nearest agriculture office."

    result = f"🌾 Eligible Schemes for {farmer_name}:\n\n"
    for i, scheme in enumerate(eligible_schemes, 1):
        result += f"{i}. {scheme['name']}\n"
        result += f"   💰 Benefit: {scheme['amount']}\n"
        result += f"   📋 Details: {scheme['description']}\n"
        result += f"   🌐 Apply at: {scheme['apply_at']}\n\n"

    result += f"Total {len(eligible_schemes)} schemes found. Apply immediately!"
    return result


# -----------------------------------------------
# TEST THE SYSTEM — Run this file to test
# -----------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("🌾 TELUGU FARMING ASSISTANT - Scheme Eligibility Checker")
    print("=" * 60)

    # Test Case 1: AP farmer with 2 acres, paddy, low income
    print("\n📋 Test Case 1: AP Farmer")
    print("Land: 2 acres | Income: ₹80,000 | Crop: Paddy | State: Andhra Pradesh")
    eligible = check_eligibility(
        land_acres=2,
        annual_income=80000,
        crop_type="paddy",
        state="Andhra Pradesh"
    )
    print(format_results_english(eligible, "Raju"))
    print("-" * 60)
    print(format_results_telugu(eligible, "రాజు"))

    print("\n" + "=" * 60)

    # Test Case 2: Telangana farmer with 5 acres, cotton
    print("\n📋 Test Case 2: Telangana Farmer")
    print("Land: 5 acres | Income: ₹1,50,000 | Crop: Cotton | State: Telangana")
    eligible2 = check_eligibility(
        land_acres=5,
        annual_income=150000,
        crop_type="cotton",
        state="Telangana"
    )
    print(format_results_english(eligible2, "Suresh"))

    print("\n" + "=" * 60)

    # Test Case 3: High income farmer (should get fewer schemes)
    print("\n📋 Test Case 3: High Income Farmer")
    print("Land: 3 acres | Income: ₹5,00,000 | Crop: Wheat | State: Andhra Pradesh")
    eligible3 = check_eligibility(
        land_acres=3,
        annual_income=500000,
        crop_type="wheat",
        state="Andhra Pradesh"
    )
    print(format_results_english(eligible3, "Venkat"))
