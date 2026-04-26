import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

DATA_FILE = "employees.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_data(employees):
    with open(DATA_FILE, "w") as f:
        json.dump(employees, f, indent=2)

BG        = "#0F0F1A"
SURFACE   = "#1A1A2E"
CARD      = "#16213E"
ACCENT    = "#127387"
ACCENT2   = "#7B2FBE"
SUCCESS   = "#096C3C"
DANGER    = "#FF3D71"
TEXT      = "#E8EAF6"
SUBTEXT   = "#2B45C3"
BORDER    = "#2D2D4E"
HEADER_BG = "#0D1117"

class InvoiceTracker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Employee Invoice Tracker")
        self.geometry("880x560")
        self.minsize(700, 450)
        self.configure(bg=BG)
        self.resizable(True, True)

        self.employees = load_data()
        self.selected_index = None

        self._build_styles()
        self._build_ui()
        self._refresh_table()

    def _build_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Treeview",
            background=CARD, foreground=TEXT, fieldbackground=CARD,
            rowheight=36, font=("Consolas", 11), borderwidth=0, relief="flat")
        style.configure("Treeview.Heading",
            background=HEADER_BG, foreground=ACCENT,
            font=("Consolas", 11, "bold"), relief="flat", borderwidth=0)
        style.map("Treeview",
            background=[("selected", ACCENT2)],
            foreground=[("selected", TEXT)])
        style.configure("Vertical.TScrollbar",
            background=SURFACE, troughcolor=BG, borderwidth=0,
            relief="flat", arrowcolor=ACCENT)

    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg=HEADER_BG, height=56)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)
        tk.Label(header, text="◈  EMPLOYEE INVOICE TRACKER",
                 bg=HEADER_BG, fg=ACCENT,
                 font=("Consolas", 15, "bold")).pack(side="left", padx=24, pady=14)

        # Body
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=20, pady=16)

        # Left form panel
        left = tk.Frame(body, bg=BG, width=270)
        left.pack(side="left", fill="y", padx=(0, 16))
        left.pack_propagate(False)
        self._build_form(left)

        # Right table panel
        right = tk.Frame(body, bg=SURFACE, bd=0, highlightthickness=1,
                         highlightbackground=BORDER)
        right.pack(side="left", fill="both", expand=True)
        self._build_table(right)

    def _build_form(self, parent):
        card = tk.Frame(parent, bg=CARD, bd=0, highlightthickness=1,
                        highlightbackground=BORDER)
        card.pack(fill="x", pady=(0, 12))

        tk.Label(card, text="ADD / EDIT EMPLOYEE", bg=CARD, fg=ACCENT,
                 font=("Consolas", 11, "bold")).pack(anchor="w", padx=16, pady=(14, 8))
        tk.Frame(card, bg=BORDER, height=1).pack(fill="x", padx=16)

        f = tk.Frame(card, bg=CARD)
        f.pack(fill="x", padx=16, pady=12)

        self.entries = {}

        def field(label, key, is_combo=False):
            tk.Label(f, text=label, bg=CARD, fg=SUBTEXT,
                     font=("Consolas", 9, "bold")).pack(anchor="w", pady=(8, 2))
            var = tk.StringVar()
            if is_combo:
                ttk.Combobox(f, textvariable=var,
                             values=["Engineering","Design","Marketing","Finance",
                                     "HR","Operations","Sales","Management",
                                     "IT Support","Legal"],
                             font=("Consolas", 11), state="normal").pack(fill="x", ipady=5)
            else:
                tk.Entry(f, textvariable=var, bg=SURFACE, fg=TEXT,
                         insertbackground=ACCENT, relief="flat", font=("Consolas", 11),
                         highlightthickness=1, highlightbackground=BORDER,
                         highlightcolor=ACCENT).pack(fill="x", ipady=6)
            self.entries[key] = var

        field("NAME", "name")
        field("DEPARTMENT", "dept", is_combo=True)
        field("SALARY (NPR)", "salary")

        btn_frame = tk.Frame(card, bg=CARD)
        btn_frame.pack(fill="x", padx=16, pady=(8, 16))
        self._btn(btn_frame, "＋  ADD",    SUCCESS, "#004D40", self.add_employee   ).pack(side="left", fill="x", expand=True, padx=(0,4), ipady=8)
        self._btn(btn_frame, "✎  UPDATE", ACCENT,  "#002233", self.update_employee).pack(side="left", fill="x", expand=True, padx=4,    ipady=8)
        self._btn(btn_frame, "✕  CLEAR",  SUBTEXT, "#1A1A2E", self.clear_form     ).pack(side="left", fill="x", expand=True, padx=(4,0), ipady=8)

        # Total payroll stat only
        stat_card = tk.Frame(parent, bg=CARD, bd=0, highlightthickness=1,
                             highlightbackground=BORDER)
        stat_card.pack(fill="x", pady=(4, 0))
        self.stat_inner = tk.Frame(stat_card, bg=CARD)
        self.stat_inner.pack(fill="x", padx=16, pady=14)
        tk.Label(self.stat_inner, text="TOTAL PAYROLL", bg=CARD, fg=SUBTEXT,
                 font=("Consolas", 9, "bold")).pack(anchor="w")
        self.payroll_lbl = tk.Label(self.stat_inner, text="NPR 0", bg=CARD, fg=SUCCESS,
                                     font=("Consolas", 16, "bold"))
        self.payroll_lbl.pack(anchor="w")

    def _btn(self, parent, text, fg, bg, cmd):
        return tk.Button(parent, text=text, bg=bg, fg=fg,
                         activebackground=BORDER, activeforeground=fg,
                         relief="flat", font=("Consolas", 10, "bold"),
                         cursor="hand2", bd=0,
                         highlightthickness=1, highlightbackground=fg,
                         command=cmd)

    def _build_table(self, parent):
        top_bar = tk.Frame(parent, bg=HEADER_BG)
        top_bar.pack(fill="x")
        tk.Label(top_bar, text="INVOICE RECORDS", bg=HEADER_BG, fg=ACCENT,
                 font=("Consolas", 11, "bold")).pack(side="left", padx=16, pady=12)
        tk.Frame(parent, bg=BORDER, height=1).pack(fill="x")

        cols = ("Name", "Department", "Salary (NPR)")
        tree_frame = tk.Frame(parent, bg=CARD)
        tree_frame.pack(fill="both", expand=True)

        scroll = ttk.Scrollbar(tree_frame, orient="vertical", style="Vertical.TScrollbar")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings",
                                  yscrollcommand=scroll.set, selectmode="browse")
        scroll.config(command=self.tree.yview)
        scroll.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

        for col, w in zip(cols, [240, 180, 180]):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="w", minwidth=80)

        self.tree.tag_configure("even", background=CARD)
        self.tree.tag_configure("odd",  background="#131528")
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        # Delete button
        del_frame = tk.Frame(parent, bg=HEADER_BG)
        del_frame.pack(fill="x", side="bottom")
        tk.Frame(del_frame, bg=BORDER, height=1).pack(fill="x")
        self._btn(del_frame, "🗑  DELETE SELECTED", DANGER, "#1A0A0A",
                  self.delete_employee).pack(side="right", padx=16, pady=10, ipady=6, ipadx=10)

    def add_employee(self):
        name = self.entries["name"].get().strip()
        dept = self.entries["dept"].get().strip()
        sal  = self.entries["salary"].get().strip()
        if not name or not dept or not sal:
            messagebox.showwarning("Missing Fields", "All three fields are required.")
            return
        try:
            sal_val = float(sal.replace(",", ""))
        except ValueError:
            messagebox.showerror("Invalid Salary", "Please enter a valid numeric salary.")
            return
        self.employees.append({"name": name, "department": dept, "salary": sal_val})
        save_data(self.employees)
        self._refresh_table()
        self.clear_form()

    def update_employee(self):
        if self.selected_index is None:
            messagebox.showinfo("No Selection", "Click a row to select an employee first.")
            return
        name = self.entries["name"].get().strip()
        dept = self.entries["dept"].get().strip()
        sal  = self.entries["salary"].get().strip()
        if not name or not dept or not sal:
            messagebox.showwarning("Missing Fields", "All three fields are required.")
            return
        try:
            sal_val = float(sal.replace(",", ""))
        except ValueError:
            messagebox.showerror("Invalid Salary", "Please enter a valid numeric salary.")
            return
        self.employees[self.selected_index].update(
            {"name": name, "department": dept, "salary": sal_val})
        save_data(self.employees)
        self._refresh_table()
        self.clear_form()

    def delete_employee(self):
        if self.selected_index is None:
            messagebox.showinfo("No Selection", "Click a row to select an employee first.")
            return
        emp = self.employees[self.selected_index]
        if messagebox.askyesno("Confirm Delete", f"Delete '{emp['name']}'?"):
            self.employees.pop(self.selected_index)
            save_data(self.employees)
            self.selected_index = None
            self._refresh_table()
            self.clear_form()

    def clear_form(self):
        for var in self.entries.values():
            var.set("")
        self.selected_index = None
        self.tree.selection_remove(self.tree.selection())

    def on_select(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        tags = self.tree.item(sel[0], "tags")
        try:
            idx = int(tags[0])
        except (IndexError, ValueError):
            return
        self.selected_index = idx
        emp = self.employees[idx]
        self.entries["name"].set(emp["name"])
        self.entries["dept"].set(emp["department"])
        self.entries["salary"].set(f"{emp['salary']:,.0f}")

    def _refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for i, emp in enumerate(self.employees):
            tag = "even" if i % 2 == 0 else "odd"
            self.tree.insert("", "end", tags=(str(i), tag), values=(
                emp["name"], emp["department"], f"NPR {emp['salary']:,.0f}"))
        total = sum(e["salary"] for e in self.employees)
        self.payroll_lbl.config(text=f"NPR {total:,.0f}")

if __name__ == "__main__":
    app = InvoiceTracker()
    app.mainloop()