from flask import Flask, request, render_template
import pandas as pd
import random
from flask_sqlalchemy import SQLAlchemy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from flask_cors import CORS
from flask import jsonify

app = Flask(__name__)

CORS(app)


# load files===========================================================================================================
trending_products = pd.read_csv("trending_products.csv")
train_data = pd.read_csv("clean_data.csv")


# Recommendations functions============================================================================================
# Function to truncate product name
def truncate(text, length):
    if len(text) > length:
        return text[:length] + "..."
    else:
        return text



# Rating based recommendations============================================================================================

def rating_based_recommendations(train_data, top_n=10):
    print(top_n)
    average_ratings = train_data.groupby(['Name','ReviewCount','Brand','ImageURL'])['Rating'].mean().reset_index()
    top_rated_items = average_ratings.sort_values(by='Rating', ascending=False)
    rating_base_recommendation = top_rated_items.head(top_n)
    rating_base_recommendation['Rating'] = rating_base_recommendation['Rating'].astype(int)
    rating_base_recommendation['ReviewCount'] = rating_base_recommendation['ReviewCount'].astype(int)
    rating_base_recommendation = rating_base_recommendation[['Name','ReviewCount','Brand','ImageURL','Rating']]
    return rating_base_recommendation

# content based recommendations============================================================================================

def content_based_recommendations(train_data, item_name, top_n=10):
    # Check if the item name exists in the training data
    if item_name not in train_data['Name'].values:
        print(f"Item '{item_name}' not found in the training data.")
        return pd.DataFrame()

    # Create a TF-IDF vectorizer for item descriptions
    tfidf_vectorizer = TfidfVectorizer(stop_words='english')

    # Apply TF-IDF vectorization to item descriptions
    tfidf_matrix_content = tfidf_vectorizer.fit_transform(train_data['Tags'])

    # Calculate cosine similarity between items based on descriptions
    cosine_similarities_content = cosine_similarity(tfidf_matrix_content, tfidf_matrix_content)

    # Find the index of the item
    item_index = train_data[train_data['Name'] == item_name].index[0]

    # Get the cosine similarity scores for the item
    similar_items = list(enumerate(cosine_similarities_content[item_index]))

    # Sort similar items by similarity score in descending order
    similar_items = sorted(similar_items, key=lambda x: x[1], reverse=True)

    # Get the top N most similar items (excluding the item itself)
    top_similar_items = similar_items[1:top_n+1]

    # Get the indices of the top similar items
    recommended_item_indices = [x[0] for x in top_similar_items]

    # Get the details of the top similar items
    recommended_items_details = train_data.iloc[recommended_item_indices][['Name', 'ReviewCount', 'Brand', 'ImageURL', 'Rating']]

    return recommended_items_details


# collabrative filtering recommendations============================================================================================

def collaborative_filtering_recommendations(train_data, target_user_id, top_n=10):
    # Create the user-item matrix
    user_item_matrix = train_data.pivot_table(index='ID', columns='ProdID', values='Rating', aggfunc='mean').fillna(0)

    # Calculate the user similarity matrix using cosine similarity
    user_similarity = cosine_similarity(user_item_matrix)

    # Find the index of the target user in the matrix
    target_user_index = user_item_matrix.index.get_loc(target_user_id)

    # Get the similarity scores for the target user
    user_similarities = user_similarity[target_user_index]

    # Sort the users by similarity in descending order (excluding the target user)
    similar_users_indices = user_similarities.argsort()[::-1][1:]

    # Generate recommendations based on similar users
    recommended_items = []

    for user_index in similar_users_indices:
        # Get items rated by the similar user but not by the target user
        rated_by_similar_user = user_item_matrix.iloc[user_index]
        not_rated_by_target_user = (rated_by_similar_user == 0) & (user_item_matrix.iloc[target_user_index] == 0)

        # Extract the item IDs of recommended items
        recommended_items.extend(user_item_matrix.columns[not_rated_by_target_user][:top_n])

    # Get the details of recommended items
    recommended_items_details = train_data[train_data['ProdID'].isin(recommended_items)][['Name', 'ReviewCount', 'Brand', 'ImageURL', 'Rating']]

    return recommended_items_details.head(top_n)


# Hybrid recommendations============================================================================================

def hybrid_recommendations(train_data, target_user_id, item_name, top_n=10):
  # Get content-based recommendations
  content_based_rec = content_based_recommendations(train_data, item_name, top_n)

  # Get collbrative filtering recommendations
  collabrative_filtering_rec = collaborative_filtering_recommendations(train_data, target_user_id, top_n)

  # Merge and duplicate the recommendation
  hybrid_rec = pd.concat([content_based_rec, collabrative_filtering_rec]).drop_duplicates()

  return hybrid_rec.head(top_n)

# Example usage
target_user_id = 4
top_n = 5
collaborative_filtering_rec = collaborative_filtering_recommendations(train_data, target_user_id)
print(f"Top {top_n} recommendations for User {target_user_id}:")
collaborative_filtering_rec.head(top_n)


random_image_urls = [
    "../static/img_1.png",
    "../static/img_2.png",
    "../static/img_3.png",
    "../static/img_4.png",
    "../static/img_5.png",
    "../static/img_6.png",
    "../static/img_7.png",
    "../static/img_8.png",
]



@app.route("/rating_based", methods=['POST', 'GET'])
def rating_based():
    if request.method == 'POST':
        nbr = int(request.json.get('nbr'))
        rating_based_rec = rating_based_recommendations(train_data, top_n=nbr)

        if rating_based_rec.empty:
            message = "No recommendations available for this product."
            return {"message": message}
        else:
            random_product_image_urls = [random.choice(random_image_urls) for _ in range(len(rating_based_rec))]
            price = [40, 50, 60, 70, 100, 122, 106, 50, 30, 50]
            return jsonify({
                "rating_based_rec": rating_based_rec.to_dict(orient='records'),
                "random_product_image_urls": random_product_image_urls,
                "random_price": random.choice(price)
            })


@app.route("/content_based", methods=['POST', 'GET'])
def content_based():
    if request.method == 'POST':
        prod = request.json.get('prod')
        nbr = int(request.json.get('nbr'))
        content_based_rec = content_based_recommendations(train_data, prod, top_n=nbr)

        if content_based_rec.empty:
            message = "No recommendations available for this product."
            return {"message": message}
        else:
            random_product_image_urls = [random.choice(random_image_urls) for _ in range(len(content_based_rec))]
            price = [40, 50, 60, 70, 100, 122, 106, 50, 30, 50]
            return jsonify({
                "content_based_rec": content_based_rec.to_dict(orient='records'),
                "random_product_image_urls": random_product_image_urls,
                "random_price": random.choice(price)
            })


@app.route("/collaborative_filtering", methods=['POST', 'GET'])
def collaborative_filtering():
    if request.method == 'POST':
        nbr = int(request.json.get('nbr'))
        collaborative_filtering_rec = collaborative_filtering_recommendations(train_data, 1, top_n=nbr)

        if collaborative_filtering_rec.empty:
            message = "No recommendations available for this product."
            return {"message": message}
        else:
            random_product_image_urls = [random.choice(random_image_urls) for _ in range(len(collaborative_filtering_rec))]
            price = [40, 50, 60, 70, 100, 122, 106, 50, 30, 50]
            return jsonify({
                "collaborative_filtering_rec": collaborative_filtering_rec.to_dict(orient='records'),
                "random_product_image_urls": random_product_image_urls,
                "random_price": random.choice(price)
            })

@app.route("/hybrid", methods=['POST', 'GET'])
def hybrid():
    if request.method == 'POST':
        nbr = int(request.json.get('nbr'))
        prod = request.json.get('prod')
        hybrid_rec = hybrid_recommendations(train_data, 1, prod, top_n=nbr)

        if hybrid_rec.empty:
            message = "No recommendations available for this product."
            return {"message": message}
        else:
            random_product_image_urls = [random.choice(random_image_urls) for _ in range(len(hybrid_rec))]
            price = [40, 50, 60, 70, 100, 122, 106, 50, 30, 50]
            return jsonify({
                "hybrid_rec": hybrid_rec.to_dict(orient='records'),
                "random_product_image_urls": random_product_image_urls,
                "random_price": random.choice(price)
            })


#content_based_recommendations(train_data, "N", top_n=5)
if __name__=='__main__':
    app.run(debug=True)