import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.metrics.pairwise import cosine_similarity
import random

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Sample movie data (title, genre, keywords)
movies = [
    {"title": "The Shawshank Redemption", "genre": "Drama", "keywords": ["hope", "redemption", "prison", "friendship"]},
    {"title": "The Godfather", "genre": "Crime", "keywords": ["mafia", "family", "power", "revenge"]},
    {"title": "Pulp Fiction", "genre": "Crime", "keywords": ["violence", "drugs", "humor", "storytelling"]},
    {"title": "The Dark Knight", "genre": "Action", "keywords": ["superhero", "crime", "chaos", "justice"]},
    {"title": "Schindler's List", "genre": "Drama", "keywords": ["world war 2", "holocaust", "sacrifice", "humanity"]},
    {"title": "Forrest Gump", "genre": "Drama", "keywords": ["life", "love", "destiny", "innocence"]},
    {"title": "The Matrix", "genre": "Sci-Fi", "keywords": ["reality", "artificial intelligence", "choice", "future"]},
    {"title": "The Lion King", "genre": "Animation", "keywords": ["lion", "king", "pride", "family"]},
    {"title": "Toy Story", "genre": "Animation", "keywords": ["toys", "friendship", "adventure", "loyalty"]},
    {"title": "The Princess Bride", "genre": "Adventure", "keywords": ["fantasy", "romance", "humor", "swordplay"]}
]

# Function to analyze sentiment of text
def analyze_sentiment(text):
    sid = SentimentIntensityAnalyzer()
    scores = sid.polarity_scores(text)
    return scores

# Function to recommend movies based on sentiment
def recommend_movies(text, movies):
    sentiment_scores = analyze_sentiment(text)
    compound_score = sentiment_scores['compound']

    # Map sentiment to movie characteristics
    if compound_score >= 0.5: # Positive
        relevant_keywords = ["hope", "friendship", "love", "adventure", "humor"]
        relevant_genres = ["Animation", "Adventure"]
    elif compound_score <= -0.5: # Negative
        relevant_keywords = ["revenge", "sacrifice", "chaos", "prison", "world war 2"]
        relevant_genres = ["Drama", "Crime"]
    else: # Neutral
        relevant_keywords = ["life", "reality", "choice", "destiny", "family"]
        relevant_genres = ["Sci-Fi"]

    # Filter movies based on keywords and genres
    recommended_movies = []
    for movie in movies:
        if any(keyword in movie["keywords"] for keyword in relevant_keywords) or movie["genre"] in relevant_genres:
            recommended_movies.append(movie)

    # If no movies found, return a random selection
    if not recommended_movies:
        recommended_movies = random.sample(movies, min(3, len(movies))) # Return up to 3 random movies

    return recommended_movies

# Example usage
text = "I am feeling really down today. Everything seems to be going wrong."
recommendations = recommend_movies(text, movies)

print("Input Text:", text)
print("Recommended Movies:")
for movie in recommendations:
    print("- " + movie["title"] + " (" + movie["genre"] + ")")

text2 = "I am so happy and excited about my new job!"
recommendations2 = recommend_movies(text2, movies)

print("\nInput Text:", text2)
print("Recommended Movies:")
for movie in recommendations2:
    print("- " + movie["title"] + " (" + movie["genre"] + ")")