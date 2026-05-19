import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

conn = sqlite3.connect("inventory.db")

c = conn.cursor()

c.execute(
    '''CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, description TEXT, quantity INTEGER, price REAL)''')


def display_infor():
    product_text.delete(1.0, tk.END)

    sort_order = "DESC" if combo_sort.get() == "Descending" else "ASC"

    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM products ORDER BY id {sort_order}")
    products = cursor.fetchall()
    conn.close()

    if not products:
        product_text.insert(tk.END, "Database Is Empty.\n")
    else:
        for product in products:
            product_text.insert(tk.END, f"ID: {product[0]}\n")
            product_text.insert(tk.END, f"Name: {product[1]}\n")
            product_text.insert(tk.END, f"Description: {product[2]}\n")
            product_text.insert(tk.END, f"Quantity: {product[3]}\n")
            product_text.insert(tk.END, f"Price: R{product[4]:.2f}\n")
            product_text.insert(tk.END, "_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _\n")

    lbl_total.config(text=f"Total products: {len(products)}")


def add_btn():
    name = ent_name.get()
    description = ent_description.get()
    quantity = ent_quantity.get()
    price = ent_price.get()

    if not name or not quantity.isdigit() or not price.replace('.', '', 1).isdigit():
        messagebox.showerror("Error Message!", "Please insert valid product details.")
        return

    quantity = int(quantity)
    price = float(price)

    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO products (name, description, quantity, price) VALUES (?, ?, ?, ?)",
                   (name, description, quantity, price))
    conn.commit()
    conn.close()

    display_infor()
    clear_input()
    messagebox.showinfo("Add Product", "Product was added successfully.")


def update_btn():
    selected_id = simpledialog.askinteger("Update Product", "Enter the product ID to update:")

    if selected_id is None:
        return

    name = ent_name.get()
    description = ent_description.get()
    quantity = ent_quantity.get()
    price = ent_price.get()

    if not name or not quantity.isdigit() or not price.replace('.', '', 1).isdigit():
        messagebox.showerror("Error Message!", "Please enter valid product details.")

        return

    quantity = int(quantity)
    price = float(price)

    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE products SET name = ?, description = ?, quantity = ?, price = ? WHERE id = ?",
                   (name, description, quantity, price, selected_id))
    conn.commit()
    conn.close()

    display_infor()
    clear_input()
    messagebox.showinfo("Update Product", "Product was updated successfully.")


def delete_btn():
    selected_id = simpledialog.askinteger("Delete Product", "Enter the Product ID to delete:")

    if selected_id is None:
        return

    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = ?", (selected_id,))
    conn.commit()
    conn.close()

    display_infor()
    clear_input()
    messagebox.showinfo("Delete Product", "Product was deleted successfully.")


def clear_input():
    ent_name.delete(0, tk.END)
    ent_description.delete(0, tk.END)
    ent_quantity.delete(0, tk.END)
    ent_price.delete(0, tk.END)


root = tk.Tk()
root.title("Inventory Management System")
root.geometry("600x400")

lbl_name = tk.Label(root, text="Name:")
lbl_name.grid(row=0, column=0, sticky="w", padx=5, pady=5)

ent_name = tk.Entry(root)
ent_name.grid(row=0, column=1, padx=5, pady=5, sticky="w")

lbl_description = tk.Label(root, text="Description:")
lbl_description.grid(row=1, column=0, sticky="w", padx=5, pady=5)

ent_description = tk.Entry(root)
ent_description.grid(row=1, column=1, padx=5, pady=5, sticky="w")

lbl_quantity = tk.Label(root, text="Quantity:")
lbl_quantity.grid(row=2, column=0, sticky="w", padx=5, pady=5)

ent_quantity = tk.Entry(root)
ent_quantity.grid(row=2, column=1, padx=5, pady=5, sticky="w")

lbl_price = tk.Label(root, text="Price:")
lbl_price.grid(row=3, column=0, sticky="w", padx=5, pady=5)

ent_price = tk.Entry(root)
ent_price.grid(row=3, column=1, padx=5, pady=5, sticky="w")

btn_add_product = tk.Button(root, text="Add Product", command=add_btn)
btn_add_product.grid(row=4, column=0, padx=5, pady=5, sticky="w")

btn_update_product = tk.Button(root, text="Update Product", command=update_btn)
btn_update_product.grid(row=4, column=1, padx=5, pady=5, sticky="w")

btn_delete_product = tk.Button(root, text="Delete Product", command=delete_btn)
btn_delete_product.grid(row=4, column=2, padx=5, pady=5, sticky="w")

frame = tk.Frame(root)
frame.grid(row=5, column=0, sticky="w", columnspan=3, padx=5, pady=5)

product_text = tk.Text(frame, height=10, width=60)
product_text.grid(row=5, column=0, sticky='nsew')

scroll_bar_display = tk.Scrollbar(frame, command=product_text.yview)
scroll_bar_display.grid(row=5, column=1, sticky='ns')

product_text.config(yscrollcommand=scroll_bar_display.set)

frame.grid_rowconfigure(0, weight=1)
frame.grid_columnconfigure(0, weight=1)

lbl_sort = tk.Label(root, text="Sort by:")
lbl_sort.grid(row=6, column=0, sticky="w", padx=5, pady=5)

options = ["Ascending", "Descending"]
combo_sort = ttk.Combobox(root, values=options)
combo_sort.grid(row=6, column=1, padx=5, pady=5, sticky="w")

lbl_total = tk.Label(root, text="Total products:")
lbl_total.grid(row=7, column=0, padx=5, pady=5, sticky="w")

display_infor()

root.mainloop()
