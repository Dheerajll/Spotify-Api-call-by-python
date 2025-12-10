import requests
import os
import json
import pandas as pd
from dotenv import load_dotenv # used to load the environment variables in the same directory as the python file .env in our case
load_dotenv()

client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")

#this method helps obtain the access token to make api calls
def get_token():
    url = "https://accounts.spotify.com/api/token"
    data = {
        "grant_type" : "client_credentials",
        "client_id":client_id,
        "client_secret":client_secret
    }
    header ={
        "Content-Type": "application/x-www-form-urlencoded"
    }
    response = requests.post(url,data=data,headers=header)
    if response.status_code == 200:
        json_response = json.loads(response.content)
        return response.json()["access_token"]
    else:
        print("Error ",response.status_code,response.text)

# function for authoiraztion header that is used to get responses as a authorized client 
def get_auth_header(token):
    return {"Authorization":"Bearer "+token}


def search_for_artist(artist,token):
    url = "https://api.spotify.com/v1/search"
    header = get_auth_header(token)
    query = f"?q={artist}&type=artist&limit=1"
    query_url = url+query

    response = requests.get(query_url,headers=header)
    if response.json() == 0:
        print("No such artist exists...")
        return None
    else:
       artist_data = response.json()["artists"]["items"][0]
       artist_detail = {
           "Name":artist_data["name"],
           "id":artist_data["id"],
           "Followers":artist_data["followers"]["total"],
           "Genres": artist_data["genres"],
           "Popularity": artist_data["popularity"]
       }
    return artist_detail

def get_songs_by_artist(token,artist_id): #we used client credentials flow to get the access token but for related artist that is depreceated so we can't use it
    url = f"https://api.spotify.com/v1/artists/{artist_id}/top-tracks?country=US"
    header = get_auth_header(token)
    response = requests.get(url,headers=header)
    return (response.json()["tracks"])

def get_related_artist(token,artist_id):
    url = f"https://api.spotify.com/v1/artists/{artist_id}/related-artists"
    header = get_auth_header(token)
    response = requests.get(url,headers=header)
    print(response.json())





def main():
    name = input("Enter the name of the artist :")
    artist = name.replace(" ","")
    token = get_token()
    info = search_for_artist(artist,token)
    print("These are the minimal artist detail...")
    for key,value in info.items():
        print(f"{key} : {value}")
    artist_id = info["id"]
    print("-------------------------------------------")
    print("The popular tracks from artist:")
    tracks = get_songs_by_artist(token,artist_id)
    for i,song in enumerate(tracks):
        print(f"{i+1}: {song["name"]}")
    print("-------------------------------------------")
   # print("Similar artists you may like...")
    #get_related_artist(token,artist_id)


main()