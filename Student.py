import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

DB_FILE = "students.db"

class StudentDB:
    """Simple SQLite wrapper for student records."""
    def __init__(self, db_file=DB_FILE):
        self.conn = sqlite3.connect(db_file)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            course TEXT,
            marks REAL
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    def add_student(self, roll, name, course, marks):
        query = "INSERT INTO students (roll, name, course, marks) VALUES (?, ?, ?, ?)"
        cur = self.conn.cursor()
        try:
            cur.execute(query, (roll, name, course, marks))
            self.conn.commit()
            return cur.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Roll number already exists")

    def get_all(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id, roll, name, course, marks FROM students ORDER BY roll")
        return cur.fetchall()

    def find_by_roll(self, roll):
        cur = self.conn.cursor()
        cur.execute("SELECT id, roll, name, course, marks FROM students WHERE roll = ?", (roll,))
        return cur.fetchone()

    def update_student(self, student_id, roll, name, course, marks):
        query = "UPDATE students SET roll = ?, name = ?, course = ?, marks = ? WHERE id = ?"
        cur = self.conn.cursor()
        try:
            cur.execute(query, (roll, name, course, marks, student_id))
            self.conn.commit()
            return cur.rowcount
        except sqlite3.IntegrityError:
            raise ValueError("Roll number already exists")

    def delete_student(self, student_id):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.conn.commit()
        return cur.rowcount

    def close(self):
        self.conn.close()


class StudentApp(tk.Tk):
    def __init__(self, db: StudentDB):
        super().__init__()
        self.db = db
        self.title("Student Management System")
        self.geometry("800x500")
        self.resizable(False, False)

        self.selected_student_id = None

        self.create_widgets()
        self.load_students()

    def create_widgets(self):
        frm = ttk.Frame(self, padding=10)
        frm.pack(fill=tk.BOTH, expand=True)

        # Left: form
        left = ttk.Frame(frm)
        left.grid(row=0, column=0, sticky="ns", padx=(0,10))

        ttk.Label(left, text="Roll:").grid(row=0, column=0, sticky="w")
        self.roll_var = tk.StringVar()
        ttk.Entry(left, textvariable=self.roll_var).grid(row=0, column=1, pady=4)

        ttk.Label(left, text="Name:").grid(row=1, column=0, sticky="w")
        self.name_var = tk.StringVar()
        ttk.Entry(left, textvariable=self.name_var).grid(row=1, column=1, pady=4)

        ttk.Label(left, text="Course:").grid(row=2, column=0, sticky="w")
        self.course_var = tk.StringVar()
        ttk.Entry(left, textvariable=self.course_var).grid(row=2, column=1, pady=4)

        ttk.Label(left, text="Marks:").grid(row=3, column=0, sticky="w")
        self.marks_var = tk.StringVar()
        ttk.Entry(left, textvariable=self.marks_var).grid(row=3, column=1, pady=4)

        btn_frame = ttk.Frame(left)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=10)

        ttk.Button(btn_frame, text="Add", command=self.add_student).grid(row=0, column=0, padx=4)
        ttk.Button(btn_frame, text="Update", command=self.update_student).grid(row=0, column=1, padx=4)
        ttk.Button(btn_frame, text="Delete", command=self.delete_student).grid(row=0, column=2, padx=4)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).grid(row=0, column=3, padx=4)

        # Search
        search_frame = ttk.Frame(left)
        search_frame.grid(row=5, column=0, columnspan=2, pady=(10,0), sticky="we")
        self.search_var = tk.StringVar()
        ttk.Entry(search_frame, textvariable=self.search_var).grid(row=0, column=0, sticky="we")
        ttk.Button(search_frame, text="Search by Roll", command=self.search_student).grid(row=0, column=1, padx=4)

        # Right: treeview
        right = ttk.Frame(frm)
        right.grid(row=0, column=1, sticky="nsew")
        frm.columnconfigure(1, weight=1)

        cols = ("id", "roll", "name", "course", "marks")
        self.tree = ttk.Treeview(right, columns=cols, show="headings", selectmode="browse")
        self.tree.heading("id", text="ID")
        self.tree.column("id", width=40, anchor="center")
        self.tree.heading("roll", text="Roll")
        self.tree.column("roll", width=100)
        self.tree.heading("name", text="Name")
        self.tree.column("name", width=180)
        self.tree.heading("course", text="Course")
        self.tree.column("course", width=120)
        self.tree.heading("marks", text="Marks")
        self.tree.column("marks", width=80, anchor="center")

        vsb = ttk.Scrollbar(right, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=vsb.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        right.rowconfigure(0, weight=1)
        right.columnconfigure(0, weight=1)

        # Bind selection
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
        self.tree.bind("<Double-1>", self.on_tree_double_click)

        # Bottom: refresh and exit
        bottom = ttk.Frame(self, padding=(10,0))
        bottom.pack(fill=tk.X)
        ttk.Button(bottom, text="Refresh", command=self.load_students).pack(side=tk.LEFT)
        ttk.Button(bottom, text="Exit", command=self.on_exit).pack(side=tk.RIGHT)

    def add_student(self):
        roll = self.roll_var.get().strip()
        name = self.name_var.get().strip()
        course = self.course_var.get().strip()
        marks = self.marks_var.get().strip()

        if not roll or not name:
            messagebox.showwarning("Validation", "Roll and name are required.")
            return

        try:
            marks_val = float(marks) if marks else None
        except ValueError:
            messagebox.showwarning("Validation", "Marks should be a number.")
            return

        try:
            self.db.add_student(roll, name, course, marks_val)
            messagebox.showinfo("Success", "Student added.")
            self.clear_form()
            self.load_students()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def load_students(self):
        for it in self.tree.get_children():
            self.tree.delete(it)
        for row in self.db.get_all():
            self.tree.insert("", tk.END, values=row)

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        vals = self.tree.item(selected[0], "values")
        self.selected_student_id = vals[0]

    def on_tree_double_click(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        vals = self.tree.item(selected[0], "values")
        # populate form
        self.selected_student_id = vals[0]
        self.roll_var.set(vals[1])
        self.name_var.set(vals[2])
        self.course_var.set(vals[3])
        self.marks_var.set(vals[4] if vals[4] is not None else "")

    def search_student(self):
        roll = self.search_var.get().strip()
        if not roll:
            messagebox.showwarning("Validation", "Please enter a roll to search.")
            return
        row = self.db.find_by_roll(roll)
        if row:
            # focus tree on this
            for it in self.tree.get_children():
                if str(self.tree.item(it, "values")[1]) == str(roll):
                    self.tree.selection_set(it)
                    self.tree.focus(it)
                    self.tree.see(it)
                    self.on_tree_double_click(None)
                    return
        messagebox.showinfo("Not found", "No student with that roll number.")

    def update_student(self):
        if not self.selected_student_id:
            messagebox.showwarning("Select", "Select a student to update (double-click a row).")
            return
        roll = self.roll_var.get().strip()
        name = self.name_var.get().strip()
        course = self.course_var.get().strip()
        marks = self.marks_var.get().strip()

        if not roll or not name:
            messagebox.showwarning("Validation", "Roll and name are required.")
            return

        try:
            marks_val = float(marks) if marks else None
        except ValueError:
            messagebox.showwarning("Validation", "Marks should be a number.")
            return

        try:
            updated = self.db.update_student(self.selected_student_id, roll, name, course, marks_val)
            if updated:
                messagebox.showinfo("Success", "Student updated.")
                self.clear_form()
                self.load_students()
                self.selected_student_id = None
            else:
                messagebox.showerror("Error", "Update failed.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def delete_student(self):
        if not self.selected_student_id:
            messagebox.showwarning("Select", "Select a student to delete (double-click a row).")
            return
        if messagebox.askyesno("Confirm", "Are you sure you want to delete the selected student?"):
            deleted = self.db.delete_student(self.selected_student_id)
            if deleted:
                messagebox.showinfo("Deleted", "Student record deleted.")
                self.clear_form()
                self.load_students()
                self.selected_student_id = None
            else:
                messagebox.showerror("Error", "Delete failed.")

    def clear_form(self):
        self.selected_student_id = None
        self.roll_var.set("")
        self.name_var.set("")
        self.course_var.set("")
        self.marks_var.set("")
        self.search_var.set("")
        self.tree.selection_remove(self.tree.selection())

    def on_exit(self):
        self.db.close()
        self.destroy()


if __name__ == "__main__":
    db = StudentDB()
    app = StudentApp(db)
    app.mainloop()
