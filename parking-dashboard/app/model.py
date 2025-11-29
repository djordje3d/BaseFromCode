from sqlalchemy import Column, String, DateTime, Numeric, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import MetaData  # MetaData is a container object that keeps together many different features of a database (or multiple databases) being described.
from sqlalchemy.orm import relationship, declarative_base
import uuid
import datetime


# Naming convention for constraints and indexes
convention = {
    "ix": "ix_%(table_name)s_%(column_0_name)s",   # index
    "uq": "uq_%(table_name)s_%(column_0_name)s",   # unique constraint
    "ck": "ck_%(table_name)s_%(constraint_name)s",  # check constraint
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",  # foreign key
    "pk": "pk_%(table_name)s"                      # primary key
}

metadata = MetaData(naming_convention=convention)
Base = declarative_base(metadata=metadata)  # Base class for declarative models.
# SQLAlchemy ORM will use this to map classes to database tables.
# SQLAlchemy is like DBContext u Entity Frameworku u .NET-u C#


class VehicleType(Base):
    __tablename__ = "vehicle_types"

    id = Column(Integer, primary_key=True)
    type = Column(String, unique=True, nullable=False)  # e.g. 'CAR', 'BUS', 'TRUCK'
    rate = Column(Numeric, nullable=False)

    # Reverse relationship: one vehicle type → many tickets
    tickets = relationship("Ticket", back_populates="vehicle_type")


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)  # as_uuid=True omogućava da se UUID tretira kao Python uuid.UUID objekat
    vehicle_registration = Column(String, nullable=False)
    vehicle_type_id = Column(Integer, ForeignKey("vehicle_types.id"), nullable=False)
    entry_time = Column(DateTime, default=datetime.datetime.utcnow)
    exit_time = Column(DateTime, nullable=True)
    bar_code = Column(String, unique=True, nullable=False)
    fee = Column(Numeric, nullable=True)

    # Nova kolona
    status = Column(String, nullable=True)  # npr. 'ACTIVE', 'PAID', 'EXPIRED'

    # Relationship to VehicleType: many tickets → one vehicle type
    vehicle_type = relationship("VehicleType", back_populates="tickets")


class ParkingConfig(Base):
    __tablename__ = "parking_config"

    id = Column(Integer, primary_key=True)
    capacity = Column(Integer, nullable=False)
    default_rate = Column(Numeric, nullable=False)
