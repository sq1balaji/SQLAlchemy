from sqlalchemy import create_engine, Column, Table, ForeignKey, Integer, String
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

engine = create_engine("mysql+pymysql://icd_user:Admin%40sq123@localhost:3306/students", echo=True)

Base = declarative_base()

class Staff(Base):
    __tablename__ = "staff"

    id = Column(Integer, nullable=False, primary_key=True)
    name = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)

    department = relationship("Department", back_populates="staff")

class Department(Base):
    __tablename__ = "department"

    id = Column(Integer, nullable=False, primary_key=True)
    staff_id = Column(Integer, ForeignKey('staff.id'), nullable=False)
    subject = Column(String(255), nullable=False)

    staff = relationship("Staff", back_populates="department")

print(Department.__table__.columns.keys())
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# new_staff = Staff(name="bob", age=25)
# session.add(new_staff)
# session.flush() # flush add the new_user for temporary.
#
# new_department = Department(staff_id=new_staff.id, subject="MLT")
# session.add(new_department)
# session.commit()
#
# print("Name:", [new_department.staff.name])
# print("Subject:", [t.subject for t in new_staff.department])



result = session.query(Staff).all()
print([(p.name, p.age) for p in result])

session.close()