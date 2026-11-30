from exceptions import *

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
            md.validate()
            if not md.valid:
                self.valid = False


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

    def getSelectedItem(self):
        if not self.path: return None
        return self.path[-1]

    def selectItem(self, item) -> None:
        if isinstance(item, Category):
            self.path.append(item)

    def getUp(self):
        if not self.path: return
        self.path.pop()
