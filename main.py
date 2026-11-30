from exceptions import *

class Category:
    def getMetadata(self, name):
        for md in self.metadata:
            if md.name == name:
                return md
        return None

class Viewer:
    path = []

    @staticmethod
    def getMetadata(path, name):
        i = -1
        l = len(path)
        while -i < l:
            md = path[i].getMetadata(name)
            if md: return md
            i -= 1
        return None

    def getSelectedItem(self, ):
        if not path: return None
        return path[-1]

    def browseItem(self, item) -> None:
        if item is Category:
            path.append(item)
