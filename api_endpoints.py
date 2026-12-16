from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the API!"}


@app.get("/users")
def get_users():
    return {"users" : ["Alice", "Bob", "Charlie"]}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id == 1:
        name = 'Alice'
    elif user_id == 2:
        name = 'Bob'
    elif user_id == 3:
        name = 'Charlie'
    return {"user_id": user_id, "name": name}

#endpoint that hit real api and do some logics on top of it. 

@app.get("/products")
def get_products():
    response = requests.get("https://dummyjson.com/products")
    products = response.json()["products"]

    result_list = []

    for product in products:

        review_rating_list = [
            review["rating"] for review in product["reviews"]
        ]

        average_rating = (
            sum(review_rating_list) / len(review_rating_list)
            if review_rating_list else 0
        )

        result_dict = {
            "product_id": product["id"],
            "title": product["title"],
            "price": product["price"],
            "average_rating": average_rating
        }

        result_list.append(result_dict)

    return {"products": result_list}

#endpoint that receive payload from front end and do some logics on top of it.
@app.post("/products/add")
def add_product(product: dict):
    response = requests.post("https://dummyjson.com/products/add", json=product) #get the actual product data from the real api
    product_data = [response.json()] #current product data from the real api

    # Simulate adding the product to a database or performing some logic
    product_id = 123  # Simulated product ID after adding to the database
    product["product_id"] = product_id
    product_data.append(product)  # adding the new payload to the product data
    return {"message": "Product added successfully","product": product}