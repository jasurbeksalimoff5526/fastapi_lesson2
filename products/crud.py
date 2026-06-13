from models import Product
from schema import ProductCreate
from sqlalchemy.orm import Session



def book_create(db: Session, product: ProductCreate):
    new_product = Product(
        name=product.name,
        price=product.price
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product



def product_list(db: Session):
    products = db.query(Product).all()
    return products