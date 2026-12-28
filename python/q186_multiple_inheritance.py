"""
Question 186 (Easy): Create two parent classes with separate methods and inherit
both.

Solution for Python Logic-Building Question Bank
"""


class Camera:
    def take_photo(self):
        print("Taking a photo.")


class MusicPlayer:
    def play_music(self):
        print("Playing music.")


# Multiple inheritance: SmartDevice gets methods from both parents.
class SmartDevice(Camera, MusicPlayer):
    pass


if __name__ == "__main__":
    device = SmartDevice()
    device.take_photo()   # from Camera
    device.play_music()   # from MusicPlayer
