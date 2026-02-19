from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, ForeignKey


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
    Column("name", String(255), nullable=False),
    Column("subject", String(255), nullable=False),
    Column("department_id", Integer, nullable=False),
)

meta.create_all(engine)
print("Table created!")
# session = Session(engine)
#
conn = engine.connect()

insert_statement = staff.insert().values(name="balaji", age=21)
insert_statement_1 = staff.insert().values(name="bob", age=22)
insert_statement_2 = staff.insert().values(name="bob", age=23)

select_statement = staff.select().where(staff.c.age > 20) # here c stands for columns.

update_statement = staff.update().where(staff.c.name == "bob").values(age=20)
delete_statement = staff.delete().where(staff.c.name == "bob", staff.c.age == 22)

result = conn.execute(delete_statement)
#
# # for row in result:
# #     print(row)
#
# conn.commit()