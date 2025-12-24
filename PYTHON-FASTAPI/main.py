"""
fastapi tutoring docu 

Date: 24 Dec 2025 

Authoritor: Aaron Hou 


https://www.youtube.com/watch?v=-ykeT6kk4bk&t=181s

"""

from fastapi import FastAPI, Path 
from typing import Optional
app = FastAPI() # FastAPI objext 

#build a website home page 
inventory = {
    1: {
        "name": "Milk",
        "price": 3.99,
        "brand": "Regular"
    },
    2: {
        "name": "Bread",
        "price": 2.50,
        "brand": "Whole Wheat"
    },
    3: {
        "name": "Eggs",
        "price": 4.99,
        "brand": "Free Range"
    },
    4: {
        "name": "Apple",
        "price": 0.99,
        "brand": "Fuji"
    },
    5: {
        "name": "Coffee",
        "price": 12.50,
        "brand": "Dark Roast"
    }
}

@app.get("/get-item/{item_id}")
def get_item(item_id : int = Path(...,  description = "The ID of the item you want to view",gt = 0, lt = 5   )):
    return inventory[item_id]
    
@app.get("/get-by-name")
def get_item(name : str):
    for item_id in inventory:
        if inventory[item_id]["name"] == name:
            return inventory[item_id]
    return{ "Data":"Not Found "}
