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

class Viewer:

    def __init__(self):
        self.path: list[Category] = []

    @staticmethod
    def getMetadata(path, name):
        i = -1
        l = len(path)
        while -i < l:
            md = path[i].getMetadata(name)
            if md: return md
            i -= 1
        return None

    @staticmethod
    def getTrackNumber(item) -> int:
        if not item: return -1
        l = len(item)
        i = -1
        track = item[i]
        if isinstance(track, Audio) and l >= 3:
            i = -3
        elif isinstance(track, Track) and l >= 2:
            i = -2
        else:
            return -1
        
        return item[i].index(track) if track in item[i].index(track) else -1

    def getSelectedItem(self):
        if not self.path: return None
        return self.path[-1]

    def selectItem(self, item) -> None:
        if isinstance(item, Category):
            self.path.append(item)

    def getUp(self):
        if not self.path: return
        self.path.pop()
