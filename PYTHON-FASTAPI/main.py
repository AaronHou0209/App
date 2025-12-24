from fastapi import FastAPI, Path 
app = FastAPI() # FastAPI objext 

#build a website home page 
inventory = {
    1 : {
        "name" : "Milk",
        "price" : 3.99, 
        "brand" : "Regular"
    }
}

@app.get("/get-item/{item_id}")
def get_item(item_id : int = Path(None, description = "The ID of the item you want to use" ) ):
    return inventory[item_id]
    

