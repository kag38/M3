from datetime import datetime
from abstract import *
from exceptions import *
from pathlib import Path

SupportedFormats = [
    "MP3",
    "FLAC",
    "OGG",
    "AAC",
    "WAV",
    "OPUS",
    "M4A",
    "AIFF",
    "ALAC",
    "WEBM",
    "PCM",
    "S32LE",
    "S24LE",
    "S16LE"
]


class Metadata(Validatable):
    name: str = ""
    value = None

    def Validate(self) -> None:
        self.valid = self.name != "" and self.value is not None

class Name(Metadata):
    name = "Name"
    value: str

    def Validate(self) -> None:
        self.valid = self.name != "" and self.value is not None and self.value != ""

class Cover(Metadata):
    name: str = "Cover"
    value: Path

    def Validate(self) -> None:
        self.valid = self.name != "" and self.value is not None and self.value.is_file()



class ReleaseDate(Metadata):
    name: str = "Release Date"
    value: datetime


class AudioMetadata(Metadata):
    pass

class Recording(AudioMetadata):
    name: str = "__recording"
    value: Path

    def Validate(self) -> None:
        self.valid = self.name != "" and self.value is not None and self.value.is_file()

class Format(AudioMetadata):
    name: str = "File Format"
    value: str

    def Validate(self) -> None:
        self.valid = self.value and self.value in SupportedFormats
        if not self.valid:
            raise InvalidFormatError

class Duration(AudioMetadata):
    name: str = "Track Duration"
    value: float

    def Validate(self) -> None:
        self.valid = self.name != "" and self.value is not None and self.value >= 0.0

class Lyrics(AudioMetadata):
    name: str = "Lyrics"
    value: str

class MetadataContainer:
    metadata: list[Metadata]

    def __init__(self):
        self.metadata = []
