import pandas as pd
import mysql.connector
import os

# ---------------- MySQL Connection ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@Simran12",  # <-- replace with your MySQL password
    database="pizza_sales_dbb"
)
cursor = conn.cursor()

# ---------------- Folder containing CSVs ----------------
csv_folder = r"C:\Users\DELL\Downloads\Pizza-Sales-main\pizza_sales_dashboard"

# ---------------- CSV Files and Columns ----------------
csv_files = {
    "pizza_types": {
        "filename": "pizza_types.csv",
        "columns": ["pizza_type_id","name","category","ingredients"]
    },
    "pizzas": {
        "filename": "pizzas.csv",
        "columns": ["pizza_id","pizza_type_id","size","price"]
    },
    "orders": {
        "filename": "orders.csv",
        "columns": ["order_id","date","time"]
    },
    "order_details": {
        "filename": "order_details (4).csv",
        "columns": ["order_details_id","order_id","pizza_id","quantity"]
    }
}

# ---------------- Function to import CSV into MySQL ----------------
def import_csv_to_mysql(table_name, file_path, columns):
    # Check if file exists
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return

    try:
        # Read CSV into DataFrame
        df = pd.read_csv(file_path, encoding='latin1')
    except Exception as e:
        print(f"❌ Error reading {file_path}: {e}")
        return

    if df.empty:
        print(f"⚠️ {file_path} is empty!")
        return

    # Insert each row into MySQL
    for _, row in df.iterrows():
        try:
            values = [row[col] for col in columns]
            placeholders = ','.join(['%s'] * len(columns))
            col_names = ','.join(columns)
            sql = f"INSERT IGNORE INTO {table_name} ({col_names}) VALUES ({placeholders})"
            cursor.execute(sql, values)
        except Exception as e:
            print(f"❌ Error inserting row {row.to_dict()} into {table_name}: {e}")

    print(f"✅ Successfully imported {file_path} into {table_name}")

# ---------------- Import all CSVs ----------------
for table_name, info in csv_files.items():
    file_path = os.path.join(csv_folder, info["filename"])
    import_csv_to_mysql(table_name, file_path, info["columns"])

# ---------------- Commit and Close ----------------
conn.commit()
conn.close()
print("🎉 All CSVs imported successfully!")

