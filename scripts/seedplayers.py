import sqlite3
import os
import argparse
import csv

def load_entries_from_csv(path: str) -> list[tuple]:
    with open(path, "r", newline="") as f:
        entries = csv.reader(f, delimiter=",", quotechar="\"")
        listEntries = []
        for entry in entries:
            listEntries.append(tuple(entry))
        f.close()
    return listEntries

def add_test_entry(entry: tuple) -> None:
    cursor.execute("INSERT INTO playerlist (discord_uid, username, country, mbti, action_points, range, lives, isAlive, current_X, current_y) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);", entry)

def create_db():
    cursor.execute("""CREATE TABLE IF NOT EXISTS playerlist (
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

parser = argparse.ArgumentParser(prog="SQLite Test Script - Insert Test Users", description="Use this to test if specific users can do their specific moves")
parser.add_argument("-f", "--file", action="store", nargs=1)
parser.add_argument("-o", "--output", action="store", nargs=1)
parser.add_argument("-e", "--entry", action="store", nargs="*")
parser.add_argument("-d", "--delete", action="store", nargs=1)
arguments = parser.parse_args()

if arguments.file and arguments.output:
    entries = load_entries_from_csv(path=arguments.file[0])
    print(f"Loaded entries from {arguments.file[0]}.") 
    con = sqlite3.connect(arguments.output[0])
    cursor = con.cursor()
    create_db()
    for entry in entries:
        if len(entry) == 0:
            continue
        else:
            add_test_entry(entry)
    con.commit()
    print(f"Done! Outputted at db: {arguments.output[0]}.")
elif arguments.entry and arguments.output:
    con = sqlite3.connect(arguments.output[0])
    cursor = con.cursor()
    create_db()
    add_test_entry(tuple(arguments.entry))
    print(f"Done! Outputted at db: {arguments.output[0]}.")
elif arguments.delete:
    os.remove(arguments.delete[0])
    print(f"Done! Removed db: {arguments.delete[0]}.")


