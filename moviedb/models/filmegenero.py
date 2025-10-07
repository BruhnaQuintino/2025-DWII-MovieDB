import uuid

from flask_login import UserMixin
from sqlalchemy import Column, Uuid, Boolean

from models.mixins import BasicRepositoryMixin
from moviedb import db


class Filmegenero(db.Model, BasicRepositoryMixin, UserMixin):
    __tablename__ = "filmegenero"
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    principal = Column(Boolean, nullable=False, default=False)