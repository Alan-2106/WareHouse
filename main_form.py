import tkinter as tk
from tkinter import ttk, messagebox
from database import *
from change_password import show_change_pw

def focus_next(event, next_widget):
    next_widget.focus_set()
    return "break"

def show_main_form(empno, name, purview, Dept):
    app = tk.Tk()
    app.title("Form Entry Demo")
    app.geometry("1000x600")

    fields = [
    ("Storage", 15),
    ("PN", 20),
    ("Input", 20),
    ("IQC Status", 25),
    ]

    entries = {}
    entries_order = []  
    
    row = 0
    for i, (label_text, width) in enumerate(fields):
        if label_text == "PN":
            row_frame = tk.Frame(app)
            row_frame.grid(row=row, column=0, columnspan=4, pady=3, sticky="w")

            # PN
            tk.Label(row_frame, text="PN:", width=15, anchor="e").pack(side="left", padx=5)
            entry_pn = tk.Entry(row_frame, width=20)
            entry_pn.pack(side="left", padx=5)
            entries["PN"] = entry_pn
            entries_order.append(entry_pn)
            
            # Input
            tk.Label(row_frame, text="Input Quantity:", width=15, anchor="e").pack(side="left", padx=5)
            entry_input = tk.Entry(row_frame, width=20)
            entry_input.pack(side="left", padx=5)
            entries["Input"] = entry_input
            entries_order.append(entry_input)
            
            row += 1
        elif label_text == "Input":
            continue
        else:
            row_frame = tk.Frame(app)
            row_frame.grid(row=row, column=0, columnspan=4, pady=3, sticky="w")

            tk.Label(row_frame, text=label_text+":", width=15, anchor="e").pack(side="left", padx=5)

            if label_text == "IQC Status":
                combo = ttk.Combobox(
                    row_frame,
                    values=["PASS", "REJECT", "CHECK", "PENDING"],
                    width=20,
                    state="readonly"
                )
                combo.pack(side="left", padx=5)
                entries[label_text] = combo
                entries_order.append(combo)
            else:
                entry = tk.Entry(row_frame, width=width)
                entry.pack(side="left", padx=5)
                entries[label_text] = entry
                entries_order.append(entry)
            row += 1
    

    # Treeview show data
    columns = ["IDX","Storage", "PN", "Input Quantity", "Input Time", "Input EMP", 
               "IQC Status", "Output Status", "Output Time", "Output EMP"]

    tree = ttk.Treeview(app, columns=columns, show="headings", height=10)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    tree.grid(row=len(fields), column=0, columnspan=2, sticky="nsew", padx=10, pady=10)

    scrollbar = ttk.Scrollbar(app, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=len(fields), column=2, sticky="ns")

    app.grid_rowconfigure(len(fields), weight=1)
    app.grid_columnconfigure(1, weight=1)
    
    
    #output all
    table = 'Warehouse'
    rows = search_all(table)
    for row in rows:
        print(row)
        it = row.INTIME
        ot = row.OUTTIME
        values = (row.idx, row.Storage, row.PN, row.INPUT, str(it), row.InputEMP, row.IQCStatus, row.OUTPUT,  str(it), row.OutputEMP)
        tree.insert('', 'end', values=values)
    
    # Search
    def search_pn():
        table = 'Warehouse'
        stor = entries_order[0].get().strip()
        pn = entries_order[1].get().strip()
        if (not stor) and (not pn):
            messagebox.showwarning("Storage and PN", "Please Input Storage and PN.")
            return
        else:
            if pn:
                if len(pn) != 13:
                    messagebox.showwarning("PN", "Please Check PN")
                    return
            if stor:
                if stor[0:2] != "SL":
                    messagebox.showwarning("Storage", "Please Check Storage")
                    return
        # Del table
        for item in tree.get_children():
            tree.delete(item)

        # Find data
        if stor and pn:
            rows = search_by_stor_pn(stor, pn, table)
        elif stor and not pn:
            rows = search_by_stor(stor, table)
        else:
            rows = search_by_pn(pn, table)

        if not rows:
            messagebox.showinfo("Not Found", f"Not Found")
        else:
            for row in rows:
                it = row.INTIME
                ot = row.OUTTIME
                values = (row.idx, row.Storage, row.PN, row.INPUT, str(it), row.InputEMP, row.IQCStatus, row.OUTPUT,  str(it), row.OutputEMP)
                tree.insert('', 'end', values=values)
    
    def search_pn_stor():
        table = 'Warehouse'
        stor = entries_order[0].get().strip()
        if (not stor):
            messagebox.showwarning("Storage and PN", "Please Input Storage and PN.")
            return
        else:
            if stor:
                if stor[0:2] != "SL":
                    messagebox.showwarning("Storage", "Please Check Storage")
                    return
        # Del table
        for item in tree.get_children():
            tree.delete(item)

        # Find data
        if stor:
            rows = search_by_stor(stor, table)

        if not rows:
            messagebox.showinfo("Not Found", f"Not Found PN: {stor}")
        else:
            for row in rows:
                print(row)
                it = row.INTIME
                ot = row.OUTTIME
                values = (row.idx, row.Storage, row.PN, row.INPUT, str(it), row.InputEMP, row.IQCStatus, row.OUTPUT,  str(it), row.OutputEMP)
                tree.insert('', 'end', values=values)
    
    def getdata():
        stor = entries_order[0].get().strip()
        pn = entries_order[1].get().strip()
        ip = entries_order[2].get().strip()
        iqc = entries_order[3].get().strip()
        
        if Dept == 'Warehouse': 
            if not stor:
                messagebox.showwarning("Storage", "Please Input Storage")
                return
            else:
                if stor[0:2] != "SL":
                    messagebox.showwarning("Storage Incorrect Format", "Please Check Storage")
                    return
            if not pn:
                messagebox.showwarning("PN", "Please Input PN")
                return
            else:
                if len(pn) != 13:
                    messagebox.showwarning("PN Incorrect Format", "Please Check PN")
                    return
            if not ip:
                messagebox.showwarning("Input Quantity", "Please Input Input Quantity")
                return
        else:
            if not iqc:
                messagebox.showwarning("IQC Status", "Please Input IQC Status")
                return

        
        return (stor, pn, ip, iqc)
    
    # upload
    def handle_upload():
        table = 'Warehouse'
        result = getdata()
        if result:
            stor, pn, ip, iqc = result
            if Dept == 'Warehouse':
                rows = search_by_pn(pn, table)
                if rows:
                    messagebox.showwarning("PN Duplicate", "Please Check PN")
                    return
                upload_record(stor, pn, ip, empno, table)
                messagebox.showinfo("Upload Success", f"Upload Success Storage = {stor}\nPN = {pn}\nInput Quantity = {ip}\nEMP Input = {empno}")
                entries_order[1].focus_set()
            else:
                IQC_update_record(pn, iqc, table)
                entries_order[3].focus_set()
              
    # delete
    def handle_delete():
        table = 'Warehouse'
        idx = entry_idx.get().strip()
        if not idx:
            messagebox.showwarning("ID", "Please Input (idx)")
            return

        confirm = messagebox.askyesno("Delete", f"Are you sure you want to delete idx = {idx}?")
        if confirm:
            delete_record(idx, table)
            messagebox.showinfo("Deleted", f"Deleted idx = {idx}!")
        else:
            messagebox.showinfo("Canceled", "Canceled!")

    # update
    def handle_update():
        table = 'Warehouse'
        idx = entry_idx.get().strip()
        if not idx:
            messagebox.showwarning("ID", "Please Input (idx)")
            return
        result = getdata()
        if result:
            pn, hw, sw, rm, empno, pr, sp, mfgsw, bl, wo = result
            update_record(pn, hw, sw, rm, mfgsw, pr, sp, bl, idx, wo, table)
            messagebox.showinfo("Update Success", f"Update Success IDX = {idx} PN = {pn}\nHW = {hw}\nSW = {sw}\nMFG_SW = {mfgsw}\nBootloader = {bl}\nProduction_Image = {pr}\nShipping_Image = {sp}\nSW_Build_Date = {sw_date}\nLast_Dload_Filename = {ldf}\nModel = {model}\nWork Order = {wo}")
    
    def Upload():
        handle_upload()
        search_pn_stor()
    
    def QC_Upload():
        handle_upload()
        search_pn()
    
    def Delete():
        handle_delete()
        search_pn()
    
    def Update():
        handle_update()
        search_pn()

    if Dept == 'Warehouse': 
        combo.config(state="disabled")
    else:
        entry_input.config(state="disabled")
        combo.config(state="normal")
        combo.focus_set()

    serch = tk.Button(app, text="Find", command=search_pn)
    serch.grid(row=1, column=2, padx=5, pady=5)
    
    upload = tk.Button(app, text="Upload", command=Upload)
    upload.grid(row=2, column=2, padx=5, pady=10)
    
    update = tk.Button(app, text="Update", command=Update)
    update.grid(row=3, column=2, padx=5, pady=10)
    
    app.after(0, lambda: entries_order[0].focus_set())
    for i, widget in enumerate(entries_order):
        def bind_focus(w=widget, idx=i):
            if Dept == 'Warehouse':
                if idx < len(entries_order) - 2:
                    w.bind("<Return>", lambda e, i=idx: entries_order[i+1].focus_set())
                else:
                    def handle_enter(event):
                        ip = entries_order[2].get().strip()
                        iqc = entries_order[3].get().strip()
                        if ip or iqc:
                            upload.invoke()
                        else:
                            serch.invoke()
                    w.bind("<Return>", handle_enter)
        bind_focus()
    # Change Password
    change = tk.Button(app, text="Change Password", command=lambda: show_change_pw(empno))
    change.grid(row=0, column=2, padx=5, pady=10)
    
    app.mainloop()