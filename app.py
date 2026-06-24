from flask import Flask, request
import random
from impostor import Name
from impostor import give_roles, animals, films, countries, EU_countries, colors, jobs, sports, categories

app = Flask(__name__)

selected_category = None
current_players = []
assigned_players = []
game_mode = "classic"

category_map = {
    "animals": animals,
    "films": films,
    "countries": countries,
    "EU_countries": EU_countries,
    "colors": colors,
    "jobs": jobs,
    "sports": sports,
    "categories": categories
    }

STYLE = """
    <style>
    body {
        text-align: center;
        font-family: Arial, sans-serif;
        margin-top: 40px;

        background: linear-gradient(135deg, #141e30, #243b55);
        color: white;
        min-height: 100vh;
    }
    
    button:hover {
    transform: scale(1.05);
    opacity: 0.9;
    }
    
    button {
        background-color: orange;
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 20px;
        font-size: 18px;
        margin: 5px;
        cursor: pointer;
        box-shadow: 0px 4px 8px rgba(0,0,0,0.3);
        transition: all 0.2s ease;
    }

    .container {
    background-color: rgba(255,255,255,0.1);
    padding: 30px;
    border-radius: 20px;
    width: 400px;
    margin: auto;
    }
    
    input {
        padding: 8px;
        font-size: 16px;
    }
    </style>
    """

@app.route("/")
def home():
    return f"""
    {STYLE}
    
    <div class="container"> 

        <h1>Who Is Imposter</h1>

        <a href="/start">
            <button>Start Game</button>
        </a>
    </div>
    """


@app.route("/start")
def start():
    return f"""
    {STYLE}
    <div class="container">

        <h1>Choose Mode</h1>

        <a href="/mode/classic">
            <button>Classic Imposter</button>
        </a>

        <br><br>

        <a href="/mode/secret">
            <button>Secret Word</button>
        </a>

    </div>
    """

@app.route("/category/<category_name>")
def category(category_name):
    global selected_category
    selected_category = category_name

    return f"""
    {STYLE}
    <div class="container">
        <h1>Category selected:</h1>

        <h2>{category_name}</h2>

        <a href="/players">
            <button>Continue</button>
        </a>

        <br><br>

        <a href="/start">
            <button>Back</button>
        </a>
    </div>
    """

def category_select():
    return f"""
    {STYLE}
    <div class="container">

        <h1>Choose category</h1>

        <a href="/category/animals"><button>Animals</button></a><br><br>

        <a href="/category/films"><button>Films</button></a><br><br>

        <a href="/category/colors"><button>Colors</button></a><br><br>

        <a href="/category/countries"><button>Countries</button></a><br><br>

        <a href="/category/EU_countries"><button>EU countries</button></a><br><br>

        <a href="/category/jobs"><button>Jobs</button></a><br><br>

        <a href="/category/sports"><button>Sports</button></a><br><br>

        <a href="/category/categories"><button>Všetko</button></a><br><br>

    </div>
    """

@app.route("/mode/<mode>")
def mode(mode):
    global game_mode
    game_mode = mode

    return category_select()

@app.route("/players")
def players():
    return f"""
    {STYLE}
    <h1>Players</h1>

    <form action="/showplayers">
    <input name="p1" placeholder="Player 1"><br><br>
    <input name="p2" placeholder="Player 2"><br><br>
    <input name="p3" placeholder="Player 3"><br><br>
    <input name="p4" placeholder="Player 4"><br><br>
    <input name="p5" placeholder="Player 5"><br><br>
    <input name="p6" placeholder="Player 6"><br><br>
    <input name="p7" placeholder="Player 7"><br><br>
    <input name="p8" placeholder="Player 8"><br><br>
    <input name="p9" placeholder="Player 9"><br><br>
    <input name="p10" placeholder="Player 10"><br><br>

    <button type="submit">Continue</button>
    </form>
    """

@app.route("/showplayers")
def showplayers():
    global current_players

    current_players = []

    for i in range(1, 11):
        name = request.args.get(f"p{i}")

        if name:
            current_players.append(name)

    names = "<br>".join(current_players)
    
    if len(current_players) < 3:
        return f"""
        {STYLE}
        <h1>You need at least 3 players!</h1>

        <a href="/players">
            <button>Back</button>
        </a>
        """
    
    return f"""
    {STYLE}
    <div class="container">
        <h1>Players</h1>

        <p>Category: {selected_category.title()}</p>
        <p>Game Mode: {game_mode.title()}</p>

        {names}

        <br><br>

        <a href="/startgame">
            <button>Start Game</button>
        </a>
    </div>
    """

@app.route("/startgame")
def startgame():
    global assigned_players

    players = []

    for player_name in current_players:
        players.append(Name(player_name))
        
    if selected_category == "categories":
        cat = random.choice(categories)
    else:
        cat = category_map[selected_category]

    if game_mode == "classic":
        give_roles(players, cat)
    else:
        give_roles(players, cat, True)

    assigned_players = players

    buttons = ""

    for i, player in enumerate(players):
        buttons += f"""
        <a href="/role/{i}">
            <button>{player.name}</button>
        </a>
        <br><br>
        """

    return f"""
    {STYLE}
    <h1>Select your name</h1>

    {buttons}
    """

@app.route("/role/<int:player_id>")
def role(player_id):
    player = assigned_players[player_id]

    if player.viewed:
        return f"""
        {STYLE}
        <h1>{player.name}</h1>

        <h2>Role already viewed!</h2>

        <a href="/selectplayer">
            <button>Back</button>
        </a>
        """

    player.viewed = True

    return f"""
    {STYLE}
    <div class="container">
        <h1>{player.name}</h1>

        <h2>{player.role}</h2>

        <br><br>

        <a href="/selectplayer">
            <button>Back to Players</button>
        </a>
    </div>
    """

@app.route("/selectplayer")
def selectplayer():
    buttons = ""

    for i, player in enumerate(assigned_players):
        if not player.viewed:
            buttons += f"""
            <a href="/role/{i}">
                <button>{player.name}</button>
            </a>
            <br><br>
            """

    if buttons == "":
        return f"""
        {STYLE}
        <div class="container">
            <h1>All players have seen their roles!</h1>

            <a href="/newround">
                <button>New Round</button>
            </a>

            <br><br>

            <a href="/newgame">
                <button>New Game</button>
            </a>
            
            <br><br>

            <a href="/endgame">
                <button>End Game</button>
            </a>
        </div>
        """

    return f"""
    {STYLE}
    <h1>Select your name</h1>

    {buttons}
    """

@app.route("/newround")
def newround():
    for player in assigned_players:
        player.viewed = False

    return startgame()

@app.route("/newgame")
def newgame():
    global selected_category
    global current_players
    global assigned_players

    selected_category = None
    current_players = []
    assigned_players = []

    return start()

@app.route("/endgame")
def endgame():
    global selected_category
    global current_players
    global assigned_players

    selected_category = None
    current_players = []
    assigned_players = []

    return f"""
    {STYLE}

    <div class="container">
        <h1>🎉 Thank You For Playing! 🎉</h1>

        <p>We hope you enjoyed Who Is Imposter.</p>

        <br>

        <a href="/">
            <button>Play Again</button>
        </a>
    </div>
    """

if __name__ == "__main__":
    app.run(debug=True)