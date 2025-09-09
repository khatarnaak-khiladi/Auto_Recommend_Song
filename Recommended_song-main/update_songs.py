import pandas as pd
import os

# List of 10 songs (mix of Hindi and English)
songs = [
    {"title": "Beedi", "artist": "Sunidhi Chauhan", "genre": "Bollywood", "language": "Hindi", "tempo_bpm": 120, "mood": "Energetic"},
    {"title": "Tum Hi Ho", "artist": "Arijit Singh", "genre": "Bollywood", "language": "Hindi", "tempo_bpm": 70, "mood": "Romantic"},
    {"title": "Blinding Lights", "artist": "The Weeknd", "genre": "Synthpop", "language": "English", "tempo_bpm": 171, "mood": "Energetic"},
    {"title": "Dil Mera Tod Diya", "artist": "Anuradha Paudwal", "genre": "Bollywood", "language": "Hindi", "tempo_bpm": 80, "mood": "Sad"},
    {"title": "Aisi Deewangi", "artist": "Sonu Nigam", "genre": "Bollywood", "language": "Hindi", "tempo_bpm": 90, "mood": "Romantic"},
    {"title": "Shape of You", "artist": "Ed Sheeran", "genre": "Pop", "language": "English", "tempo_bpm": 96, "mood": "Happy"},
    {"title": "Believer", "artist": "Imagine Dragons", "genre": "Rock", "language": "English", "tempo_bpm": 125, "mood": "Energetic"},
    {"title": "Senorita", "artist": "Shawn Mendes", "genre": "Pop", "language": "English", "tempo_bpm": 138, "mood": "Romantic"},
    {"title": "Perfect", "artist": "Ed Sheeran", "genre": "Pop", "language": "English", "tempo_bpm": 63, "mood": "Romantic"},
    {"title": "Let It Be", "artist": "The Beatles", "genre": "Rock", "language": "English", "tempo_bpm": 72, "mood": "Calm"}
]

# Create DataFrame
df = pd.DataFrame(songs)

# Create data directory if not exists
os.makedirs('data', exist_ok=True)

# Save as pickle
df.to_pickle('data/df.pkl')

print("df.pkl updated with 10 songs.")

