استورد faker
فيكر = faker.Faker("ar_EG")
faker.Faker.seed(1)
اطبع("اسم موجود؟", bool(فيكر.name()))
اطبع("بريد فيه @؟", "@" في فيكر.email())
