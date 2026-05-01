import sys
from db import getCollection
from queries import (
    add_furniture,
    keyword_search,
    get_all_categories,
    search_by_category,
    check_discount
)
from utils import clear, pause, print_table, paginate_menu


def handle_discount_check(collection):
    clear()
    print("="*60)
    print("DISCOUNT CHECK")
    print("="*60)

    name = input("Enter Furniture Name: ")
    results = check_discount(collection, name)

    if not results:
        print("This furniture is not on discount.")
        pause()
        return

    if len(results) > 1:
        print("Multiple items found with that name:")
        print_table(['#', 'ID', 'Name'], [(i+1, r["item_id"], r["name"]) for i, r in enumerate(results)])
        while True:
            try:
                choice = int(input("Enter the number of the item to check: ")) - 1
                if choice < 0 or choice >= len(results):
                    print("Invalid Choice. Try again.")
                    continue
                item = results[choice]
                break
            except ValueError:
                print("Invalid Input. Enter a number.")
    else:
        item = results[0]

    print_table(["Name", "Category", "Price"], [(item["name"], item["category"], item["price"])])
    pause()


def handle_keyword_search(collection):
    clear()
    print("="*60)
    print("KEYWORD SEARCH")
    print("="*60)

    keyword = input("Enter keyword to search: ")
    results = keyword_search(collection, keyword)

    if not results:
        print("No item found matching that keyword.")
        pause()
        return

    page = 0
    limit = 5
    while True:
        clear()
        print("="*60)
        print("KEYWORD SEARCH RESULTS")
        print("="*60)
        start = page * limit
        page_results = results[start:start + limit]

        print_table(["Name", "Category", "Price", "Description"], [(
            r["name"],
            r["category"],
            r["price"],
            r["short_description"]
        ) for r in page_results])

        nav = paginate_menu(page, len(results), limit, show_select=False)
        if nav == "n" and (page + 1) * limit < len(results):
            page += 1
        elif nav == "p" and page > 0:
            page -= 1
        elif nav == "m":
            return
        else:
            print("Invalid option. Try again.")
            pause()


def handle_category_search(collection):
    clear()
    print("="*60)
    print("CATEGORY SEARCH")
    print("="*60)
    categories = get_all_categories(collection)

    print_table(['#', 'Category'], [(i+1, cat) for i, cat in enumerate(categories)])

    while True:
        try:
            choice = int(input("Select a category number: ")) - 1
            if choice < 0 or choice >= len(categories):
                print("Invalid Choice. Try again.")
                continue
            selected_cat = categories[choice]
            break
        except ValueError:
            print("Invalid Input. Enter a number.")

    page = 0
    limit = 5
    results = search_by_category(collection, selected_cat)

    if not results:
        print("No items found in that category.")
        pause()
        return

    total = len(results)

    while True:
        clear()
        print("="*60)
        print(f"CATEGORY: {selected_cat}")
        print("="*60)

        start = page * limit
        page_results = results[start:start + limit]

        print_table(["#", "ID", "Name", "Price"],
                    [(i+1, r["item_id"], r["name"], r["price"]) for i, r in enumerate(page_results)])

        nav = paginate_menu(page, total, limit, show_select=True)
        if nav == "n" and (page + 1) * limit < total:
            page += 1
        elif nav == "p" and page > 0:
            page -= 1
        elif nav == "m":
            return
        elif nav.isdigit():
            item_choice = int(nav) - 1
            if item_choice < 0 or item_choice >= len(page_results):
                print("Invalid choice. Try again.")
                pause()
            else:
                item = page_results[item_choice]
                clear()
                print("="*60)
                print("ITEM DETAILS")
                print("="*60)
                print_table(
                    ["Field", "Value"],
                    [
                        ("Name",        item.get("name", "N/A")),
                        ("Category",    item.get("category", "N/A")),
                        ("Price",       f"${item['price']:.2f}"),
                        ("Description", item.get("short_description", "N/A")),
                        ("Designer",    item.get("designer", "N/A"))
                    ]
                )
                pause()
        else:
            print("Invalid option. Try again.")
            pause()


def handle_add_furniture(collection):
    clear()
    print("="*60)
    print("ADD ITEM")
    print("="*60)

    item_id    = input("Item ID: ")
    name       = input("Name: ")
    category   = input("Category: ")
    try:
        price = float(input("Price: "))
        if price < 0:
            print("Invalid price. Must be a positive number.")
            pause()
            return
    except ValueError:
        print("Invalid price. Must be a number.")
        pause()
        return
    short_desc = input("Short Description: ")
    designer   = input("Designer: ")

    if not all([item_id, name, category, short_desc, designer]) or price is None:
        print("All fields required.")
        pause()
        return

    item_data = {
        "item_id":           item_id,
        "name":              name,
        "category":          category,
        "price":             price,
        "short_description": short_desc,
        "designer":          designer,
        "old_price":         None,
        "sellable_online":   None,
        "other_colors":      None,
        "depth":             None,
        "height":            None,
        "width":             None
    }

    status, message = add_furniture(collection, item_data)
    print(message)
    pause()


def main_menu(collection):
    while True:
        clear()
        print("="*60)
        print("MAIN MENU")
        print("="*60)
        print("1. Discount Check\n2. Keyword Search\n3. Category Search\n4. Add Item\n0. Exit\n")
        print("="*60)
        choice = input("Choice: ")
        match choice:
            case '1':
                handle_discount_check(collection)
            case '2':
                handle_keyword_search(collection)
            case '3':
                handle_category_search(collection)
            case '4':
                handle_add_furniture(collection)
            case '0':
                exit(0)
            case _:
                print("Invalid Choice.")
                pause()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"ERROR: Expected 1 argument, but got {len(sys.argv) - 1}.\nUsage: python main.py <port>")
        sys.exit(1)
    port = int(sys.argv[1])
    main_menu(getCollection(port))