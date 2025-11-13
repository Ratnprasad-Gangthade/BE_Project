from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database.session import Base

class Ship(Base):
    __tablename__ = "ships"

    id = Column(Integer, primary_key=True, index=True)
    ship_id = Column(String, unique=True, index=True)
    capacity = Column(Float)
    earliest_available_date = Column(DateTime)
    current_port = Column(String)
    destination_port = Column(String)
    previous_cargo = Column(String)

class Oil(Base):
    __tablename__ = "oils"

    id = Column(Integer, primary_key=True, index=True)
    oil_id = Column(String, unique=True, index=True)
    label = Column(String)
    available_volume = Column(Float)
    source_port = Column(String)

class Contract(Base):
    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(String, unique=True, index=True)
    pdf_path = Column(String)
    penalty_clause = Column(String)

class PenaltyReport(Base):
    __tablename__ = "penalty_reports"

    id = Column(Integer, primary_key=True, index=True)
    ship_id = Column(String, ForeignKey("ships.ship_id"))
    contract_id = Column(String, ForeignKey("contracts.contract_id"))
    delay_days = Column(Integer)
    penalty_amount = Column(Float)
    weather_info = Column(String)
    port_info = Column(String)

class ShipAssignment(Base):
    __tablename__ = "ship_assignments"

    id = Column(Integer, primary_key=True, index=True)
    ship_id = Column(String, ForeignKey("ships.ship_id"))
    oil_id = Column(String, ForeignKey("oils.oil_id"))
    assignment_date = Column(DateTime)
    status = Column(String)
