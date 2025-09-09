import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load your dataframe
df = pickle.load(open('df.pkl', 'rb'))

# Combine relevant text fields for similarity calculation
corpus = df['song_name'] + ' ' + df['artist'] + ' ' + df['lyrics']

# Vectorize text data
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(corpus)

# Compute cosine similarity matrix
similarity = cosine_similarity(vectors)

# Save the similarity matrix
with open('similarity.pkl', 'wb') as f:
    pickle.dump(similarity, f)

print("similarity.pkl created successfully.")
