# Purchase Order Management System

## Tech Stack

* FastAPI (Backend)
* PostgreSQL (Database)
* HTML / Bootstrap / JavaScript (Frontend)

## Features

* Vendor Management
* Product Management
* Purchase Order Creation
* Multiple products in one order
* Automatic 5% tax calculation

## Backend Setup

1. Install dependencies

pip install fastapi uvicorn sqlalchemy psycopg2-binary

2. Run server

uvicorn main:app --reload

API available at:

http://127.0.0.1:8000/docs

## Frontend

Open:

frontend/create_po.html

## Database

Tables:

* vendors
* products
* purchase_orders
* purchase_order_items

All relationships implemented using Foreign Keys.

## Business Logic

Total Amount Calculation:

Subtotal = price × quantity
Tax = 5%
Total = subtotal + tax

## Author

Karan Singh
