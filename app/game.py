from PIL import Image
from random import randint
import database
import datetime
from uuid import uuid4
from os import path

class Game:
    def __init__(self, dbPath: str, playerCount: int, resourcePath: str):
        self.gridSize: int = round((playerCount/17)*15)+1 # Adapts size for larger playercounts or smaller playercounts.
        print(f"Game: Grid size set to {self.gridSize}.")
        self.grid = [[0 for _ in range(self.gridSize)] for _ in range(self.gridSize)]
        self.database = database.Database(dbPath)
        self.database.setup_db()
        self.resourcePath = resourcePath
     
    def return_move(self, position: tuple[int, int], direction: str) -> tuple[int, int] | None:
        if direction == "UP" and not position[1]-1 < 0:
            return (position[0], position[1]-1)
        elif direction == "DOWN" and not position[1]+1 > self.gridSize-1:
            return (position[0], position[1]+1)
        elif direction == "LEFT" and not position[0]-1 < 0:
            return (position[0]-1, position[1])
        elif direction == "RIGHT" and not position[0]+1 > self.gridSize-1:
            return (position[0]+1, position[1])
        else:
            return None
    # On game start
    def randomise_positions(self) -> None:
        result = self.database.cursor.execute("SELECT discord_uid FROM playerlist;")
        players = result.fetchall()
        for _, uid in enumerate(players):
            self.database.update_player_position(position=(randint(0, self.gridSize-1), randint(0, self.gridSize-1)), userID=uid[0])
    
    def import_resources(self) -> None:
        self.empty = Image.open(self.resourcePath+"/empty.png")
        self.red = Image.open(self.resourcePath+"/red.png")
    
    def _render_grid(self) -> None:
        pass 
    def render_move_grid(self) -> None:
        pass
    
    def render_public_grid(self) -> None:
        positions = self.database.get_positions()
        print(positions)
        mapImage = Image.new(mode="RGBA", size=(self.empty.size[0]*self.gridSize, self.empty.size[1]*self.gridSize))
        print(mapImage.size)
        for x in range(self.gridSize):
            for y in range(self.gridSize):
                if (x, y) in positions:
                    print(f"{x}, {y}")
                    mapImage.paste(self.red, (x*self.empty.size[0], y*self.empty.size[1]))
                else:
                    mapImage.paste(self.empty, (x*self.empty.size[0], y*self.empty.size[1]))
            print(f"{x+1} looped.")
        mapImage.save(f"{path.dirname(__file__)}/maps/{datetime.datetime.today().strftime("%d-%m-%Y_%H:%M:%S")}_{uuid4().hex}.png")



