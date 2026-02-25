# ─────────────────────────────────────────────
#  Smart Expense Categorizer
#  Approach: Keyword Matching
#  Author  : (your name)
# ─────────────────────────────────────────────

# Step 1: Define keywords for each category
# Each category has a list of common words/brands associated with it.
# The more keywords you add, the better the coverage.

CATEGORY_KEYWORDS = {
    "Food": [
        "swiggy", "zomato", "blinkit", "dunzo", "bigbasket",
        "dominos", "pizza", "burger", "kfc", "mcdonalds", "mcd",
        "starbucks", "cafe", "restaurant", "food", "eat", "meal",
        "groceries", "grocery", "zepto", "instamart", "fresh"
    ],
    "Transport": [
        "uber", "ola", "rapido", "metro", "bus", "train", "irctc",
        "flight", "airline", "indigo", "spicejet", "petrol", "fuel",
        "toll", "cab", "taxi", "ride", "trip", "auto"
    ],
    "Shopping": [
        "amazon", "flipkart", "myntra", "ajio", "meesho", "nykaa",
        "shopify", "shop", "store", "purchase", "order", "buy",
        "retail", "mall", "fashion", "clothing", "shoes"
    ],
    "Utilities": [
        "electricity", "water", "gas", "broadband", "wifi", "internet",
        "jio", "airtel", "vi", "bsnl", "recharge", "mobile", "phone",
        "bill", "utility", "dth", "tata sky", "dish tv", "postpaid"
    ],
    "Subscription": [
        "netflix", "spotify", "prime", "hotstar", "disney", "youtube",
        "subscription", "membership", "zee5", "sonyliv", "apple",
        "google one", "icloud", "annual plan", "monthly plan"
    ],
    "Insurance": [
        "lic", "hdfc life", "icici prudential", "bajaj allianz",
        "star health", "policy", "premium", "insurance", "cover",
        "term plan", "health plan", "mediclaim"
    ]
}


# Step 2: The main function
def categorizeTransaction(description):
    """
    Takes a transaction description string as input.
    Returns the best matching category as a string.
    Falls back to 'Others' if no keyword matches.
    """

    # Convert to lowercase for case-insensitive matching
    desc_lower = description.lower()

    # Step 3: Loop through each category and its keywords
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in desc_lower:
                return category  # Return as soon as a match is found

    # Step 4: If nothing matched, return 'Others'
    return "Others"


# ─────────────────────────────────────────────
#  Test the function with sample transactions
# ─────────────────────────────────────────────

if __name__ == "__main__":
    test_cases = [
        "Swiggy order #2391",
        "Amazon Pay Recharge",
        "Uber trip Jan 12",
        "LIC premium paid",
        "Blinkit groceries",
        "Netflix subscription",
        "Electricity bill payment",
        "Indigo flight booking",
        "Random XYZ store 9900",
        "Airtel postpaid bill",
        "Zomato dinner order",
        "HDFC Life insurance premium",
    ]

    print(f"{'Transaction Description':<35} {'Category'}")
    print("-" * 55)
    for desc in test_cases:
        category = categorizeTransaction(desc)
        print(f"{desc:<35} {category}")