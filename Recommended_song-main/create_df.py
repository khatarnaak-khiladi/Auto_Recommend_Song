import pandas as pd

# Sample music data with English and Hindi songs
data = {
    'title': [
        'Shape of You', 'Believer', 'Blinding Lights', 'Senorita', 'Perfect',
        'Tum Hi Ho', 'Chaiyya Chaiyya', 'Kal Ho Naa Ho', 'Tujh Mein Rab Dikhta Hai', 'Galliyan'
    ],
    'artist': [
        'Ed Sheeran', 'Imagine Dragons', 'The Weeknd', 'Shawn Mendes', 'Ed Sheeran',
        'Arijit Singh', 'Sukhwinder Singh', 'Sonu Nigam', 'Roop Kumar Rathod', 'Ankit Tiwari'
    ],
    'genre': [
        'Pop', 'Rock', 'Synthpop', 'Pop', 'Pop',
        'Romantic', 'Folk', 'Bollywood', 'Romantic', 'Bollywood'
    ],
    'language': [
        'English', 'English', 'English', 'English', 'English',
        'Hindi', 'Hindi', 'Hindi', 'Hindi', 'Hindi'
    ],
    'tempo_bpm': [
        96, 125, 171, 138, 63,
        70, 140, 80, 72, 90
    ],
    'mood': [
        'Happy', 'Energetic', 'Energetic', 'Romantic', 'Romantic',
        'Romantic', 'Energetic', 'Sad', 'Romantic', 'Melancholic'
    ]
}

df = pd.DataFrame(data)

# Save DataFrame to pickle
df.to_pickle('df.pkl')

print("[INFO] df.pkl created successfully with sample songs.")
