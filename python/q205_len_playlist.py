"""
Question 205 (Medium): Implement __len__() for a Playlist class.

Solution for Python Logic-Building Question Bank
"""


class Playlist:
    def __init__(self, songs=None):
        self.songs = list(songs) if songs else []

    def add(self, song):
        self.songs.append(song)

    def __len__(self):
        # Lets len(playlist) return the number of songs.
        return len(self.songs)


if __name__ == "__main__":
    pl = Playlist(["Song A", "Song B"])
    print("len(playlist) =", len(pl))  # uses __len__
    pl.add("Song C")
    print("After adding a song:", len(pl))
    print("bool(playlist) is", bool(pl), "(non-empty -> truthy)")
