import json
from decimal import Decimal 
from sqlalchemy import(
    create_engine, 
    Column,
    Integer, 
    String, 
    Numeric, 
    ForeignKey, 
    event
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker 

engine=create_engine("sqlite:///shop.db")

Base=declarative_base()

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True) 
    name = Column(String, unique=True, nullable=False) 
    description= Column(String) 
    
    products = relationship("Product", back_populates="category") 
class Product(Base):
    __tablename__= "products"
    
    id=Column(Integer, primary_key=True)
    name=Column(String, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    
    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )
    
    category = relationship("Category", back_populates = "products") 
    
Base.metadata.create_all(engine)# создание таблицы

Session = sessionmaker(bind=engine) #создание сессии

with open("catalog.json", "r", encoding="utf-8") as file:
    data=json.load(file)
    
with Session.begin() as session:
    categories = {}
    
    for item in data:
        category_data = item["category"]
        category_name=category_data["name"]
        category_description=category_data["description"]
        
        if category_name not in categories:
            category = Category(
                name=category_name,
                description=category_description
            )
            
            session.add(category)
            
            categories[category_name]= category
        
        category=categories[category_name]
        
        product = Product(
            name=item["product_name"],
            price=Decimal(str(item["price"])),
            category=category
        )
        
        session.add(product)
        
print("gotovo")
