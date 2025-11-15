import requests
import json

class Mod:
    def __init__(self, source, id, name, author, description, icon):
        self.source = source #Curseforge ou Modrinth
        self.id = id
        self.name = name
        self.author = author
        self.description = description
        self.icon = icon

    def __repr__(self):
        return f"-----------\n{self.name}\nauthor : {self.author}\ndescription : {self.description}\nsource : {self.source}"

query = input("SEARCH : ")
api_key_curseforge = input("CURSEFORGE API KEY : ")

#Obtenir les résultats de recherche pour Modrinth
url_modrinth = "https://api.modrinth.com/v2/search"
params_modrinth = {"query": query, "facets": '[["project_type:mod"]]'}

search_results_modrinth = requests.get(url_modrinth, params=params_modrinth).text

#Obtenir les résultats de recherche pour CurseForge
url_curseforge = "https://api.curseforge.com/v1/mods/search"
params_curseforge = {"searchFilter": query, "gameId": 432, "classId": 6}

search_results_curseforge = requests.get(url_curseforge, headers={"x-api-key": api_key_curseforge}, params=params_curseforge).text

#Ecriture
with open('results/search_results_modrinth.json', 'w', encoding="utf-8") as file:
    file.write(search_results_modrinth)
    print("search_results_modrinth.json filled")

with open('results/search_results_curseforge.json', 'w', encoding="utf-8") as file:
    file.write(search_results_curseforge)
    print("search_results_curseforge.json filled")

#Transformer chaques mods en objets puis les stocker dans une liste.

mods_modrinth = []
mods_curseforge = []

with open('results/search_results_modrinth.json', 'r', encoding="utf-8") as file:
    search_results_modrinth = json.load(file)
    n_results = len(search_results_modrinth["hits"])
    for m in range(0, n_results-1):
        #Pour chaques résultats : créer un objet et le mettre dans une liste d'objet mods_modrinth        
        mods_modrinth.append(Mod(
            "modrinth", #source
            search_results_modrinth["hits"][m]["project_id"], #id
            search_results_modrinth["hits"][m]["title"], #name
            search_results_modrinth["hits"][m]["author"], #author
            search_results_modrinth["hits"][m]["description"], #description
            search_results_modrinth["hits"][m]["icon_url"] #icon
            ))

with open('results/search_results_curseforge.json', 'r', encoding="utf-8") as file:
    search_results_curseforge = json.load(file)
    n_results = len(search_results_curseforge["data"])
    for m in range(0, n_results-1):      
        mods_curseforge.append(Mod(
            "curseforge", #source
            search_results_curseforge["data"][m]["id"], #id
            search_results_curseforge["data"][m]["name"], #name
            search_results_curseforge["data"][m]["authors"][0]["name"], #author
            search_results_curseforge["data"][m]["summary"], #description
            search_results_curseforge["data"][m]["logo"]["thumbnailUrl"] #icon
            ))

for m in mods_modrinth:
    print(m)

for m in mods_curseforge:
    print(m)

























"""
"""
