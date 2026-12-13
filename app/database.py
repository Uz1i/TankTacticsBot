import sqlite3

class Database:
    def __init__(self, db: str) -> None:
        self.con = sqlite3.connect(db)
        self.cursor = self.con.cursor()

    def setup_db(self) -> None:
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS playerlist (
                            idx INTEGER PRIMARY KEY AUTOINCREMENT,
                            discord_uid INTEGER NOT NULL,
                            username VARCHAR(25) NOT NULL,
                            country VARCHAR(50) NOT NULL,
                            mbti CHAR(4) NOT NULL,
                            action_points INTEGER,
                            range INTEGER,
                            lives INTEGER,
                            isAlive BOOLEAN,
                            current_X INTEGER,
                            current_y INTEGER
                            );""")
    
    def get_player_position(self, userID: int) -> tuple[int, int]:
        result = self.cursor.execute("SELECT current_X, current_y FROM playerlist WHERE discord_uid = ?", (userID,))
        position = result.fetchone()
        return position

    def get_positions(self) -> list[tuple]:
        result = self.cursor.execute("SELECT current_X, current_y FROM playerlist;")
        positions = result.fetchall()
        return positions
    
    def update_player_position(self, position: tuple[int, int], userID: int) -> None:
        self.cursor.execute("UPDATE playerlist SET current_X = ?, current_y = ? WHERE discord_uid = ?;", position+(userID,))
