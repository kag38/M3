import pytest

from main import Category, Artist, Album, Track, Audio, Viewer
from metadata import Name, Duration


def make_category(cls=Category, name="Test"):
    item = cls()
    item.metadata = []

    md = Name()
    md.value = name
    item.metadata.append(md)

    return item


def make_album_with_tracks(count=3):
    album = make_category(Album)
    album.tracks = [
        make_category(Track, f"Track {i}")
        for i in range(count)
    ]
    return album


# Category

def test_get_metadata():
    category = make_category()
    assert category.getMetadata("Name") is category.metadata[0]


def test_get_missing_metadata():
    category = make_category()
    assert category.getMetadata("Cover") is None


def test_validate_category():
    category = make_category()
    category.Validate()

    assert category.valid is True


def test_validate_category_without_name():
    category = Category()
    category.metadata = []
    category.Validate()

    assert category.valid is False


def test_validate_category_with_invalid_metadata():
    category = make_category()

    duration = Duration()
    duration.value = -1.0
    category.metadata.append(duration)

    category.Validate()

    assert category.valid is False


# Viewer

def test_get_selected_item_empty():
    viewer = Viewer()
    assert viewer.getSelectedItem() is None


def test_select_item():
    viewer = Viewer()
    artist = make_category(Artist)

    viewer.selectItem(artist)

    assert viewer.getSelectedItem() is artist


def test_select_non_category():
    viewer = Viewer()
    viewer.selectItem("Not a category")

    assert viewer.getSelectedItem() is None


def test_get_up():
    viewer = Viewer()
    artist = make_category(Artist)
    viewer.selectItem(artist)

    viewer.getUp()

    assert viewer.getSelectedItem() is None


def test_get_up_empty():
    viewer = Viewer()
    viewer.getUp()

    assert viewer.getSelectedItem() is None


# Viewer metadata

def test_get_metadata_from_current_item():
    artist = make_category(Artist)
    album = make_category(Album)

    result = Viewer.getMetadata([artist, album], "Name")

    assert result is album.metadata[0]


def test_get_metadata_from_parent():
    artist = make_category(Artist)
    album = Album()
    album.metadata = []

    result = Viewer.getMetadata([artist, album], "Name")

    assert result is artist.metadata[0]


# Track number

def test_track_number():
    album = make_album_with_tracks()

    assert Viewer.getTrackNumber([album, album.tracks[0]]) == 1
    assert Viewer.getTrackNumber([album, album.tracks[1]]) == 2
    assert Viewer.getTrackNumber([album, album.tracks[2]]) == 3


def test_track_number_from_audio():
    album = make_album_with_tracks()
    track = album.tracks[1]
    audio = make_category(Audio)

    assert Viewer.getTrackNumber([album, track, audio]) == 2


def test_track_number_empty_path():
    assert Viewer.getTrackNumber([]) == -1


def test_track_number_invalid_path():
    track = make_category(Track)

    assert Viewer.getTrackNumber([track]) == -1


def test_track_not_in_album():
    album = make_album_with_tracks()
    another_track = make_category(Track)

    assert Viewer.getTrackNumber([album, another_track]) == -1
