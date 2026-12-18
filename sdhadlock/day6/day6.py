"""
Advent of Code Day 6!
"""

with open("input6.txt") as input:
    tangled = input.read().splitlines()

class Light:
    def __init__(self, conn1=None, conn2=None, conn3=None, conn4=None):
        self.name
        self.conn1
        self.conn2
        self.conn3
        self.conn4

def le_parser(conn : str):
    end = conn.find("-")
    name = conn[:end]
    guys = conn[(end+1):]
    bruh = []
    bruh = guys.split(",")

    return name, bruh

lights = set()

for connection in tangled:
    parsed = le_parser(connection)
    name = parsed[0]
    sub_con = parsed[1]
    for con in sub_con: