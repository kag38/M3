from metadata import *
from abstract import *


class Category(MetadataContainer, Validatable):
    def getMetadata(self, name: str) -> Metadata | None: ...


class Artist(Category):
    albums: list[Album]

class Album(Category):
    artists: list[Artist]
    tracks: list[Track]


class Track(Category):
    albums: list[Album]
    recordings: list[Audio]

class Audio(Category):
    metadata: list[AudioMetadata]




class Catalog:
    artists: list[Artist] = []
    albums: list[Album] = []
    tracks: list[Track] = []

class Identity:
    path: list[Category]

    @overload
    def __getitem__(self, index: int) -> Category: ...

    @overload
    def __getitem__(self, index: slice) -> list[Category]: ...

    def __getitem__(self, index: int | slice) -> Category | list[Category]: ...

class Viewer:
    path: Identity

    @staticmethod
    def getMetadata(path: Identity, name: str) -> Metadata | None: ...
    @staticmethod
    def getTrackNumber(item: Identity) -> int: ...

    def getSelectedItem(self) -> Category: ...

    def selectItem(self, item: Identity) -> None: ...
    def getUp(self) -> None: ...
