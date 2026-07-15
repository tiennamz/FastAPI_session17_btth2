from sqlalchemy import Column, String, Integer, ForeignKey, DateTime, Table
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

patient_medication = Table(
    "patient_medication",
    Base.metadata,
    Column("patient_id", Integer, ForeignKey("patients.id"), primary_key=True),
    Column("medication_id", Integer, ForeignKey("medications.id"), primary_key=True)    
    
)



class DoctorModel(Base):
    __tablename__ = 'doctors'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    specialty = Column(String(50))
    
    patients = relationship(
        "PatientModel",
        back_populates="doctor",
        uselist=True
    )
    
class PatientModel(Base):
    __tablename__ = 'patients'
    id = Column(Integer, primary_key=True)
    patient_code = Column(String(50), unique=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    
    doctor =  relationship(
        "DoctorModel",
        back_populates="patients",
        uselist=False
    )
    
    insurance = relationship(
        "InsuranceModel",
        back_populates="patient",
        uselist=False
    )
    
    medications = relationship(
        "MedicationModel",
        back_populates="patients",
        secondary=patient_medication
    )
    
class InsuranceModel(Base):
    __tablename__ = 'insurances'
    id = Column(Integer, primary_key=True)
    insurance_number = Column(String(50), unique=True)
    expiry_date = Column(DateTime)
    patient_id = Column(Integer, ForeignKey("patients.id"), unique=True)
    
    patient = relationship(
        "PatientModel",
        back_populates="insurance",
        uselist=False
    )
    
    
class MedicationModel(Base):
    __tablename__ = 'medications'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    
    patients = relationship(
        "PatientModel",
        back_populates="medications",
        secondary=patient_medication
    )



