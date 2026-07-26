from sqlalchemy import Column, Integer, String, DateTime, Date, ForeignKey, Boolean, CHAR, DECIMAL, Text
from sqlalchemy.orm import relationship
from app.models.base import Base

class State(Base):
    __tablename__ = "state"
    StateID = Column(Integer, primary_key=True, index=True)
    StateName = Column(String, nullable=False)
    NationalityID = Column(Integer)
    Active = Column(Boolean, default=True)

class District(Base):
    __tablename__ = "district"
    DistrictID = Column(Integer, primary_key=True, index=True)
    DistrictName = Column(String, nullable=False)
    StateID = Column(Integer, ForeignKey("state.StateID"))
    Active = Column(Boolean, default=True)

class UnitType(Base):
    __tablename__ = "unit_type"
    UnitTypeID = Column(Integer, primary_key=True, index=True)
    UnitTypeName = Column(String, nullable=False)
    CityDistState = Column(String)

class Unit(Base):
    __tablename__ = "unit"
    UnitID = Column(Integer, primary_key=True, index=True)
    UnitName = Column(String, nullable=False)
    TypeID = Column(Integer, ForeignKey("unit_type.UnitTypeID"))
    ParentUnit = Column(Integer, ForeignKey("unit.UnitID"), nullable=True)
    NationalityID = Column(Integer)
    StateID = Column(Integer, ForeignKey("state.StateID"))
    DistrictID = Column(Integer, ForeignKey("district.DistrictID"))
    Active = Column(Boolean, default=True)

class Rank(Base):
    __tablename__ = "rank"
    RankID = Column(Integer, primary_key=True, index=True)
    RankName = Column(String, nullable=False)
    Hierarchy = Column(Integer)
    Active = Column(Boolean, default=True)

class Designation(Base):
    __tablename__ = "designation"
    DesignationID = Column(Integer, primary_key=True, index=True)
    DesignationName = Column(String, nullable=False)
    Active = Column(Boolean, default=True)
    SortOrder = Column(Integer)

class Employee(Base):
    __tablename__ = "employee"
    EmployeeID = Column(Integer, primary_key=True, index=True)
    DistrictID = Column(Integer, ForeignKey("district.DistrictID"))
    UnitID = Column(Integer, ForeignKey("unit.UnitID"))
    RankID = Column(Integer, ForeignKey("rank.RankID"))
    DesignationID = Column(Integer, ForeignKey("designation.DesignationID"))
    KGID = Column(String, nullable=True)
    FirstName = Column(String, nullable=False)
    EmployeeDOB = Column(Date)
    GenderID = Column(Integer)
    BloodGroupID = Column(Integer)
    PhysicallyChallenged = Column(Boolean, default=False)
    AppointmentDate = Column(Date)

class Court(Base):
    __tablename__ = "court"
    CourtID = Column(Integer, primary_key=True, index=True)
    CourtName = Column(String, nullable=False)
    DistrictID = Column(Integer, ForeignKey("district.DistrictID"))
    StateID = Column(Integer, ForeignKey("state.StateID"))
    Active = Column(Boolean, default=True)

class CaseCategory(Base):
    __tablename__ = "case_category"
    CaseCategoryID = Column(Integer, primary_key=True, index=True)
    LookupValue = Column(String, nullable=False)

class GravityOffence(Base):
    __tablename__ = "gravity_offence"
    GravityOffenceID = Column(Integer, primary_key=True, index=True)
    LookupValue = Column(String, nullable=False)

class CrimeHead(Base):
    __tablename__ = "crime_head"
    CrimeHeadID = Column(Integer, primary_key=True, index=True)
    CrimeGroupName = Column(String, nullable=False)
    Active = Column(Boolean, default=True)

class CrimeSubHead(Base):
    __tablename__ = "crime_sub_head"
    CrimeSubHeadID = Column(Integer, primary_key=True, index=True)
    CrimeHeadID = Column(Integer, ForeignKey("crime_head.CrimeHeadID"))
    CrimeHeadName = Column(String, nullable=False)
    SeqID = Column(Integer)

class CaseStatusMaster(Base):
    __tablename__ = "case_status_master"
    CaseStatusID = Column(Integer, primary_key=True, index=True)
    CaseStatusName = Column(String, nullable=False)

class Act(Base):
    __tablename__ = "act"
    ActCode = Column(String, primary_key=True, index=True)
    ActDescription = Column(String)
    ShortName = Column(String)
    Active = Column(Boolean, default=True)

class Section(Base):
    __tablename__ = "section"
    # Note: To adhere strictly, we might need a composite key or autoincrement ID, but the ER says ActCode is FK here.
    # The ER doesn't define a PK for section clearly, assuming SectionCode is PK along with ActCode.
    id = Column(Integer, primary_key=True, autoincrement=True)
    ActCode = Column(String, ForeignKey("act.ActCode"))
    SectionCode = Column(String, nullable=False)
    SectionDescription = Column(String)
    Active = Column(Boolean, default=True)

class CasteMaster(Base):
    __tablename__ = "caste_master"
    caste_master_id = Column(Integer, primary_key=True, index=True)
    caste_master_name = Column(String, nullable=False)

class ReligionMaster(Base):
    __tablename__ = "religion_master"
    ReligionID = Column(Integer, primary_key=True, index=True)
    ReligionName = Column(String, nullable=False)

class OccupationMaster(Base):
    __tablename__ = "occupation_master"
    OccupationID = Column(Integer, primary_key=True, index=True)
    OccupationName = Column(String, nullable=False)

# MAIN TABLES
class CaseMaster(Base):
    __tablename__ = "case_master"
    CaseMasterID = Column(Integer, primary_key=True, index=True)
    CrimeNo = Column(String, nullable=False)
    CaseNo = Column(String, nullable=False)
    CrimeRegisteredDate = Column(Date)
    PolicePersonID = Column(Integer, ForeignKey("employee.EmployeeID"))
    PoliceStationID = Column(Integer, ForeignKey("unit.UnitID"))
    CaseCategoryID = Column(Integer, ForeignKey("case_category.CaseCategoryID"))
    GravityOffenceID = Column(Integer, ForeignKey("gravity_offence.GravityOffenceID"))
    CrimeMajorHeadID = Column(Integer, ForeignKey("crime_head.CrimeHeadID"))
    CrimeMinorHeadID = Column(Integer, ForeignKey("crime_sub_head.CrimeSubHeadID"))
    CaseStatusID = Column(Integer, ForeignKey("case_status_master.CaseStatusID"))
    CourtID = Column(Integer, ForeignKey("court.CourtID"))

class ComplainantDetails(Base):
    __tablename__ = "complainant_details"
    ComplainantID = Column(Integer, primary_key=True, index=True)
    CaseMasterID = Column(Integer, ForeignKey("case_master.CaseMasterID"))
    ComplainantName = Column(String, nullable=False)
    AgeYear = Column(Integer)
    OccupationID = Column(Integer, ForeignKey("occupation_master.OccupationID"))
    ReligionID = Column(Integer, ForeignKey("religion_master.ReligionID"))
    CasteID = Column(Integer, ForeignKey("caste_master.caste_master_id"))
    GenderID = Column(Integer)

class Victim(Base):
    __tablename__ = "victim"
    VictimMasterID = Column(Integer, primary_key=True, index=True)
    CaseMasterID = Column(Integer, ForeignKey("case_master.CaseMasterID"))
    VictimName = Column(String, nullable=False)
    AgeYear = Column(Integer)
    GenderID = Column(Integer)
    VictimPolice = Column(String)

class Accused(Base):
    __tablename__ = "accused"
    AccusedMasterID = Column(Integer, primary_key=True, index=True)
    CaseMasterID = Column(Integer, ForeignKey("case_master.CaseMasterID"))
    AccusedName = Column(String, nullable=False)
    AgeYear = Column(Integer)
    GenderID = Column(Integer)
    PersonID = Column(String)

class ArrestSurrender(Base):
    __tablename__ = "arrest_surrender"
    ArrestSurrenderID = Column(Integer, primary_key=True, index=True)
    CaseMasterID = Column(Integer, ForeignKey("case_master.CaseMasterID"))
    ArrestSurrenderTypeID = Column(Integer)
    ArrestSurrenderDate = Column(Date)
    ArrestSurrenderStateId = Column(Integer, ForeignKey("state.StateID"))
    ArrestSurrenderDistrictId = Column(Integer, ForeignKey("district.DistrictID"))
    PoliceStationID = Column(Integer, ForeignKey("unit.UnitID"))
    IOID = Column(Integer, ForeignKey("employee.EmployeeID"))
    CourtID = Column(Integer, ForeignKey("court.CourtID"))
    AccusedMasterID = Column(Integer, ForeignKey("accused.AccusedMasterID"))
    IsAccused = Column(Boolean)
    IsComplainantAccused = Column(Boolean)

class ActSectionAssociation(Base):
    __tablename__ = "act_section_association"
    id = Column(Integer, primary_key=True, autoincrement=True)
    CaseMasterID = Column(Integer, ForeignKey("case_master.CaseMasterID"))
    ActID = Column(String, ForeignKey("act.ActCode"))
    # In ER, SectionID points to SectionCode. Since Section PK is surrogate here, we map by ID or Code. 
    # For strictness to ER, assuming SectionCode.
    SectionID = Column(String)
    ActOrderID = Column(Integer)
    SectionOrderID = Column(Integer)
