استورد sqlalchemy
محرك = sqlalchemy.create_engine("sqlite:///:memory:")
مع محرك.begin() مثل اتصال:
    اتصال.execute(sqlalchemy.text("create table ط (ا integer, ب text)"))
    اتصال.execute(sqlalchemy.text("insert into ط values (1, 'أحمد'), (2, 'سارة')"))
    صفوف = اتصال.execute(sqlalchemy.text("select ب from ط order by ا")).all()
اطبع([ص[0] لكل ص في صفوف])
