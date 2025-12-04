from MusicProject.db import BaseModel
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship


# Create your models here.
class Album(BaseModel):
    __tablename__ = 'albums'

    id = Column(
        Integer,
        primary_key=True,
    )
    album_name = Column(
        String(30),
        nullable=False,
    )
    image_url = Column(
        String,
        nullable=False,
    )
    price = Column(
        Float,
        nullable=False,
    )

    songs = relationship('Song', back_populates='albums', cascade='all, delete-orphan')

class Song(BaseModel):
    __tablename__ = 'songs'

    id = Column(
        Integer,
        primary_key=True,
    )

    song_name = Column(
        String(),
    )

    album_id = Column(Integer, ForeignKey('albums.id'), nullable=False)
    album = relationship(Album, back_populates='songs')
