from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, ForeignKey

from basic import connector

engine = create_engine("mysql+pymysql://icd_user:Admin%40sq123@localhost:3306/students", echo=True)


meta = MetaData()
print(meta)

staff = Table(
    "staff",
    meta,
    Column("id", Integer, primary_key=True),
    Column("name", String(255), nullable=False),
    Column("age", Integer, nullable=False),
)

department = Table(
    "department",
    meta,
    Column("id", Integer, primary_key=True),
    Column("staff_id", Integer, ForeignKey('staff.id'), nullable=False),
    Column("subject", String(255), nullable=False),
    Column("department_id", Integer, nullable=False),
)

meta.create_all(engine)
print("Tables created...")

insert_staff_table = staff.insert().values([
    {'name': 'jon', 'age':22 },
    {'name': 'cena', 'age':23 },
    {'name': 'berg', 'age':24 },
    {'name': 'kane', 'age':25 },
])

insert_department_table = department.insert().values([
    {'staff_id': 1, 'subject': 'MLT','department_id': 122 },
    {'staff_id': 2, 'subject': 'CV', 'department_id': 123 },
    {'staff_id': 3, 'subject': 'DS&A', 'department_id': 124 },
    {'staff_id': 4, 'subject': 'Mathematics', 'department_id': 125 },
])


conn = engine.connect()
    # conn.execute(insert_staff_table)
    # conn.commit()

    # conn.execute(insert_department_table)
    # conn.commit()


join_statement = staff.join(department, staff.c.id == department.c.staff_id)
select_statement = staff.select().with_only_columns(staff.c.name, department.c.subject).select_from(join_statement)
result = conn.execute(select_statement)

for row in result:
    print(row)

