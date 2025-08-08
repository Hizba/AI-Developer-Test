# Product Recommendation App

This is a simple Flask web application that recommends the top 3 most relevant products based on a user's query. The app uses AI to calculate similarity between the product descriptions and the user's query using **Sentence-BERT** and **cosine similarity**.

## How to Run the App

1. Clone the repository or download the files.
2. Create a virtual environment:   python -m venv venv
3. Activate the virtual environment:
- On Windows: venv\Scripts\activate
- On macOS/Linux: source venv/bin/activate
4. Install the required dependencies: pip install -r requirements.txt
5. Start the Flask application: python app.py
6. Open a browser and navigate to http://127.0.0.1:5000/ to access the application.

## AI Feature Chosen
The app uses Sentence-BERT (a variant of BERT) to generate embeddings for both the product descriptions and the query entered by the user. It then calculates the cosine similarity between the query and product descriptions to find the top 3 most relevant products.

## Tools/Libraries Used
* **Flask:** A web framework for building the app.

* **Sentence-Transformers:** A library for generating Sentence-BERT embeddings.

* **scikit-learn:** For calculating cosine similarity between the embeddings.

* **spaCy:** For preprocessing text (lemmatization, stopword removal, etc.).

* **fuzzywuzzy:** For typo correction and fuzzy matching of product names.

* **transformers:** For loading pre-trained transformer models like DistilBERT.

* **torch:** Required for running the transformers models.

## Notable Assumptions
* The product data (name, category, price, description, and rating) is stored in a file called products.json in the same directory as the app.

* The query entered by the user is processed in lowercase, and only product descriptions and names are considered when generating product recommendations.

* The app is running locally on localhost:5000 and does not include any advanced security features or user authentication.

* The Sentence-BERT model (distilbert) is used for generating embeddings.

## Future Improvements
* The product data could be fetched from an external API or database for real-time updates.

* The recommendation system could be extended to consider user preferences and feedback.



