from pydantic import BaseModel


class VendorCreate(BaseModel):
    name: str
    contact: str
    rating: float


class ProductCreate(BaseModel):
    name: str
    sku: str
    unit_price: float
    stock_level: int


class POItem(BaseModel):
    product_id: int
    quantity: int
    price: float


class PurchaseOrderCreate(BaseModel):
    vendor_id: int
    items: list[POItem]
