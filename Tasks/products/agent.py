from product_service import fetch_products
from gemini_client import generate_reasoning

def recommend_product(user_query: str):
    # Step 1: Extract intent (basic rule-based)
    budget = 15000
    preference = "camera"

    # Step 2: Fetch products
    products = fetch_products()

    # Step 3: Filter smartphones under budget
    filtered = [
        p for p in products
        if p["price"] <= budget and "phone" in p["category"].lower()
    ]

    if not filtered:
        return {"message": "No product found under budget"}

    # Step 4: Choose best product (rating + stock logic)
    best_product = max(
        filtered,
        key=lambda x: (x["rating"], x["stock"])
    )

    # Step 5: Gemini reasoning
    prompt = f"""
    User wants: {user_query}
    Budget: ₹{budget}

    Selected Product:
    Name: {best_product['title']}
    Price: ₹{best_product['price']}
    Rating: {best_product['rating']}
    Description: {best_product['description']}

    Explain in 1–2 sentences why this product is best.
    """

    reason = generate_reasoning(prompt)

    return {
        "product": best_product["title"],
        "price": best_product["price"],
        "reason": reason.strip()
    }
