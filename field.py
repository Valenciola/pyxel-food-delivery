import pyxel

TILES = {

}

class App:
    def __init__(self):
        pyxel.init(160, 120) # This is the viewport I wanted, specified (width, height)
        pyxel.load("assets.pyxres")

        self.player_x = 64 # Sprite coords
        self.player_y = 64

        self.scroll_x = 0 # Camera coords
        self.scroll_y = 0

        pyxel.run(self.update, self.draw)

    def update(self):
        # Arrow key controls
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.player_x += 2
        if pyxel.btn(pyxel.KEY_LEFT):
            self.player_x -= 2
        if pyxel.btn(pyxel.KEY_UP):
            self.player_y -= 2
        if pyxel.btn(pyxel.KEY_DOWN):
            self.player_y += 2

        # Scroll controls, clamps at edges
        self.scroll_x = max(0, self.player_x - 64)
        self.scroll_y = max(0, self.player_y - 64)

        map_width_px = pyxel.tilemaps[0].width * 8 # Convert tiles to pixel heights (pain)
        map_height_px = pyxel.tilemaps[0].height * 8

        # Clamp player when the tilemap clamps
        self.player_x = max(0, min(self.player_x, map_width_px - 8))
        self.player_y = max(0, min(self.player_y, map_height_px - 8))

        tile_x = self.player_x // 8
        tile_y = self.player_y // 8
        tile_index = pyxel.tilemaps[0].pget(tile_x, tile_y)
        print(tile_index)

    def draw(self):
        pyxel.cls(0)
        pyxel.camera(self.scroll_x, self.scroll_y) # Controls the camera movement
        pyxel.bltm(self.scroll_x, self.scroll_y, 0, self.scroll_x, self.scroll_y, pyxel.width, pyxel.height) # Controls tilemap draw
        pyxel.rect(self.player_x, self.player_y, 8, 8, 9) # Controls sprite draw (rectangle for now)

App()