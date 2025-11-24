import tkinter as tk
from tkinter import scrolledtext, messagebox

def gaussian_elimination_with_steps(matrix, steps_text, result_text):
    """
    Perform Gaussian Elimination with step-by-step explanation.
    Handles unique solutions, infinite solutions, and no solutions.
    """
    n = len(matrix)
    steps_text.insert(tk.END, f"Start: Initial augmented matrix:\n{format_matrix(matrix)}\n\n")
    
    # Forward Elimination with Pivoting
    for i in range(n):
        # Find the row with the largest absolute value in column i (pivoting)
        max_row = i
        for k in range(i+1, n):
            if abs(matrix[k][i]) > abs(matrix[max_row][i]):
                max_row = k
        
        # Swap rows if necessary
        if max_row != i:
            matrix[i], matrix[max_row] = matrix[max_row], matrix[i]
            steps_text.insert(tk.END, f"Step: Swapped row {i+1} with row {max_row+1} for a larger pivot.\nMatrix now:\n{format_matrix(matrix)}\n\n")
        
        # Check if pivot is effectively zero
        if abs(matrix[i][i]) < 1e-10:
            # Check for infinite or no solutions
            all_zero = all(abs(matrix[i][j]) < 1e-10 for j in range(n))
            if all_zero and abs(matrix[i][n]) < 1e-10:
                steps_text.insert(tk.END, "Note: System has infinite solutions (dependent equations).\n")
                result_text.insert(tk.END, "Infinite solutions exist.\n")
                return None
            else:
                steps_text.insert(tk.END, "Error: System is inconsistent (no solution).\n")
                result_text.insert(tk.END, "No solution exists.\n")
                return None
        
        # Eliminate elements below the pivot
        for j in range(i+1, n):
            factor = matrix[j][i] / matrix[i][i]
            for k in range(i, n+1):
                matrix[j][k] -= factor * matrix[i][k]
            steps_text.insert(tk.END, f"Step: Subtracted {factor:.2f} times row {i+1} from row {j+1}.\nMatrix now:\n{format_matrix(matrix)}\n\n")
    
    # Back Substitution
    x = [0] * n
    for i in range(n-1, -1, -1):
        x[i] = matrix[i][n] / matrix[i][i]
        for j in range(i-1, -1, -1):
            matrix[j][n] -= matrix[j][i] * x[i]
        steps_text.insert(tk.END, f"Step: Solved for variable x{i+1} = {x[i]:.2f}.\n")
    
    # Display the final result
    result_text.insert(tk.END, "Final Result:\n")
    for idx, val in enumerate(x, start=1):
        result_text.insert(tk.END, f"x{idx} = {val:.2f}\n")
    return x

def format_matrix(matrix):
    """Format the matrix for display."""
    return '\n'.join([' '.join(f'{val:.2f}' for val in row) for row in matrix])

# Global variables for dynamic inputs
entries = []  # List to hold Entry widgets for the matrix
matrix_frame = None  # Frame to hold the matrix inputs

def generate_matrix_inputs():
    global entries, matrix_frame
    try:
        n = int(num_equations_entry.get())
        if n <= 0 or n > 20:
            raise ValueError("Number of equations must be between 1 and 20.")
        
        # Clear previous inputs if any
        if matrix_frame:
            matrix_frame.destroy()
        entries = []
        
        # Create a frame for the matrix inputs
        matrix_frame = tk.Frame(root, bg="#f0f0f0")
        matrix_frame.pack(pady=10)
        
        # Labels for variables
        tk.Label(matrix_frame, text="Variables:", bg="#f0f0f0", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5, pady=5)
        for j in range(n):
            tk.Label(matrix_frame, text=f"x{j+1}", bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=j+1, padx=5, pady=5)
        tk.Label(matrix_frame, text="Constant (b)", bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=n+1, padx=5, pady=5)
        
        # Create entries for each equation
        for i in range(n):
            tk.Label(matrix_frame, text=f"Eq {i+1}:", bg="#f0f0f0", font=("Arial", 10)).grid(row=i+1, column=0, padx=5, pady=5)
            row_entries = []
            for j in range(n + 1):  # n coefficients + 1 constant
                entry = tk.Entry(matrix_frame, width=8, font=("Arial", 10))
                entry.grid(row=i+1, column=j+1, padx=5, pady=5)
                row_entries.append(entry)
            entries.append(row_entries)
        
        messagebox.showinfo("Success", f"Matrix inputs generated for {n} equations.")
    
    except ValueError as e:
        messagebox.showerror("Input Error", str(e))

def solve_equations():
    try:
        n = int(num_equations_entry.get())
        if not entries or len(entries) != n:
            raise ValueError("Please generate matrix inputs first.")
        
        # Read the matrix from entries
        matrix = []
        for row_entries in entries:
            row = []
            for entry in row_entries:
                val = entry.get().strip()
                if not val:
                    raise ValueError("All fields must be filled.")
                row.append(float(val))
            matrix.append(row)
        
        # Clear previous texts
        steps_text.delete("1.0", tk.END)
        result_text.delete("1.0", tk.END)
        
        # Solve
        result = gaussian_elimination_with_steps(matrix, steps_text, result_text)
        if result:
            messagebox.showinfo("Success!", "Equations solved successfully. Check the result below.")
        else:
            messagebox.showerror("Error", "System is unsolvable.")
    
    except ValueError as e:
        messagebox.showerror("Input Error", str(e))

def clear_all():
    num_equations_entry.delete(0, tk.END)
    if matrix_frame:
        matrix_frame.destroy()
    steps_text.delete("1.0", tk.END)
    result_text.delete("1.0", tk.END)
    global entries
    entries = []

# Create the GUI
root = tk.Tk()
root.title("Solve Equations with Gaussian Elimination")
root.geometry("800x800")
root.configure(bg="#f0f0f0")
root.resizable(True, True)

# Input for number of equations
tk.Label(root, text="Number of equations (n):", bg="#f0f0f0", font=("Arial", 12)).pack(pady=5)
num_equations_entry = tk.Entry(root, font=("Arial", 12))
num_equations_entry.pack(pady=5)

# Button to generate matrix inputs
generate_button = tk.Button(root, text="Generate Matrix Inputs", command=generate_matrix_inputs, bg="#2196F3", fg="white", font=("Arial", 12))
generate_button.pack(pady=10)

# Solve button
solve_button = tk.Button(root, text="Solve Equations", command=solve_equations, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
solve_button.pack(pady=10)

# Clear button
clear_button = tk.Button(root, text="Clear All", command=clear_all, bg="#f44336", fg="white", font=("Arial", 12))
clear_button.pack(pady=5)

# Text for steps
tk.Label(root, text="Steps and Explanation:", bg="#f0f0f0", font=("Arial", 12, "bold")).pack(pady=5)
steps_text = scrolledtext.ScrolledText(root, width=60, height=15, font=("Courier", 10), bg="#e8f5e8")
steps_text.pack(pady=5)

# Text for final result
tk.Label(root, text="Final Result:", bg="#f0f0f0", font=("Arial", 12, "bold")).pack(pady=5)
result_text = scrolledtext.ScrolledText(root, width=60, height=5, font=("Arial", 14, "bold"), bg="#fff3cd", fg="#856404")
result_text.pack(pady=5)

root.mainloop()
