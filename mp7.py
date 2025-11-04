class PlaylistIterator:
    def __init__(self, songs):
        self.songs = songs
        self.index = 0  # Start with the first song

    def __iter__(self):
        return self

    def __next__(self):
        # If we reach the end, loop back to start
        if self.index >= len(self.songs):
            self.index = 0  # Restart from the first song

        # Get the current song
        song = self.songs[self.index]
        print(f"▶️ Now playing: {song}")
        self.index += 1  # Move to the next song
        return song

    def prev(self):
        # Move one song back (loop if at start)
        self.index = (self.index - 2) % len(self.songs)
        song = self.songs[self.index]
        print(f"⏪ Now playing: {song}")
        self.index += 1
        return song
# Create a playlist
playlist = ["Shape of You", "Believer", "Faded", "Perfect", "Senorita"]

# Initialize the iterator
player = PlaylistIterator(playlist)

# Play songs using next()
next(player)   # ▶️ Now playing: Shape of You
next(player)   # ▶️ Now playing: Believer
next(player)   # ▶️ Now playing: Faded

# Go back to previous song
player.prev()  # ⏪ Now playing: Believer

# Continue playing
next(player)   # ▶️ Now playing: Faded
next(player)   # ▶️ Now playing: Perfect
next(player)   # ▶️ Now playing: Senorita
next(player)   # ▶️ Now playing: Shape of You  (loops back)
