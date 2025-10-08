import uuid


from flask_login import UserMixin
from sqlalchemy import Column, Uuid, String
from sqlalchemy.orm import relationship

from moviedb.models.mixins import BasicRepositoryMixin
from moviedb import db


class Sexo(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "sexo"

    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(100), nullable=False)

    pessoas = relationship("pessoa", back_populates="sexo")





