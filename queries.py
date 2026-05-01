def check_discount(collection, name):
    return list(collection.find({"name": name, "old_price": {"$ne": None}}))

def keyword_search(collection, keyword):
    return list(collection.find({"name": {"$regex": keyword}}))

def get_all_categories(collection):
    return sorted(collection.distinct("category"))

def search_by_category(collection, category_name):
    return list(collection.find({"category": category_name}).sort("price", -1))

def add_furniture(collection, item_data):
    exists = collection.find_one({"item_id": item_data["item_id"]})
    if exists:
        return False, f"Error: item_id '{item_data['item_id']}' already exists."
    try:
        collection.insert_one(item_data)
        return True, "Furniture added successfully!"
    except Exception as e:
        return False, f"Failed to add entry: {str(e)}"
