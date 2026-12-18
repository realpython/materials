"""Non-relational database examples with MongoDB (Q5).

Requires a MongoDB server running on localhost:27017.
"""

import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/")

# Note: This database is not created until it is populated by some data
db = client["example_database"]

customers = db["customers"]
items = db["items"]

customers_data = [
    {"firstname": "Bob", "lastname": "Adams"},
    {"firstname": "Amy", "lastname": "Smith"},
    {"firstname": "Rob", "lastname": "Bennet"},
]
items_data = [
    {"title": "USB", "price": 10.2},
    {"title": "Mouse", "price": 12.23},
    {"title": "Monitor", "price": 199.99},
]

customers.insert_many(customers_data)
items.insert_many(items_data)

# Just add "boughtitems" to the customer where the firstname is Bob
bob = customers.update_many(
    {"firstname": "Bob"},
    {
        "$set": {
            "boughtitems": [
                {
                    "title": "USB",
                    "price": 10.2,
                    "currency": "EUR",
                    "notes": "Customer wants it delivered via FedEx",
                    "original_item_id": 1,
                }
            ]
        },
    },
)

amy = customers.update_many(
    {"firstname": "Amy"},
    {
        "$set": {
            "boughtitems": [
                {
                    "title": "Monitor",
                    "price": 199.99,
                    "original_item_id": 3,
                    "discounted": False,
                }
            ]
        },
    },
)
print(type(amy))  # <class 'pymongo.results.UpdateResult'>

# Create an index on the firstname field (optional)
print(customers.create_index([("firstname", pymongo.DESCENDING)]))

# Retrieve the customers sorted by first name
sorted_customers = customers.find().sort("firstname", pymongo.ASCENDING)
for customer in sorted_customers:
    print(customer.get("boughtitems"))

# Retrieve the unique first names
print(customers.distinct("firstname"))

# Query two customers and project only some fields
for customer in customers.find(
    {"$or": [{"firstname": "Bob"}, {"firstname": "Amy"}]},
    {"firstname": 1, "boughtitems": 1, "_id": 0},
):
    print(customer)

# Clean up so that the script can run again
client.drop_database("example_database")
