class Camera:
    """Kamera vertikal. Gambar semua objek dunia pada posisi y - camera_y."""
    def __init__(self, screen_height, world_height):
        self.screen_height=screen_height
        self.world_height=world_height
        self.y=max(0,world_height-screen_height)
    def update(self,target):
        wanted=target.centery-self.screen_height//2
        self.y=max(0,min(self.world_height-self.screen_height,wanted))
    def apply(self,rect):
        return rect.move(0,-round(self.y))
