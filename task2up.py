from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer)

    def __repr__(self):
        return f"{self.name} - {self.price} руб."

engine = create_engine('sqlite:///:memory:')
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


print("\n1. CREATE - Добавляем товары:")
p1 = Product(name="Ноутбук", price=50000)
p2 = Product(name="Телефон", price=25000)
session.add_all([p1, p2])
session.commit()
print(f"   Добавлено: {session.query(Product).all()}")

print("\n2. READ - Читаем данные:")
all_products = session.query(Product).all()
first_product = session.query(Product).first()
print(f"   Все товары: {all_products}")
print(f"   Первый товар: {first_product}")

print("\n3. UPDATE - Обновляем цену:")
product = session.query(Product).filter_by(name="Телефон").first()
print(f"   До: {product}")
product.price = 22000
session.commit()
print(f"   После: {product}")

print("\n4. DELETE - Удаляем товар:")
to_delete = session.query(Product).filter_by(name="Ноутбук").first()
session.delete(to_delete)
session.commit()
print(f"   Осталось: {session.query(Product).all()}")

session.close()