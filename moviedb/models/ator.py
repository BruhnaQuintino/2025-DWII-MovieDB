import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, String, ForeignKey
from sqlalchemy.orm import relationship

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Ator(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "ator"

    id = Column(Uuid(as_uuid=True), ForeignKey('pessoa.id'), nullable=False)
    nomeArtistico = Column(String(150), primary_key=True, default=uuid.uuid4)

    atuacoes = relationship("atuacao", back_populates="ator")
