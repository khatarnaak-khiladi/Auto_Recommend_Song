import pandas as pd
import pickle

# Very famous English and Hindi songs
data = {
    "title": [
        "Beedi", "Shape of You", "The weeknd", "Perfect", "Levitating",
        "Tum Hi Ho", "Kal Ho Naa Ho", "Tujh Mein Rab Dikhta Hai", "Chaiyya Chaiyya", "Kesariya","Beedi","Dil ne yeh Kaha hai dil se","Luka chuppi"
    ],
    "artist": [
        "The Weeknd", "Ed Sheeran", "Queen", "Ed Sheeran", "Dua Lipa",
        "Arijit Singh", "Sonu Nigam", "Roop Kumar Rathod", "Sukhwinder Singh", "Arijit Singh"
    ],
    "language": [
        "English", "English", "English", "English", "English",
        "Hindi", "Hindi", "Hindi", "Hindi", "Hindi"
    ]
}

df = pd.DataFrame(data)

# Save to df.pkl
with open("df.pkl", "wb") as f:
    pickle.dump(df, f)

print("[INFO] df.pkl file created successfully.")
