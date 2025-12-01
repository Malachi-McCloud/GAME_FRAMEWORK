# tools/map_editor.py
# Purpose: GUI allowing us to click and place tiles building the map

import pygame
from core.tilemap import TileMap

pygame.init()
screen = pygame.display.set_mode((1200, 800), pygame.RESIZABLE)
clock = pygame.time.Clock()

tilemap = TileMap(30, 30, tile_width=64, tile_height=32)

# gui tools for the map editor

# Tile types label, code, color
palette = {
    "Floor": (0, (100,200,100)),
    "Wall": (1, (150,75,0)),
    "Door": (2, (200,200,50)),
    "Spawn": (3, (200,50,200)),
    "Entrance": (4, (50,200,200)),
    "Exit": (5, (200,50,50))
}

# Creation of clickable rectangles for palette
buttons = []
font = pygame.font.SysFont(None, 24)
x_offset = 10

# Camera set:
camera_x, camera_y = 0, 0   # start centered
camera_speed = 20           # pixels per key press

for label, (code, color) in palette.items():
    rect = pygame.Rect(x_offset, 10, 80, 30)
    buttons.append((rect, code, label, color))
    x_offset += 90

running = True
selected_tile = 1

while running:
    # Event Handling --------------------------------------------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()

            # First check for if one of our tile palette buttons are clicked
            for rect, code, label, color in buttons:
                if rect.collidepoint(mx, my):
                    selected_tile = code
                    print(f"Selected tile: {label}")
                    break
            else:
                # Otherwise place the tile on grid
                for y in range(tilemap.height):
                    for x in range(tilemap.width):
                        sx, sy = tilemap.iso_coords(x,y)
                        sx += 400 + camera_x
                        sy += 100 + camera_y
                        poly = [
                            (sx, sy),
                            (sx + tilemap.tile_width//2, sy + tilemap.tile_height//2),
                            (sx, sy + tilemap.height),
                            (sx - tilemap.tile_width//2, sy + tilemap.tile_height//2)
                        ]
                        if pygame.draw.polygon(screen, (0,0,0), poly, 1).collidepoint(mx, my):
                            tilemap.set_tile(x, y, selected_tile)
                            if selected_tile in [2,4,5]:
                                type_map = {2:"door", 4:"entrance", 5:"exit"}
                                tilemap.add_link(x, y, "placeholder.json", type=type_map[selected_tile])
                                print(f"Added {type_map[selected_tile]} at ({x}, {y}) -> placeholder.json")
                            break

        elif event.type == pygame.KEYDOWN:
            # Save / Load
            if event.key == pygame.K_s:
                tilemap.save("maps/test.json")
                print("Map saved to maps/test.json")
            elif event.key == pygame.K_l:
                tilemap.load("maps/test.json")
                print("Map loaded from maps/test.json")

            # Camera movement
            elif event.key == pygame.K_LEFT:
                camera_x += camera_speed
            elif event.key == pygame.K_RIGHT:
                camera_x -= camera_speed
            elif event.key == pygame.K_UP:
                camera_y += camera_speed
            elif event.key == pygame.K_DOWN:
                camera_y -= camera_speed

    # Drawing-------------------------------------------------------------------------------
    screen.fill((30, 30, 30))

    # Draw tile palette buttons
    for rect, code, label, color in buttons:
        pygame.draw.rect(screen, color, rect)
        text = font.render(label, True, (0,0,0))
        screen.blit(text, (rect.x + 5, rect.y + 5))

    # Draw Grid with camera offset
    tilemap.draw(screen, offset_x=400+camera_x, offset_y=100+camera_y)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
