# Ecommerce Backend API

## Overview

This project is a FastAPI-based ecommerce backend that provides:

* User authentication and authorization using JWT
* Role-based access control (Admin, Seller, Buyer)
* Product management
* Cart management
* Order management
* Complaint management
* Product PDF uploads
* Complaint file uploads
* Google Drive integration for file storage
* Product preloading using DummyJSON

---

## Tech Stack

* FastAPI
* MongoDB
* JWT Authentication
* Google Drive API
* Pydantic
* Python

---

## Setup

### 1. Clone Repository

```bash
git clone <repository-url>
cd ecommerce-backend
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
MONGO_URI=<your_mongodb_connection_string>
DATABASE_NAME=<database_name>

JWT_SECRET_KEY=<jwt_secret>
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

---

## Google Drive Setup

1. Create a Google Cloud Project.
2. Enable Google Drive API.
3. Configure OAuth Consent Screen.
4. Create OAuth Client Credentials (Desktop App).
5. Download credentials JSON.
6. Place it in project root:

```text
credentials.json
```

7. First upload will trigger Google authentication.
8. A `token.json` file will be generated automatically.

---

## Running the Application

```bash
uvicorn app.main:app --reload
```

Application runs at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Main Features

### Authentication

* Register User
* Login User
* JWT Authentication

### User Management

* Get Current User
* Get All Users (Admin)
* Update User Role (Admin)

### Products

* Create Product
* Get Products
* Get Product By ID
* Update Product
* Delete Product
* Upload Product PDF
* Download Product PDF
* Preload Products from DummyJSON

### Cart

* Add To Cart
* View Cart
* Update Cart
* Remove From Cart

### Orders

* Create Order
* View Orders
* Order Management

### Complaints

* Create Complaint
* View Complaint
* Upload Complaint File

### File Uploads

Files are stored using Google Drive.

Supported uploads:

* Product PDFs
* Complaint Files

---

## API Endpoints

### Authentication

```http
POST /users/register
POST /users/login
```

### Users

```http
GET  /users/me
GET  /users
PUT  /users/{user_id}/role
```

### Products

```http
POST   /products
GET    /products
GET    /products/{product_id}
PUT    /products/{product_id}
DELETE /products/{product_id}

POST   /products/upload-pdf/{product_id}
GET    /products/download/{product_id}

POST   /products/preload-products
```

### Cart

```http
POST   /cart
GET    /cart
PUT    /cart/{product_id}
DELETE /cart/{product_id}
```

### Orders

```http
POST /orders
GET  /orders
GET  /orders/{order_id}
```

### Complaints

```http
POST /complaints
GET  /complaints/{complaint_id}
```

### Uploads

```http
POST /upload/complaint-file
```

---

## Author

Soha Patel
