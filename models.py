from datetime import datetime

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Stock(Base):
    __tablename__ = 'stock'
    id: Mapped[int] = mapped_column(primary_key=True)
    available: Mapped[int]


class EquipmentRequest(Base):
    __tablename__ = 'request'
    id: Mapped[int] = mapped_column(primary_key=True)
    requested: Mapped[int]
    allocated: Mapped[int] = mapped_column(default=0)
    create_date: Mapped[datetime] = mapped_column(default=datetime.now)
