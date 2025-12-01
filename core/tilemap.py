# core/tilemap.py 
# Goal of tilemap is to handle the rendering saving and loading
import pygame
import json

class TileMap:
    def __init__(self, width, height, tile_width=64, tile_height=32):
        self.width = width
        self.height = height
        self.tile_width = tile_width
        self.tile_height =tile_height

        # 2D Array for our tile codes (0=floor 1=walls)
        self.tiles = [[0 for _ in range(width)] for _ in range(height)]

        # Links for doors/entrances/exits
        self.links= []

    def iso_coords(self, x, y):
        sx = (x - y) * (self.tile_width // 2)
        sy = (x + y) * (self.tile_height // 2)
        return sx, sy
    
    def set_tile(self, x, y, value):
        # place a tile code at grid location
        self.tiles[y][x] = value

    def add_link(self, x, y, target, type="door"):
        # Add a link for door entrance exit to another map file
        self.links.append({"type": type, "x": x, "y": y, "target": target})

    def save(self, filename):
        # Save both tiles + links to JSON
        data = {"tiles": self.tiles, "links": self.links}
        with open(filename, "w") as f:
            json.dump(data, f)

    def load(self, filename):
        # Load tiles + links from JSON
        with open(filename, "r") as f:
            data = json.load(f)
        self.tiles = data["tiles"]
        self.links = data.get("links", [])

    def draw(self, surface, offset_x=400, offset_y=100):
    # Render grid in isometric diamonds
        for y in range(self.height):
            for x in range(self.width):
                sx, sy = self.iso_coords(x, y)
                sx += offset_x
                sy += offset_y

                # Pick color based on tile type
                tile = self.tiles[y][x]
                if tile == 0: color = (100,200,100)   # Floor
                elif tile == 1: color = (150,75,0)    # Wall
                elif tile == 2: color = (200,200,50)  # Door
                elif tile == 3: color = (200,50,200)  # NPC Spawn
                elif tile == 4: color = (50,200,200)  # Entrance
                elif tile == 5: color = (200,50,50)   # Exit
                else: color = (100,100,100)           # Unknown

                # Define diamond polygon points
                poly = [
                    (sx, sy),
                    (sx + self.tile_width//2, sy + self.tile_height//2),
                    (sx, sy + self.tile_height),
                    (sx - self.tile_width//2, sy + self.tile_height//2)
                ]

                # Fill polygon
                pygame.draw.polygon(surface, color, poly)

                # Draw outline (gridline) in black
                pygame.draw.polygon(surface, (0,0,0), poly, 1)
