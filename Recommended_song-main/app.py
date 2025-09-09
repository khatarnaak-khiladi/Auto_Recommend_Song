import pickle
import streamlit as st
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

CLIENT_ID = "42e9d5e8e1e441fb96d3a63ec2713467"
CLIENT_SECRET = "fb971c77d94d418793553fdaa3c07a44"

# Initialize the Spotify client
client_credentials_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

def get_track_url(title_name, artist_name):
    search_query = f"track:{title_name} artist:{artist_name}"
    results = sp.search(q=search_query, type="track", limit=1)

    if results and results["tracks"]["items"]:
        track = results["tracks"]["items"][0]
        return track["external_urls"]["spotify"]
    else:
        return None

def get_title_album_cover_url(title_name, artist_name):
    search_query = f"track:{title_name} artist:{artist_name}"
    results = sp.search(q=search_query, type="track")

    if results and results["tracks"]["items"]:
        track = results["tracks"]["items"][0]
        album_cover_url = track["album"]["images"][0]["url"]
        return album_cover_url
    else:
        return "https://i.postimg.cc/0QNxYz4V/social.png"

def recommend(title):
    index = music[music['title'] == title].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    recommended_music_names = []
    recommended_music_posters = []
    recommended_music_urls = []

    for i in distances[1:6]:
        song = music.iloc[i[0]]
        artist = song.artist
        title = song.title

        recommended_music_names.append(title)
        recommended_music_posters.append(get_title_album_cover_url(title, artist))
        recommended_music_urls.append(get_track_url(title, artist))

    return recommended_music_names, recommended_music_posters, recommended_music_urls

st.header('🎵 Music Recommender System')

# Load your pre-saved data
music = pickle.load(open('data/df.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

music_list = music['title'].values
selected_song = st.selectbox("Type or select a song title from the dropdown", music_list)

if st.button('Show Recommendation'):
    names, posters, urls = recommend(selected_song)
    cols = st.columns(5)

    for idx, col in enumerate(cols):
        col.text(names[idx])
        col.image(posters[idx])
        col.markdown(f"[▶️ Play on Spotify]({urls[idx]})", unsafe_allow_html=True)
