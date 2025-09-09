import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# Load the dataframe created earlier
df = pickle.load(open('df.pkl', 'rb'))

# Combine relevant text features (e.g., song_title, artist, language, genre)
df['combined_features'] = df['song_title'] + " " + df['artist'] + " " + df['language'] + " " + df['genre']

# Vectorize the combined text features using TF-IDF
vectorizer = TfidfVectorizer(stop_words='english')
feature_vectors = vectorizer.fit_transform(df['combined_features'])

# Compute cosine similarity matrix
similarity = cosine_similarity(feature_vectors)

# Save the similarity matrix
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("similarity.pkl file created successfully!")

