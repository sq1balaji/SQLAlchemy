from sqlalchemy import create_engine, Table, Column, Integer, String, ForeignKey, text, MetaData

engine = create_engine("mysql+pymysql://icd_user:Admin%40sq123@localhost:3306", echo=True)
db_engine = create_engine("mysql+pymysql://icd_user:Admin%40sq123@localhost:3306/dummy_db", echo=True)


meta = MetaData()

with engine.connect() as conn:
    conn.execute(text("CREATE DATABASE IF NOT EXISTS dummy_db"))
    conn.commit()

print("DB created...")


sample_table_1 = Table(
    "sample_table_1",
    meta,
    Column("id", Integer, primary_key=True),
    Column("name", String(50), nullable=False),
    Column("subject", String(50), nullable=False),
)

sample_table_2 = Table(
    "sample_table_2",
    meta,
    Column("staff_id", Integer, ForeignKey(sample_table_1.c.id), nullable=False),
    Column("department", String(50), nullable=False),
)

meta.create_all(db_engine)
print("Tables created...")

sample_db_1_insert_statement = sample_table_1.insert().values([
    {'name': 'bob', 'subject': 'Language'},
    {'name': 'tom', 'subject': 'Science'},
    {'name': 'jerry', 'subject': 'Civcs'},
    {'name': 'spike', 'subject': 'History'},

])

sample_db_2_insert_statement = sample_table_2.insert().values([
    {'staff_id': 1, 'department': "AIML"},
    {'staff_id': 2, 'department': "DSA"},
    {'staff_id': 3, 'department': "DCFS"},
    {'staff_id': 4, 'department': "PSY"},
])

# with db_engine.connect() as conn:
#     conn.execute(sample_db_1_insert_statement)
#     conn.execute(sample_db_2_insert_statement)
#
#     conn.commit()

conn = db_engine.connect()

join_statement = sample_table_1.join(sample_table_2, sample_table_1.c.id == sample_table_2.c.staff_id)
select_statement = sample_table_1.select().with_only_columns(sample_table_1.c.name, sample_table_2.c.department).select_from(join_statement)
result = conn.execute(select_statement)

for row in result:
    print(row)

