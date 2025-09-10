
# PG-Schema-Mapper

A Python utility to generate schema mappings for PostgreSQL tables.  
You provide one or more table names, and the tool outputs a JSON or text mapping of columns and data types.  
Useful for dynamically creating prompts, documentation, or integration guides.

---

## 📦 Project Structure

pg-schema-mapper/
│── venv/ # Virtual environment
│── main.py # Entry point for running the mapper
│── schema_mapper.py # Core logic for fetching and formatting schema
│── config.py # Database configuration
│── README.md # This file

---

## ⚙️ Setup

1. **Clone the project or create a folder:**

mkdir pg-schema-mapper
cd pg-schema-mapper
Create a virtual environment:

python -m venv venv
Activate the virtual environment:

.\venv\Scripts\activate
You should see (venv) in your terminal prompt.

Install required dependencies:
pip install psycopg2
🛠️ Configuration
Edit the config.py file with your PostgreSQL connection details:

DB_CONFIG = {
    "dbname": "your_database_name",
    "user": "your_username",
    "password": "your_password",
    "host": "localhost",
    "port": "5432"
}
🚀 Usage
Run the tool from the project root folder (where main.py is located).

Example 1: Get mapping for 2 tables

python main.py inv_grn_item inv_transaction_item --format json --out mapping.json

This will:
Fetch schema for the tables inv_grn_item and inv_transaction_item
Output the results in JSON format

Save the file as mapping.json

Example 2: Multiple tables
python main.py inv_grn_item inv_transaction inv_transaction_item vendor organization item purchase_order purchase_order_item purchase_order_goods_receipt_note_item --format json --out mapping.json

Example 3: Output as plain text
python main.py inv_grn_item vendor --format text --out mapping.txt
📂 Output Example
JSON
{
  "inv_grn_item": {
    "grn_item_id": "bigint",
    "grn_id": "bigint",
    "item_id": "bigint",
    "quantity": "numeric"
  },
  "vendor": {
    "vendor_id": "bigint",
    "name": "varchar",
    "address": "text"
  }
}
Text

Table: inv_grn_item
  - grn_item_id: bigint
  - grn_id: bigint
  - item_id: bigint
  - quantity: numeric

Table: vendor
  - vendor_id: bigint
  - name: varchar
  - address: text
✅ Tips
Always run commands with python main.py ...

Use --format json for structured outputs you can process later

Use --format text for human-readable mappings

The --out option lets you choose the output filename