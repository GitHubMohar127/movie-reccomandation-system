import pickle
import pandas as pd
from flask import Flask, request, render_template

# Initialize Flask App
app = Flask(__name__)

# Load Data and Similarity Matrix
movie_dict = pickle.load(open("movie_dict.pkl", "rb"))
movies = pd.DataFrame(movie_dict)  # Convert dictionary to DataFrame
similarity = pickle.load(open("similarity.pkl", "rb"))


def recommend(movie_name):
    if movie_name not in movies["title"].values:
        return ["Movie not found. Try another one."]

    # Get index of the given movie
    movie_index = movies[movies["title"] == movie_name].index[0]

    # Get similarity scores and sort movies based on it
    distances = sorted(enumerate(similarity[movie_index]), key=lambda x: x[1], reverse=True)[1:6]

    # Get the top 5 recommended movies
    recommended_movies = [movies.iloc[i[0]]["title"] for i in distances]
    return recommended_movies


@app.route("/", methods=["GET", "POST"])
def home():
    recommendations = []
    if request.method == "POST":
        movie_name = request.form["movie"]
        recommendations = recommend(movie_name)

    return render_template("index.html", recommendations=recommendations)


if __name__ == "__main__":
    app.run(debug=True)
