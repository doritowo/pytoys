import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

# authenticate with your app credentials
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="YOUR CLIENT ID",
    client_secret="(YOUR CLIENT SECRET"
))

# search for an artist
results = sp.search(q="Clairo", type="artist", limit=1)

# print artist name + followers
artist = results["artists"]["items"][0]
artist_id = artist["id"]
top_tracks = sp.artist_top_tracks(artist_id)

print(f"Name: {artist['name']}")
print(f"Followers: {artist['followers']['total']}")
print(f"Genres: {artist['genres']}")
print("Top 5 Tracks")
for track in top_tracks["tracks"][:5]:
    print(f"- {track['name']}")
