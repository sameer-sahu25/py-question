"""
Question 187 (Medium): Create a SmartPhone class that inherits camera and
music-player features.

Solution for Python Logic-Building Question Bank
"""


class Camera:
    def take_photo(self):
        print("SmartPhone: captured a photo with the camera.")


class MusicPlayer:
    def play_music(self):
        print("SmartPhone: now playing music.")


class SmartPhone(Camera, MusicPlayer):
    def __init__(self, model):
        self.model = model

    def call(self):
        print(f"{self.model}: making a call.")


if __name__ == "__main__":
    phone = SmartPhone("Pixel")
    phone.call()
    phone.take_photo()   # inherited from Camera
    phone.play_music()   # inherited from MusicPlayer
