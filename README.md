# Farming Simulator

## What is the game about?
Currently the game is a 2D isometric game where you can move and access the shop. Later on you will also be able to grow crops.

I made this game because making an Isometric game was a dream of mine and games like HayDay really caught my attention. 

# WEEK 7 addition
What did I add in Week 7?
Ans: I added the core mechanics of the game in week 7 such as planting, tilling, growing the crops and much more.

The game finally reflects its glory of farming. You can buy, grow and sell crops. Some mechanics are still underdevelopment and will be added in future iteration of this game. Till then! ( pun intended :> )

## screenshot of the game:
![Farm game photo](images/farm.png)
![Farm updated photo](images/farm_2.png)


## Run on Web Browser

https://zeta-samuel.github.io/Farming-Simulator/

## Run on desktop

```powershell
python -m pip install -r requirements.txt
python main.py
```

## Run in a browser with pygbag

```powershell
python run_web.py
```

Open the local URL printed by pygbag (usually `http://localhost:8000`) in a
modern browser. Pygbag packages the game's map, tilesets, and animation assets
from this project folder. The launcher removes a stale BrowserFS script from
pygbag's default page template that otherwise causes the browser to remain on
"Loading, please wait ...".

## Features

Player animation along with collision detection and a cool shop where you can buy and sell crops.

## Shop

The shop opens with **E** when you are near the chicken coop. Buy items on the
left; click **Sell** beside an item in your inventory to sell one unit. Wheat
crops sell for 10 coins, tomatoes for 20, and seeds can be sold back at a lower
price. A sell button appears when that item is in your inventory.


## HOW TO PLAY (updated)
W / A / S / D or arrow keys - move
Q - swing axe
E - swing hoe (or open the shop when near it)
1 / 2 - choose wheat or tomato seeds
F - plant a seed    G - harvest a grown crop
Z - show / hide your info bar    Esc - close windows

Buy seeds at the shop and grow crops to sell them and earn coins.

## NOTE
You can access 'how to play' directly from game by clicking on the book icon

## Any additional features looking for?
I will continue making this game and make a polished version very soon!

# Use of AI?
Though I hate to admit, features like dynamically changing the grass tile to tilled dirt required in-depth documentation on py.tmx which was really hard to find. But I assure you, usage of was kept as minimum as possible for this project.