from exceptions import *


class Identity:
    def __getitem__(self, index):
        return self.path[index]

class Category:
    def getMetadata(self, name):
        for md in self.metadata:
            if md.name == name:
                return md
        return None
    
    def Validate(self) -> None:
        self.valid = True
        if self.getMetadata("Name") is None:
            self.valid = False
            return
        for md in self.metadata:
            md.Validate()
            if not md.valid:
                self.valid = False

class Artist(Category):
    pass

class Album(Category):
    pass

class Track(Category):
    pass

class Audio(Category):
    pass

class Viewer:

    def __init__(self):
        self.path: list[Category] = []

    @staticmethod
    def getMetadata(path, name):
        for item in reversed(path):
            md = item.getMetadata(name)
            if md: return md
        return None

    @staticmethod
    def getTrackNumber(item) -> int:
        if not item:
            return -1
        
        l = len(item)
        i = -1
        track = item[i]
        if isinstance(track, Audio) and l >= 3:
            i = -3
            track = item[-2]
        elif isinstance(track, Track) and l >= 2:
            i = -2
        else:
            return -1

        album = item[i]
        if not isinstance(album, Album):
            return -1
        
        if track not in album.tracks:
            return -1

        return album.tracks.index(track) + 1

    def getSelectedItem(self):
        if not self.path: return None
        return self.path[-1]

    def selectItem(self, item) -> None:
        if isinstance(item, Category):
            self.path.append(item)

    def getUp(self):
        if not self.path: return
        self.path.pop()
