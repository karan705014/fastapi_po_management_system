from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal
import models
import schemas
from fastapi.middleware.cors import CORSMiddleware

# create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS middleware to allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# home route
@app.get("/")
def home():
    return {"message": "PO Management System Running"}



@app.post("/vendors")
def create_vendor(vendor: schemas.VendorCreate, db: Session = Depends(get_db)):

    new_vendor = models.Vendor(
        name=vendor.name,
        contact=vendor.contact,
        rating=vendor.rating
    )

    db.add(new_vendor)
    db.commit()
    db.refresh(new_vendor)

    return new_vendor


@app.get("/vendors")
def get_vendors(db: Session = Depends(get_db)):

    vendors = db.query(models.Vendor).all()

    return vendors




@app.post("/products")
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):

    new_product = models.Product(
        name=product.name,
        sku=product.sku,
        unit_price=product.unit_price,
        stock_level=product.stock_level
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


@app.get("/products")
def get_products(db: Session = Depends(get_db)):

    products = db.query(models.Product).all()

    return products




def calculate_total(items):

    subtotal = 0

    for item in items:
        subtotal += item.price * item.quantity

    tax = subtotal * 0.05

    total = subtotal + tax

    return total




@app.post("/purchase-orders")
def create_po(po: schemas.PurchaseOrderCreate, db: Session = Depends(get_db)):

    total = calculate_total(po.items)

    new_po = models.PurchaseOrder(
        vendor_id=po.vendor_id,
        total_amount=total,
        status="Pending"
    )

    db.add(new_po)
    db.commit()
    db.refresh(new_po)

    for item in po.items:

        po_item = models.PurchaseOrderItem(
            purchase_order_id=new_po.id,
            product_id=item.product_id,
            quantity=item.quantity,
            price=item.price
        )

        db.add(po_item)

    db.commit()

    return {"message": "Purchase Order Created", "total": total}


# dashboard API
@app.get("/purchase-orders")
def get_purchase_orders(db: Session = Depends(get_db)):

    orders = db.query(models.PurchaseOrder).all()

    return orders


# {
#   "name": "aditya Singh",
#   "contact": "9876543210",
#   "rating": 4.5
# }

# {
#   "name": "keyboard",
#   "sku": "LP102",
#   "unit_price": 500,
#   "stock_level": 20
# }
