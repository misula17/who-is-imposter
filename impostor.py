animals = ["Lev", "Tiger", "Slon", "Žirafa", "Zebra", "Krokodíl", "Delfín", "Žralok",
           "Tučniak", "Panda", "Klokan", "Koala", "Vlk", "Líška", "Medveď", "Orol",
           "Sova", "Pštros", "Chameleón", "Had", "Opica", "Kapybara", "Lama", "Hroch",
           "Gepard"]

films = ["Titanic", "Avatar", "Gladiátor", "Interstellar", "Inception", "Joker",
         "Frozen", "Shrek", "Toy Story", "Leví kráľ", "Harry Potter", "Pán prsteňov",
         "Star Wars", "Jurassic Park", "Matrix", "Forrest Gump", "Batman", "Spider-Man",
         "Deadpool", "Top Gun", "Coco", "Finding Nemo", "Up", "Madagascar", "Kung Fu Panda"]

countries = ["Slovensko", "Česko", "Poľsko", "Nemecko", "Francúzsko", "Španielsko",
             "Taliansko", "Portugalsko", "USA", "Kanada", "Mexiko", "Brazília", "Argentína",
             "Japonsko", "Čína", "India", "Austrália", "Nový Zéland", "Egypt", "Južná Afrika",
             "Turecko", "Rusko", "Ukrajina", "Thajsko", "Južná Kórea"]

EU_countries = ["Slovensko", "Česko", "Poľsko", "Nemecko",
                "Rakúsko", "Maďarsko", "Francúzsko", "Španielsko", "Taliansko",
                "Portugalsko", "Belgicko", "Holandsko", "Luxembursko", "Dánsko",
                "Švédsko", "Nórsko", "Fínsko", "Írsko", "Island", "Švajčiarsko", "Slovinsko",
                "Chorvátsko", "Rumunsko", "Bulharsko", "Grécko"]

colors = ["Červená", "Modrá", "Zelená", "Žltá", "Oranžová", "Fialová",
          "Ružová", "Čierna", "Biela", "Sivá", "Hnedá", "Tyrkysová", "Bordová",
          "Zlatá", "Strieborná", "Béžová", "Mentolová", "Olivová", "Námornícka modrá",
          "Indigová", "Lososová", "Korálová", "Limetková", "Purpurová", "Azúrová"]

jobs = ["Lekár", "Učiteľ", "Policajt", "Hasič", "Programátor", "Kuchár", "Pekár",
        "Automechanik", "Pilot", "Veterinár", "Zubár", "Farmár", "Stavbár", "Elektrikár",
        "Inštalatér", "Novinár", "Herec", "Spevák", "Právnik", "Sudca", "Architekt",
        "Kaderník", "Čašník", "Predavač", "Psychológ"]

sports = ["Futbal", "Hokej", "Basketbal", "Volejbal", "Tenis", "Stolný tenis",
          "Bedminton", "Golf", "Rugby", "Baseball", "Softbal", "Box", "MMA", "Judo",
          "Karate", "Taekwondo", "Plávanie", "Atletika", "Cyklistika", "Lyžovanie",
          "Snowboarding", "Surfovanie", "Veslovanie", "Šach", "Šípky"]

categories = [animals, films, countries, EU_countries, colors, jobs, sports]

import random

class Name:
    def __init__(self, name):
        self.name = name
        self.role: str | None = None
        self.viewed = False

def people(new, players):
    if new:
        n = input("Kolko hracov hraje?\n")
        for i in range(1, int(n) + 1):
            name = input(str(i) + ". ")
            players.append(Name(name))
    
    else:
        prec = input("Nejaky hraci uz nehraju?\n")
        if prec == "ano":
            n = input("kolky?   ")
            odobrat = []
            for i in range(int(n)):
                name = input("Meno:   ")
                odobrat.append(name)
            for meno in odobrat:
                for player in players:
                    if player.name == meno:
                        players.remove(player)
                        break
        
        n = input("Ak sa pridavaju novy hraci napis cislo inak daj 0:  ")
        for i in range(1, int(n) + 1):
                name = input(str(i) + ". ")
                players.append(Name(name))
        
    return players
            

def back_bone(players, category, everything):
    if everything:
        give_roles(players, random.choice(category))
    else:
        give_roles(players, category)
    game(players)


def give_roles(players, cat, secret_mode=False):
    item = random.choice(cat)
    imposter = random.choice(players)
    imposter_role = random.choice(cat)
    while imposter_role == item:
        imposter_role = random.choice(cat)
    for player in players:
        if player == imposter:
            if secret_mode:
                player.role = imposter_role
            else:
                player.role = "IMPOSTER"
        else:
            player.role = item
    return imposter

def get_role(player):
    return player.role

def game(players):
    for player in players:
        input(f"\n{player.name}, stlač Enter keď si pripravený...")
        print("\n" * 30)  # vyčistí obrazovku

        print(f"Tvoja rola: {get_role(player)}")

        input("\nZapamätaj si ju a stlač Enter...")
        print("\n" * 30)
       


def main():
    n = 0
    while True:
        category_map = {
        "animals": animals,
        "films": films,
        "countries": countries,
        "EU_countries": EU_countries,
        "colors": colors,
        "jobs": jobs,
        "sports": sports
        }
        everything = False
        
        if n == 0:
            zacat = input("Chces zacat hru Who is Imposter?\n")
            
            if zacat == "nie":
                print("KONIEC HRY")
                break
            
            print("ktoru kategoriu?")
            vyber = input("animals, films, countries, EU_countries, colors, jobs, sports ale vsetko \n")
            
            if vyber == "vsetko":
                vyber = categories
                everything = True
            elif vyber in category_map:
                vyber = category_map[vyber]
            else:
                print("Neplatná kategória")
                continue
            
            players = people(True, [])
            back_bone(players, vyber, everything)
        
        else:
            koniec = input("Chces skoncit s hranim? \n")
            if koniec == "ano":
                print("KONIEC HRY")
                break
            
            mozna_zmena = input("Chces nieco zmenit?")
            
            if mozna_zmena == "ano":
                zmena_kategorie = input("Chces zmenit kategoriu hry? \n")
                if zmena_kategorie == "ano":
                    print("ktoru kategoriu?")
                    vyber = input("animals, films, countries, EU_countries, colors, jobs, sports ale vsetko \n")
                    
                    if vyber == "vsetko":
                        vyber = categories
                        everything = True
                    elif vyber in category_map:
                        vyber = category_map[vyber]
                    else:
                        print("Neplatná kategória")
                        continue
                
                zacat_znova = input("Chces zacat uplne zmenu hracov (mnozstva a mien)?")
                if zacat_znova == "ano":
                    players = people(True, [])
                
                zmena_hracov = input("Chces zmenit mnozstvo hracov alebo mena?")
                if zmena_hracov == "ano":
                    players = people(False, players)
                
                back_bone(players, vyber, everything)
            
            else:
                back_bone(players, vyber, everything)

        n += 1

if __name__ == "__main__":
    main()