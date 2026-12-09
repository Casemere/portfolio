import requests

url = "https://games.roblox.com/v1/games?universeIds=994732206" #API url

response = requests.get(url)
data = response.json() #converts to JSON format
game = data["data"][0]

#Takes values from keywords in the API and turns them into readable output
print("Game:", game["name"]) 
print("Current Players:", game["playing"])
print("Total Visits:", game["visits"])
