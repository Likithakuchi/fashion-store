import os
from pymongo import MongoClient
import dotenv

# Load environment variables
dotenv.load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
MONGO_DB_NAME = os.getenv('MONGO_DB_NAME', 'fashion_store')

# Connection and mock fallback setup
use_mock = False
db = None

try:
    # Use a short timeout of 1.5 seconds to check if MongoDB is alive
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=1500)
    # Ping database to force connection check
    client.admin.command('ping')
    db = client[MONGO_DB_NAME]
    print(f"Successfully connected to MongoDB server at {MONGO_URI}")
except Exception as e:
    print(f"Warning: Failed to connect to MongoDB ({e}). Falling back to local in-memory mock database.")
    use_mock = True

# In-memory mock database structures
mock_db = {
    "customers": [],
    "categories": [],
    "products": [],
    "cart": [],
    "orders": []
}

def get_next_id(collection_name, start_id):
    """Finds the maximum ID in the collection and returns the next ID, fallback to start_id."""
    id_field = {
        "customers": "customer_id",
        "categories": "category_id",
        "products": "product_id",
        "cart": "cart_id",
        "orders": "order_id"
    }[collection_name]
    
    if use_mock:
        records = mock_db[collection_name]
        if records:
            return max([int(r[id_field]) for r in records]) + 1
        return start_id
    
    collection = db[collection_name]
    max_doc = collection.find_one(sort=[(id_field, -1)])
    if max_doc and id_field in max_doc:
        return int(max_doc[id_field]) + 1
    return start_id

def init_db():
    """Initializes collections or mock database with sample data if they are empty."""
    # Drop categories and products to force update with new clothes, toys, electronics, kids, jewellery, and softboy style
    if not use_mock:
        db.categories.drop()
        db.products.drop()

    # Seed Data Lists
    seed_customers = [{
        "customer_id": 101,
        "full_name": "Rahul Sharma",
        "email": "rahul@gmail.com",
        "phone": "9876543210",
        "address": "KPHB Colony",
        "city": "Hyderabad"
    }]
    
    seed_categories = [
        {
            "category_id": 201,
            "category_name": "Men's Clothing",
            "description": "Shirts, T-Shirts, Jeans, Jackets"
        },
        {
            "category_id": 202,
            "category_name": "Women's Clothing",
            "description": "Dresses, Tops, Skirts, Ethnic Wear"
        },
        {
            "category_id": 203,
            "category_name": "Accessories",
            "description": "Bags, Watches, Sunglasses, Belts"
        },
        {
            "category_id": 204,
            "category_name": "Toys",
            "description": "Plushies, Board Games, Wooden Toys, Action Figures"
        },
        {
            "category_id": 205,
            "category_name": "Electronics",
            "description": "Headphones, Smartwear, Speakers, Gadgets"
        },
        {
            "category_id": 206,
            "category_name": "Jewellery",
            "description": "Sterling Silver, Gold Plated Necklaces, Bracelets, Rings"
        },
        {
            "category_id": 207,
            "category_name": "Kids Clothing",
            "description": "Rompers, Printed Tees, Dungarees, Frocks"
        },
        {
            "category_id": 208,
            "category_name": "Softboy Collection",
            "description": "Gen-Z Softboy Aesthetic: Knitted Sweaters, Corduroys, Cargoes"
        }
    ]
    
    seed_products = [
        # Men's Clothing
        {
            "product_id": 301,
            "product_name": "Slim Fit Denim Jacket",
            "category": "Men's Clothing",
            "brand": "Levi's",
            "size": "L",
            "color": "Blue",
            "price": 2499.0,
            "stock": 25,
            "image_url": "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=500&q=80"
        },
        {
            "product_id": 302,
            "product_name": "Classic Linen Shirt",
            "category": "Men's Clothing",
            "brand": "Tommy Hilfiger",
            "size": "M",
            "color": "White",
            "price": 1899.0,
            "stock": 40,
            "image_url": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=500&q=80"
        },
        {
            "product_id": 303,
            "product_name": "Slim Fit Chinos",
            "category": "Men's Clothing",
            "brand": "Levi's",
            "size": "32",
            "color": "Khaki",
            "price": 2199.0,
            "stock": 30,
            "image_url": "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=500&q=80"
        },
        # Women's Clothing
        {
            "product_id": 304,
            "product_name": "Floral Summer Dress",
            "category": "Women's Clothing",
            "brand": "Zara",
            "size": "S",
            "color": "Yellow",
            "price": 2999.0,
            "stock": 15,
            "image_url": "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=500&q=80"
        },
        {
            "product_id": 305,
            "product_name": "Oversized Woolen Coat",
            "category": "Women's Clothing",
            "brand": "H&M",
            "size": "M",
            "color": "Beige",
            "price": 4999.0,
            "stock": 10,
            "image_url": "https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=500&q=80"
        },
        {
            "product_id": 306,
            "product_name": "Satin Evening Gown",
            "category": "Women's Clothing",
            "brand": "Zara",
            "size": "M",
            "color": "Emerald Green",
            "price": 5499.0,
            "stock": 12,
            "image_url": "https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=500&q=80"
        },
        {
            "product_id": 307,
            "product_name": "Anarkali Kurta Set",
            "category": "Women's Clothing",
            "brand": "Biba",
            "size": "XL",
            "color": "Crimson Red",
            "price": 3499.0,
            "stock": 18,
            "image_url": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=500&q=80"
        },
        {
            "product_id": 308,
            "product_name": "Handcrafted Cotton Saree",
            "category": "Women's Clothing",
            "brand": "FabIndia",
            "size": "Free Size",
            "color": "Indigo",
            "price": 4299.0,
            "stock": 8,
            "image_url": "https://images.unsplash.com/photo-1610030470298-40b822247653?w=500&q=80"
        },
        # Accessories
        {
            "product_id": 309,
            "product_name": "Minimalist Leather Watch",
            "category": "Accessories",
            "brand": "Fossil",
            "size": "One Size",
            "color": "Black",
            "price": 5999.0,
            "stock": 20,
            "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80"
        },
        {
            "product_id": 310,
            "product_name": "Retro Sunglasses",
            "category": "Accessories",
            "brand": "Ray-Ban",
            "size": "Medium",
            "color": "Gold",
            "price": 3499.0,
            "stock": 30,
            "image_url": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=500&q=80"
        },
        # Toys
        {
            "product_id": 311,
            "product_name": "Plush Teddy Bear",
            "category": "Toys",
            "brand": "Aura Kids",
            "size": "One Size",
            "color": "Brown",
            "price": 999.0,
            "stock": 50,
            "image_url": "https://images.unsplash.com/photo-1559251606-c623743a6d76?w=500&q=80"
        },
        {
            "product_id": 312,
            "product_name": "Wooden Block Puzzle Set",
            "category": "Toys",
            "brand": "Aura Kids",
            "size": "Medium",
            "color": "Multicolor",
            "price": 1499.0,
            "stock": 35,
            "image_url": "https://images.unsplash.com/photo-1515488042361-404e9250afef?w=500&q=80"
        },
        # Electronics
        {
            "product_id": 313,
            "product_name": "Noise Cancelling Headphones",
            "category": "Electronics",
            "brand": "Sony",
            "size": "One Size",
            "color": "Matte Black",
            "price": 12999.0,
            "stock": 15,
            "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80"
        },
        {
            "product_id": 314,
            "product_name": "Smart Fitness Tracker Band",
            "category": "Electronics",
            "brand": "Aura Tech",
            "size": "Medium",
            "color": "Slate Grey",
            "price": 3999.0,
            "stock": 25,
            "image_url": "https://images.unsplash.com/photo-1575311373937-040b8e1fd5b6?w=500&q=80"
        },
        # Jewellery
        {
            "product_id": 315,
            "product_name": "Sterling Silver Bracelet",
            "category": "Jewellery",
            "brand": "GIVA",
            "price": 1499.0,
            "stock": 40,
            "size": "One Size",
            "color": "Silver",
            "image_url": "https://images.unsplash.com/photo-1599643478518-a784e5dc4c8f?w=500&q=80"
        },
        {
            "product_id": 316,
            "product_name": "18K Gold Plated Pendant",
            "category": "Jewellery",
            "brand": "GIVA",
            "price": 2999.0,
            "stock": 15,
            "size": "One Size",
            "color": "Gold",
            "image_url": "https://images.unsplash.com/photo-1599643477877-530eb83abc8e?w=500&q=80"
        },
        # Kids Clothing
        {
            "product_id": 317,
            "product_name": "Cotton Printed Romper",
            "category": "Kids Clothing",
            "brand": "Allen Solly Kids",
            "price": 799.0,
            "stock": 60,
            "size": "S",
            "color": "Yellow",
            "image_url": "https://images.unsplash.com/photo-1519457431-44ccd64a579b?w=500&q=80"
        },
        {
            "product_id": 318,
            "product_name": "Kids Denim Dungarees",
            "category": "Kids Clothing",
            "brand": "Roadster Kids",
            "price": 1299.0,
            "stock": 35,
            "size": "M",
            "color": "Denim Blue",
            "image_url": "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?w=500&q=80"
        },
        # Softboy Collection
        {
            "product_id": 319,
            "product_name": "Oversized Knitted Sweater",
            "category": "Softboy Collection",
            "brand": "HRX",
            "price": 1999.0,
            "stock": 25,
            "size": "L",
            "color": "Sage Green",
            "image_url": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=500&q=80"
        },
        {
            "product_id": 320,
            "product_name": "Vintage Corduroy Shirt",
            "category": "Softboy Collection",
            "brand": "Roadster",
            "price": 1699.0,
            "stock": 30,
            "size": "M",
            "color": "Mustard",
            "image_url": "https://images.unsplash.com/photo-1598033129183-c4f50c736f10?w=500&q=80"
        },
        {
            "product_id": 321,
            "product_name": "Relaxed Fit Cargo Pants",
            "category": "Softboy Collection",
            "brand": "Allen Solly",
            "price": 2299.0,
            "stock": 20,
            "size": "L",
            "color": "Olive Green",
            "image_url": "https://images.unsplash.com/photo-1517423568366-8b83523034fd?w=500&q=80"
        }
    ]
    
    seed_cart = [{
        "cart_id": 401,
        "customer_name": "Rahul Sharma",
        "product_name": "Slim Fit Denim Jacket",
        "quantity": 2,
        "price": 2499.0,
        "total_price": 4998.0
    }]
    
    seed_orders = [{
        "order_id": 501,
        "customer_name": "Rahul Sharma",
        "order_date": "2026-07-15",
        "total_amount": 4998.0,
        "payment_method": "UPI",
        "payment_status": "Paid",
        "delivery_status": "Processing"
    }]

    if use_mock:
        mock_db["customers"] = seed_customers
        mock_db["categories"] = seed_categories
        mock_db["products"] = seed_products
        mock_db["cart"] = seed_cart
        mock_db["orders"] = seed_orders
        print("Mock database initialized with seed records.")
    else:
        # Seed MongoDB
        if db.customers.count_documents({}) == 0:
            db.customers.insert_many(seed_customers)
        db.categories.insert_many(seed_categories)
        db.products.insert_many(seed_products)
        if db.cart.count_documents({}) == 0:
            db.cart.insert_many(seed_cart)
        if db.orders.count_documents({}) == 0:
            db.orders.insert_many(seed_orders)
        print("MongoDB collections initialized with updated seed records.")

# Run database setup on import
init_db()

# --- Customer CRUD ---
def add_customer(data):
    cust_id = data.get("customer_id")
    if cust_id is None:
        cust_id = get_next_id("customers", 101)
    
    doc = {
        "customer_id": int(cust_id),
        "full_name": data.get("full_name"),
        "email": data.get("email"),
        "phone": data.get("phone"),
        "address": data.get("address"),
        "city": data.get("city")
    }
    
    if use_mock:
        # Prevent email duplicate in mock
        for c in mock_db["customers"]:
            if c["email"].lower() == doc["email"].lower():
                raise Exception("Email already registered")
        mock_db["customers"].append(doc)
    else:
        db.customers.insert_one(doc)
    return doc["customer_id"]

def get_customers():
    if use_mock:
        return mock_db["customers"]
    return list(db.customers.find({}, {"_id": 0}))

def update_customer(customer_id, data):
    update_fields = {
        "full_name": data.get("full_name"),
        "email": data.get("email"),
        "phone": data.get("phone"),
        "address": data.get("address"),
        "city": data.get("city")
    }
    update_fields = {k: v for k, v in update_fields.items() if v is not None}
    
    if use_mock:
        for cust in mock_db["customers"]:
            if cust["customer_id"] == int(customer_id):
                cust.update(update_fields)
                return True
        return False
        
    result = db.customers.update_one({"customer_id": int(customer_id)}, {"$set": update_fields})
    return result.modified_count > 0

def delete_customer(customer_id):
    if use_mock:
        initial_len = len(mock_db["customers"])
        mock_db["customers"] = [c for c in mock_db["customers"] if c["customer_id"] != int(customer_id)]
        return len(mock_db["customers"]) < initial_len
        
    result = db.customers.delete_one({"customer_id": int(customer_id)})
    return result.deleted_count > 0


# --- Category CRUD ---
def add_category(data):
    cat_id = data.get("category_id")
    if cat_id is None:
        cat_id = get_next_id("categories", 201)
        
    doc = {
        "category_id": int(cat_id),
        "category_name": data.get("category_name"),
        "description": data.get("description")
    }
    
    if use_mock:
        # Check duplicate
        for c in mock_db["categories"]:
            if c["category_name"].lower() == doc["category_name"].lower():
                raise Exception("Category name already exists")
        mock_db["categories"].append(doc)
    else:
        db.categories.insert_one(doc)
    return doc["category_id"]

def get_categories():
    if use_mock:
        return mock_db["categories"]
    return list(db.categories.find({}, {"_id": 0}))

def update_category(category_id, data):
    update_fields = {
        "category_name": data.get("category_name"),
        "description": data.get("description")
    }
    update_fields = {k: v for k, v in update_fields.items() if v is not None}
    
    if use_mock:
        for cat in mock_db["categories"]:
            if cat["category_id"] == int(category_id):
                cat.update(update_fields)
                return True
        return False
        
    result = db.categories.update_one({"category_id": int(category_id)}, {"$set": update_fields})
    return result.modified_count > 0

def delete_category(category_id):
    if use_mock:
        initial_len = len(mock_db["categories"])
        mock_db["categories"] = [c for c in mock_db["categories"] if c["category_id"] != int(category_id)]
        return len(mock_db["categories"]) < initial_len
        
    result = db.categories.delete_one({"category_id": int(category_id)})
    return result.deleted_count > 0


# --- Product CRUD ---
def add_product(data):
    prod_id = data.get("product_id")
    if prod_id is None:
        prod_id = get_next_id("products", 301)
        
    doc = {
        "product_id": int(prod_id),
        "product_name": data.get("product_name"),
        "category": data.get("category"),
        "brand": data.get("brand"),
        "size": data.get("size"),
        "color": data.get("color"),
        "price": float(data.get("price", 0)),
        "stock": int(data.get("stock", 0)),
        "image_url": data.get("image_url", "jacket.jpg")
    }
    
    if use_mock:
        mock_db["products"].append(doc)
    else:
        db.products.insert_one(doc)
    return doc["product_id"]

def get_products():
    if use_mock:
        return mock_db["products"]
    return list(db.products.find({}, {"_id": 0}))

def update_product(product_id, data):
    update_fields = {
        "product_name": data.get("product_name"),
        "category": data.get("category"),
        "brand": data.get("brand"),
        "size": data.get("size"),
        "color": data.get("color"),
        "price": float(data.get("price")) if data.get("price") is not None else None,
        "stock": int(data.get("stock")) if data.get("stock") is not None else None,
        "image_url": data.get("image_url")
    }
    update_fields = {k: v for k, v in update_fields.items() if v is not None}
    
    if use_mock:
        for p in mock_db["products"]:
            if p["product_id"] == int(product_id):
                p.update(update_fields)
                return True
        return False
        
    result = db.products.update_one({"product_id": int(product_id)}, {"$set": update_fields})
    return result.modified_count > 0

def delete_product(product_id):
    if use_mock:
        initial_len = len(mock_db["products"])
        mock_db["products"] = [p for p in mock_db["products"] if p["product_id"] != int(product_id)]
        return len(mock_db["products"]) < initial_len
        
    result = db.products.delete_one({"product_id": int(product_id)})
    return result.deleted_count > 0


# --- Cart CRUD ---
def add_cart_item(data):
    c_id = data.get("cart_id")
    if c_id is None:
        c_id = get_next_id("cart", 401)
        
    price = float(data.get("price", 0))
    qty = int(data.get("quantity", 1))
    
    doc = {
        "cart_id": int(c_id),
        "customer_name": data.get("customer_name"),
        "product_name": data.get("product_name"),
        "quantity": qty,
        "price": price,
        "total_price": float(data.get("total_price", price * qty))
    }
    
    if use_mock:
        mock_db["cart"].append(doc)
    else:
        db.cart.insert_one(doc)
    return doc["cart_id"]

def get_cart_items():
    if use_mock:
        return mock_db["cart"]
    return list(db.cart.find({}, {"_id": 0}))

def update_cart_item(cart_id, data):
    qty = data.get("quantity")
    price = data.get("price")
    total_price = data.get("total_price")
    
    update_fields = {}
    if qty is not None:
        update_fields["quantity"] = int(qty)
    if price is not None:
        update_fields["price"] = float(price)
    if total_price is not None:
        update_fields["total_price"] = float(total_price)
    elif qty is not None and price is not None:
        update_fields["total_price"] = float(qty) * float(price)
        
    if use_mock:
        for c in mock_db["cart"]:
            if c["cart_id"] == int(cart_id):
                c.update(update_fields)
                return True
        return False
        
    result = db.cart.update_one({"cart_id": int(cart_id)}, {"$set": update_fields})
    return result.modified_count > 0

def delete_cart_item(cart_id):
    if use_mock:
        initial_len = len(mock_db["cart"])
        mock_db["cart"] = [c for c in mock_db["cart"] if c["cart_id"] != int(cart_id)]
        return len(mock_db["cart"]) < initial_len
        
    result = db.cart.delete_one({"cart_id": int(cart_id)})
    return result.deleted_count > 0


# --- Order CRUD ---
def add_order(data):
    ord_id = data.get("order_id")
    if ord_id is None:
        ord_id = get_next_id("orders", 501)
        
    doc = {
        "order_id": int(ord_id),
        "customer_name": data.get("customer_name"),
        "order_date": data.get("order_date"),
        "total_amount": float(data.get("total_amount", 0)),
        "payment_method": data.get("payment_method"),
        "payment_status": data.get("payment_status", "Pending"),
        "delivery_status": data.get("delivery_status", "Processing")
    }
    
    if use_mock:
        mock_db["orders"].append(doc)
    else:
        db.orders.insert_one(doc)
    return doc["order_id"]

def get_orders():
    if use_mock:
        return mock_db["orders"]
    return list(db.orders.find({}, {"_id": 0}))

def update_order(order_id, data):
    update_fields = {
        "customer_name": data.get("customer_name"),
        "order_date": data.get("order_date"),
        "total_amount": float(data.get("total_amount")) if data.get("total_amount") is not None else None,
        "payment_method": data.get("payment_method"),
        "payment_status": data.get("payment_status"),
        "delivery_status": data.get("delivery_status")
    }
    update_fields = {k: v for k, v in update_fields.items() if v is not None}
    
    if use_mock:
        for ordr in mock_db["orders"]:
            if ordr["order_id"] == int(order_id):
                ordr.update(update_fields)
                return True
        return False
        
    result = db.orders.update_one({"order_id": int(order_id)}, {"$set": update_fields})
    return result.modified_count > 0

def delete_order(order_id):
    if use_mock:
        initial_len = len(mock_db["orders"])
        mock_db["orders"] = [o for o in mock_db["orders"] if o["order_id"] != int(order_id)]
        return len(mock_db["orders"]) < initial_len
        
    result = db.orders.delete_one({"order_id": int(order_id)})
    return result.deleted_count > 0
