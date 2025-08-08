from flask import Flask, render_template, request
import json
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load the product catalog from products.json
def load_products():
    with open('products.json', 'r') as f:
        return json.load(f)

# Initialize the SentenceTransformer model
model = SentenceTransformer('distilbert-base-nli-stsb-mean-tokens')

# Function to combine product characteristics into a richer description
def combine_product_characteristics(product):
    # Determine price category (Premium vs Affordable)
    price_category = "Premium" if product['price'] >= 100 else "Affordable"
    
    # Determine rating category (Good vs Bad)
    rating_category = "Good" if product['rating'] >= 4 else "Bad"
    
    # Combine all the characteristics into a richer description
    combined_description = (
        f"Product: {product['name']} | "
        f"Category: {product['category']} | "
        f"Price: ${product['price']} | "
        f"Rating: {product['rating']} stars | "
        f"Price Category: {price_category} | "
        f"Rating Category: {rating_category} | "
        f"Description: {product['description']}"
    )
    return combined_description

# Route to display the catalog
@app.route('/')
def index():
    # Get the search/filter parameters from the URL (if any)
    category_filter = request.args.get('category', '')
    price_filter = request.args.get('price', '')
    query = request.args.get('query', '')  # Get the query entered by the user

    products = load_products()

    # Filter products by category (if specified)
    if category_filter:
        products = [p for p in products if category_filter.lower() in p['category'].lower()]

    # Filter products by price (if specified)
    if price_filter:
        try:
            max_price = float(price_filter)
            products = [p for p in products if p['price'] <= max_price]
        except ValueError:
            pass  # If the price is not valid, don't filter

    # Apply Sentence-BERT model if a query is provided
    if query:
        # Generate embedding for the query
        query_embedding = model.encode([query])

        # Combine product characteristics into a richer description
        product_descriptions = [combine_product_characteristics(product) for product in products]

        # Generate embeddings for product descriptions
        product_embeddings = model.encode(product_descriptions)

        # Calculate cosine similarity between the query embedding and each product description embedding
        similarities = cosine_similarity(query_embedding, product_embeddings)

        # Get the top 3 most similar products based on cosine similarity
        top_3_indices = similarities.argsort()[0][-3:][::-1]  # Get indices of top 3 results, sorted by similarity

        # Get the top 3 products based on the indices
        top_3_products = [products[i] for i in top_3_indices]

        # Display the sorted top 3 products
        products = top_3_products

    return render_template('index.html', products=products)

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
