
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship, declarative_base, sessionmaker


Base = declarative_base()

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    products = relationship("Product", back_populates="category", cascade="all, delete-orphan")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    category = relationship("Category", back_populates="products")

engine = create_engine("postgresql+psycopg2://lab_user:lab_password@localhost:5432/mybd")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


def create_category(name):
    category = Category(name=name)
    session.add(category)
    session.commit()
    session.refresh(category)
    return category
def create_product(name, price, category_id):
    category = session.query(Category).filter_by(id=category_id).first()
    if category is None:
        raise ValueError("Category not found")
    product = Product(name=name, price=price, category=category)
    session.add(product)
    session.commit()
    session.refresh(product)
    return product
def get_products_by_category(category_id):
    return session.query(Product).filter_by(category_id=category_id).all()
def update_product_category(product_id, new_category_id):
    product = session.query(Product).filter_by(id=product_id).first()
    if product is None:
        raise ValueError("Product not found")
    category = session.query(Category).filter_by(id=new_category_id).first()
    if category is None:
        raise ValueError("Category not found")
    product.category = category
    session.commit()
    session.refresh(product)
    return product
def delete_category(category_id):
    category = session.query(Category).filter_by(id=category_id).first()
    if category is None:
        raise ValueError("Category not found")
    session.delete(category)
    session.commit()

print("СОЗДАНИЕ КАТЕГОРИЙ")

food_category = create_category("Корма")
treat_category = create_category("Лакомства")

print("Создана категория:", food_category.name)
print("Создана категория:", treat_category.name)


print("\nСОЗДАНИЕ ПРОДУКТОВ")

food1 = create_product("Сухой корм", 1800, food_category.id)
food2 = create_product("Влажный корм", 250, food_category.id)
treat1 = create_product("Мясная косточка", 90, treat_category.id)

print("Создан продукт:", food1.name)
print("Создан продукт:", food2.name)
print("Создан продукт:", treat1.name)


print("\nЧТЕНИЕ ПРОДУКТОВ ПО КАТЕГОРИИ")

products = get_products_by_category(food_category.id)

for product in products:
    print(product.name, "-", product.price, "руб.")


print("\nОБНОВЛЕНИЕ КАТЕГОРИИ ПРОДУКТА")

update_product_category(treat1.id, food_category.id)

print("Продукт:", treat1.name)
print("Новая категория:", treat1.category.name)


print("\nУДАЛЕНИЕ КАТЕГОРИИ")

food1_id = food1.id
food2_id = food2.id
treat1_id = treat1.id

delete_category(food_category.id)

print("Категория Корма удалена")

print("Проверка удаления связанных продуктов:")
print("Сухой корм:", session.query(Product).filter_by(id=food1_id).first())
print("Влажный корм:", session.query(Product).filter_by(id=food2_id).first())
print("Мясная косточка:", session.query(Product).filter_by(id=treat1_id).first())

delete_category(treat_category.id)

print("Категория Лакомства удалена")

session.close()
