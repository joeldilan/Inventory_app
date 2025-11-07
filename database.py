import sqlite3

# --- Initialize Database ---
def init_db():
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            quantity INTEGER NOT NULL,
            unit_price REAL,
            description TEXT
        )
    """)
    conn.commit()
    conn.close()

# --- Add Item ---
def add_item(name, category, quantity, unit_price, description):
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute("""
        INSERT INTO items (name, category, quantity, unit_price, description)
        VALUES (?, ?, ?, ?, ?)
    """, (name, category, quantity, unit_price, description))
    conn.commit()
    conn.close()

# --- View All Items ---
def view_items():
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute("SELECT * FROM items")
    data = c.fetchall()
    conn.close()
    return data


# --- Update Item ---
def update_item(item_id, name, category, quantity, unit_price, description):
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute("""
        UPDATE items
        SET name=?, category=?, quantity=?, unit_price=?, description=?
        WHERE id=?
    """, (name, category, quantity, unit_price, description, item_id))
    conn.commit()
    conn.close()

# --- Delete Item ---
def delete_item(item_id):
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute("DELETE FROM items WHERE id=?", (item_id,))
    conn.commit()
    conn.close()

    # --- Create GRN & MRN Tables ---
def init_transactions_db():
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS grn (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            item_id INTEGER,
            quantity INTEGER,
            supplier TEXT,
            remarks TEXT,
            FOREIGN KEY(item_id) REFERENCES items(id)
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS mrn (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            item_id INTEGER,
            quantity INTEGER,
            department TEXT,
            remarks TEXT,
            FOREIGN KEY(item_id) REFERENCES items(id)
        )
    """)
    conn.commit()
    conn.close()

# --- Add GRN Entry ---
def add_grn(item_id, quantity, supplier, remarks, date):
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    # Add GRN record
    c.execute("INSERT INTO grn (date, item_id, quantity, supplier, remarks) VALUES (?, ?, ?, ?, ?)",
              (date, item_id, quantity, supplier, remarks))
    # Update stock
    c.execute("UPDATE items SET quantity = quantity + ? WHERE id = ?", (quantity, item_id))
    conn.commit()
    conn.close()

# --- Add MRN Entry ---
def add_mrn(item_id, quantity, department, remarks, date):
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    # Check stock
    c.execute("SELECT quantity FROM items WHERE id=?", (item_id,))
    current_qty = c.fetchone()[0]
    if current_qty < quantity:
        conn.close()
        return False  # insufficient stock
    # Add MRN record
    c.execute("INSERT INTO mrn (date, item_id, quantity, department, remarks) VALUES (?, ?, ?, ?, ?)",
              (date, item_id, quantity, department, remarks))
    # Update stock
    c.execute("UPDATE items SET quantity = quantity - ? WHERE id = ?", (quantity, item_id))
    conn.commit()
    conn.close()
    return True

# --- View Transactions ---
def view_grn():
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute("""
        SELECT g.id, g.date, i.name, g.quantity, g.supplier, g.remarks
        FROM grn g
        JOIN items i ON g.item_id = i.id
        ORDER BY g.id DESC
    """)
    data = c.fetchall()
    conn.close()
    return data

def view_mrn():
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute()

def view_mrn():
    conn = sqlite3.connect("data/inventory.db")
    c = conn.cursor()
    c.execute("""
        SELECT m.id, m.date, i.name, m.quantity, m.department, m.remarks
        FROM mrn m
        JOIN items i ON m.item_id = i.id
        ORDER BY m.id DESC
    """)
    data = c.fetchall()
    conn.close()
    return data

