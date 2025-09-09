import pandas as pd

# Sample data with famous Hindi and English songs
data = {
    'song_title': [
        'Tum Hi Ho',              # Hindi
        'Chaiyya Chaiyya',        # Hindi
        'Shape of You',           # English
        'Bohemian Rhapsody',      # English
        'Kal Ho Naa Ho',          # Hindi
        'Someone Like You',       # English
        'Tujh Mein Rab Dikhta Hai',# Hindi
        'Billie Jean',            # English
        'Dil Diyan Gallan',       # Hindi
        'Let It Be'               # English
    ],
    'artist': [
        'Arijit Singh',
        'Sukhwinder Singh',
        'Ed Sheeran',
        'Queen',
        'Sonu Nigam',
        'Adele',
        'Roop Kumar Rathod',
        'Michael Jackson',
        'Atif Aslam',
        'The Beatles'
    ],
    'language': [
        'Hindi', 'Hindi', 'English', 'English', 'Hindi',
        'English', 'Hindi', 'English', 'Hindi', 'English'
    ],
    'genre': [
        'Romantic', 'Dance', 'Pop', 'Rock', 'Romantic',
        'Pop', 'Romantic', 'Pop', 'Romantic', 'Rock'
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Save DataFrame as pickle file
df.to_pickle('df.pkl')

print("df.pkl file has been created successfully!")
