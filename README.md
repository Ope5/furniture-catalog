# furniture-catalog

Python and MongoDB CLI for loading and querying an IKEA furniture catalog of up to 2,000 items.

## Requirements

- **Python 3.10 or newer** (required for `match`/`case` syntax used in `main.py`)
- MongoDB (running locally)
- `pymongo`

> **Important:** Run the program using `python3`, **not** `python`. On lab machines, `python` may point to Python 2 and the code will fail.

Install the Python dependency:

```bash
pip install pymongo
```

## Setup

### 1. Start MongoDB

Start a MongoDB server on any open port. For example, on port `27017`:

```bash
mongod --port 27017 --dbpath /path/to/your/data
```

On lab machines, follow whatever instructions you've been given for starting `mongod` on your assigned port.

### 2. Load the data

```bash
python3 load_json.py furniture_data.json 27017
```

Example with a different file:

```bash
python3 load_json.py sample_2000.json 27017
```

This will:
- Connect to the MongoDB server on port `27017`
- Create (or recreate) the `291db` database and `furniture` collection
- Drop any existing `furniture` collection and reload it fresh
- Insert the items in batches of 100

You can pass any JSON file in the same shape as `furniture_data.json`.

## Running the Program

```bash
python3 main.py 27017
```

Replace `27017` with whichever port your MongoDB server is on.

## Features

The program shows a main menu with five options:

### 1. Discount Check

Enter a furniture name (case-sensitive, e.g. `BESTÅ`). If the item is on discount (has an `old_price`), the program shows its **name**, **category**, and **price**. If multiple items share that name, you'll be asked to pick one by ID.

### 2. Keyword Search

Enter a keyword to search inside furniture names (case-sensitive). Results are paginated **5 per page** with `(N)ext`, `(P)revious`, and `(M)ain Menu` controls.

### 3. Category Search

Pick a category from the auto-populated list. Items are shown in **descending price order**, 5 per page. You can select any item to see its full details (name, category, price, description, designer).

### 4. Add Item

Adds a new furniture item to the database. You'll be asked for:
- Item ID (must be unique — the program rejects duplicates)
- Name
- Category
- Price (must be a positive number)
- Short description
- Designer

Optional fields (`old_price`, dimensions, etc.) are stored as `null`.

### 0. Exit

Closes the program.

## File Structure

| File | Purpose |
|------|---------|
| `load_json.py` | Loads a JSON file into the `291db.furniture` collection |
| `main.py` | Interactive CLI menu — entry point for the program |
| `queries.py` | MongoDB query functions (find, search, insert) |
| `db.py` | MongoDB connection helper |
| `utils.py` | Pagination, table printing, and screen-clearing helpers |
| `furniture_data.json` | Sample dataset (129 items, 13 categories) |

## Notes

- All keyword and name matches are **case-sensitive**: `RÅSKOG` and `RASKOG` are treated as different items.
- The program assumes the MongoDB server is on `localhost`.
- If MongoDB is not reachable on the given port, the program exits with an error.
- **Always run with `python3`, not `python`.** Python 3.10+ is required because `main.py` uses `match`/`case` syntax.
