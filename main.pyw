import tkinter as tk
from tkinter import messagebox, ttk

# --- 1. Comprehensive Pharmacy Database (18 Medicines) ---
inventory = {
    "Paracetamol": {"stock": 150, "cost_price": 2.0, "retail_price": 3.0, "expiry": "2027-12-31"},
    "Amoxicillin": {"stock": 45,  "cost_price": 10.0, "retail_price": 15.0, "expiry": "2026-09-15"},
    "Insulin":     {"stock": 8,   "cost_price": 180.0, "retail_price": 250.0, "expiry": "2026-06-15"},
    "Panadol":     {"stock": 5,   "cost_price": 2.5, "retail_price": 4.0, "expiry": "2026-08-01"},
    "Augmentin":   {"stock": 30,  "cost_price": 45.0, "retail_price": 60.0, "expiry": "2027-04-10"},
    "Ponstan":     {"stock": 85,  "cost_price": 3.0,  "retail_price": 5.0, "expiry": "2028-01-20"},
    "Disprin":     {"stock": 200, "cost_price": 1.0,  "retail_price": 2.0, "expiry": "2027-11-15"},
    "Flagyl":      {"stock": 12,  "cost_price": 6.0,  "retail_price": 9.5, "expiry": "2026-10-05"},
    "Brufen":      {"stock": 120, "cost_price": 4.0,  "retail_price": 6.5, "expiry": "2027-08-22"},
    "Ascard":      {"stock": 90,  "cost_price": 5.0,  "retail_price": 8.0, "expiry": "2026-12-05"},
    "Entamizole":  {"stock": 65,  "cost_price": 7.0,  "retail_price": 11.0, "expiry": "2027-05-18"},
    "Softin":      {"stock": 50,  "cost_price": 8.0,  "retail_price": 13.5, "expiry": "2027-10-30"},
    "Arinac":      {"stock": 75,  "cost_price": 6.5,  "retail_price": 10.0, "expiry": "2026-11-12"},
    "Surbex-Z":    {"stock": 40,  "cost_price": 18.0, "retail_price": 25.0, "expiry": "2028-03-15"},
    "Risek":       {"stock": 35,  "cost_price": 22.0, "retail_price": 32.0, "expiry": "2027-07-19"},
    "Loprin":      {"stock": 110, "cost_price": 2.0,  "retail_price": 3.5, "expiry": "2027-01-25"},
    "Calpol":      {"stock": 95,  "cost_price": 3.0,  "retail_price": 5.0, "expiry": "2026-09-09"},
    "Avil":        {"stock": 7,   "cost_price": 1.5,  "retail_price": 3.0, "expiry": "2027-02-14"}
}

# --- 2. System Core Functions ---
def update_treeview(filter_text=""):
    """Updates the table display and filters items live based on starting letters"""
    for item in tree.get_children():
        tree.delete(item)
    
    for medicine, details in inventory.items():
        # Magic Filter Logic: Matches if medicine name STARTS WITH typed text
        if filter_text == "" or medicine.lower().startswith(filter_text.lower()):
            stock_val = details["stock"]
            status = "Normal"
            if stock_val <= 10:
                status = "⚠️ LOW STOCK"
                
            tree.insert("", tk.END, values=(
                medicine, 
                stock_val, 
                f"Rs. {details['retail_price']}", 
                details['expiry'], 
                status
            ))

def on_search_type(event):
    """Triggers live filtering system on every keyboard stroke"""
    typed_text = entry_med.get().strip()
    update_treeview(typed_text)

def process_billing():
    """Handles medicine dispensing, stock update, and live profit logging"""
    med_name = entry_med.get().strip().capitalize()
    qty_str = entry_qty.get().strip()
    
    if not med_name or not qty_str:
        messagebox.showerror("System Error", "Please fill in all mandatory fields!")
        return
        
    if med_name not in inventory:
        messagebox.showerror("Not Found", f"'{med_name}' is not registered in inventory.")
        return
        
    try:
        qty = int(qty_str)
    except ValueError:
        messagebox.showerror("Error", "Quantity must be a valid numerical value!")
        return
        
    available_stock = inventory[med_name]["stock"]
    if qty > available_stock:
        messagebox.showwarning("Stock Issue", f"Insufficient stock! Only {available_stock} units left.")
        return
        
    # Financial Calculations
    r_price = inventory[med_name]["retail_price"]
    c_price = inventory[med_name]["cost_price"]
    
    total_bill = qty * r_price
    total_cost = qty * c_price
    earned_profit = total_bill - total_cost
    
    # Update Database State
    inventory[med_name]["stock"] -= qty
    
    # Refresh Table View (Clears search filter automatically after processing)
    update_treeview()
    
    # Update Live Screen Invoice
    receipt_text = f"=== PHARMACY INVOICE ===\n\n"
    receipt_text += f"Medicine: {med_name}\n"
    receipt_text += f"Quantity Dispensed: {qty}\n"
    receipt_text += f"Retail Price/Tab: Rs. {r_price:.2f}\n"
    receipt_text += f"-------------------------\n"
    receipt_text += f"💵 Total Bill: Rs. {total_bill:.2f}\n"
    receipt_text += f"📈 Net Profit: Rs. {earned_profit:.2f}\n"
    receipt_text += f"-------------------------\n"
    receipt_text += "📢 Note: Counsel patient on dosage before handover."
    
    lbl_receipt.config(text=receipt_text)
    messagebox.showinfo("Success", f"Prescription Dispensed Successfully!")
    
    # Reset Entry Boxes
    entry_med.delete(0, tk.END)
    entry_qty.delete(0, tk.END)

# --- 3. Graphical UI Layout Setup ---
root = tk.Tk()
root.title("Advanced Pharmacy Management & Search System")
root.geometry("780x640") # Height is kept perfectly balanced to prevent text clipping
root.configure(bg="#f4f6f9")

# Top Branding Header
lbl_title = tk.Label(root, text="PHARMACY MANAGEMENT & LIVE SEARCH SYSTEM", font=("Arial", 14, "bold"), bg="#2c3e50", fg="white", pady=12)
lbl_title.pack(fill=tk.X)

# --- Frame 1: Live Stock Inventory Display ---
frame_top = tk.LabelFrame(root, text=" Live Stock Inventory ", font=("Arial", 10, "bold"), bg="#f4f6f9", padx=10, pady=10)
frame_top.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)

columns = ("medicine", "stock", "retail_price", "expiry", "status")
tree = ttk.Treeview(frame_top, columns=columns, show="headings", height=6)
tree.heading("medicine", text="Medicine Name")
tree.heading("stock", text="Stock Available")
tree.heading("retail_price", text="Retail Price")
tree.heading("expiry", text="Expiry Date")
tree.heading("status", text="Alert Status")

tree.column("medicine", width=150)
tree.column("stock", width=100, anchor=tk.CENTER)
tree.column("retail_price", width=100, anchor=tk.CENTER)
tree.column("expiry", width=120, anchor=tk.CENTER)
tree.column("status", width=120, anchor=tk.CENTER)
tree.pack(fill=tk.BOTH, expand=True)

# Scrollbar for smooth scrolling through 18 medicines
scrollbar = ttk.Scrollbar(tree, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)

# --- Frame 2: Prescription Entry & Billing Panel ---
frame_bottom = tk.Frame(root, bg="#f4f6f9")
frame_bottom.pack(padx=15, pady=10, fill=tk.X)

frame_input = tk.LabelFrame(frame_bottom, text=" Prescription Dispenser Gateway ", font=("Arial", 10, "bold"), bg="#f4f6f9", padx=10, pady=10)
frame_input.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

tk.Label(frame_input, text="Medicine Name:", bg="#f4f6f9", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
entry_med = tk.Entry(frame_input, font=("Arial", 10), width=20)
entry_med.grid(row=0, column=1, pady=5, padx=5)

# KEY BINDING: Binds the search text entry box with live filter function
entry_med.bind("<KeyRelease>", on_search_type)

tk.Label(frame_input, text="Prescribed Qty:", bg="#f4f6f9", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
entry_qty = tk.Entry(frame_input, font=("Arial", 10), width=20)
entry_qty.grid(row=1, column=1, pady=5, padx=5)

btn_dispense = tk.Button(frame_input, text="⚡ Dispense & Calculate Profit", font=("Arial", 10, "bold"), bg="#27ae60", fg="white", command=process_billing, cursor="hand2")
btn_dispense.grid(row=2, column=0, columnspan=2, pady=15, sticky=tk.EW)

# --- Frame 3: Invoice & Profit Output Display ---
frame_receipt = tk.LabelFrame(frame_bottom, text=" Sales Invoice & Profit Log ", font=("Arial", 10, "bold"), bg="#ffffff", padx=10, pady=10, relief=tk.SOLID, bd=1, width=320)
frame_receipt.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
frame_receipt.pack_propagate(False)

lbl_receipt = tk.Label(frame_receipt, text="Awaiting system input...\nNo active transactions.", font=("Courier", 10), bg="#ffffff", fg="#555555", justify=tk.LEFT, anchor=tk.NW)
lbl_receipt.pack(fill=tk.BOTH, expand=True)

# Launch system with all 18 items populated
update_treeview()
root.mainloop()