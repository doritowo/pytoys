import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

# authenticate with your app credentials
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="20194a75df1041a3b6fba68db258a4eb",
    client_secret="486578a6737347d7a9f9459f7b04acba"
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