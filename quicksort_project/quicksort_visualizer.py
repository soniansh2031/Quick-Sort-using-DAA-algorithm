import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

class QuickSortVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("QuickSort Algorithm Visualizer")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        
        # Data and visualization variables
        self.data = []
        self.sorted_data = []
        self.comparison_count = 0
        self.swap_count = 0
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg="#f0f0f0")
        title_frame.pack(pady=10)
        
        title_label = tk.Label(title_frame, text="QuickSort Algorithm Visualizer", 
                              font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#333")
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame, text="Visualize how QuickSort works step by step", 
                                 font=("Arial", 12), bg="#f0f0f0", fg="#666")
        subtitle_label.pack()
        
        # Control panel
        control_frame = tk.Frame(self.root, bg="#f0f0f0")
        control_frame.pack(pady=10)
        
        # Data generation controls
        data_frame = tk.Frame(control_frame, bg="#f0f0f0")
        data_frame.pack(side=tk.LEFT, padx=20)
        
        tk.Label(data_frame, text="Data Size:", bg="#f0f0f0").pack()
        self.size_var = tk.StringVar(value="20")
        size_entry = tk.Entry(data_frame, textvariable=self.size_var, width=10)
        size_entry.pack(pady=5)
        
        generate_btn = tk.Button(data_frame, text="Generate Random Data", 
                                command=self.generate_data, bg="#4CAF50", fg="white",
                                font=("Arial", 10, "bold"))
        generate_btn.pack(pady=5)
        
        # Sorting controls
        sort_frame = tk.Frame(control_frame, bg="#f0f0f0")
        sort_frame.pack(side=tk.LEFT, padx=20)
        
        tk.Label(sort_frame, text="Sorting Speed:", bg="#f0f0f0").pack()
        self.speed_var = tk.StringVar(value="0.1")
        speed_entry = tk.Entry(sort_frame, textvariable=self.speed_var, width=10)
        speed_entry.pack(pady=5)
        
        sort_btn = tk.Button(sort_frame, text="Start QuickSort", 
                            command=self.start_sorting, bg="#2196F3", fg="white",
                            font=("Arial", 10, "bold"))
        sort_btn.pack(pady=5)
        
        # Reset button
        reset_btn = tk.Button(control_frame, text="Reset", 
                             command=self.reset_visualization, bg="#f44336", fg="white",
                             font=("Arial", 10, "bold"))
        reset_btn.pack(side=tk.LEFT, padx=20)
        
        # Statistics panel
        stats_frame = tk.Frame(self.root, bg="#f0f0f0")
        stats_frame.pack(pady=10)
        
        self.comparison_label = tk.Label(stats_frame, text="Comparisons: 0", 
                                        font=("Arial", 12), bg="#f0f0f0")
        self.comparison_label.pack(side=tk.LEFT, padx=20)
        
        self.swap_label = tk.Label(stats_frame, text="Swaps: 0", 
                                  font=("Arial", 12), bg="#f0f0f0")
        self.swap_label.pack(side=tk.LEFT, padx=20)
        
        self.time_label = tk.Label(stats_frame, text="Time: 0.00s", 
                                  font=("Arial", 12), bg="#f0f0f0")
        self.time_label.pack(side=tk.LEFT, padx=20)
        
        # Visualization canvas
        self.canvas = tk.Canvas(self.root, width=850, height=400, bg="white")
        self.canvas.pack(pady=20)
        
        # Legend
        legend_frame = tk.Frame(self.root, bg="#f0f0f0")
        legend_frame.pack()
        
        tk.Label(legend_frame, text="Legend:", bg="#f0f0f0", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
        tk.Label(legend_frame, text="  Pivot ", bg="orange", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Label(legend_frame, text="  Comparing ", bg="yellow").pack(side=tk.LEFT, padx=5)
        tk.Label(legend_frame, text="  Sorted ", bg="green", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Label(legend_frame, text="  Unsorted ", bg="lightblue").pack(side=tk.LEFT, padx=5)
        
        # Generate initial data
        self.generate_data()
        
    def generate_data(self):
        try:
            size = int(self.size_var.get())
            if size <= 0 or size > 100:
                messagebox.showerror("Error", "Please enter a data size between 1 and 100")
                return
                
            self.data = [random.randint(10, 400) for _ in range(size)]
            self.sorted_data = self.data.copy()
            self.comparison_count = 0
            self.swap_count = 0
            self.update_statistics()
            self.draw_bars()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for data size")
            
    def draw_bars(self, pivot_idx=None, comparing_idx=None, sorted_indices=None):
        self.canvas.delete("all")
        
        if not self.data:
            return
            
        if sorted_indices is None:
            sorted_indices = set()
            
        # Calculate bar dimensions
        canvas_width = 850
        canvas_height = 400
        bar_width = canvas_width / len(self.data) - 2
        max_value = max(self.data) if self.data else 1
        
        # Draw bars
        for i, value in enumerate(self.data):
            x1 = i * (bar_width + 2) + 2
            y1 = canvas_height - (value / max_value) * (canvas_height - 20)
            x2 = x1 + bar_width
            y2 = canvas_height
            
            # Determine color based on state
            if i in sorted_indices:
                color = "green"  # Sorted
            elif i == pivot_idx:
                color = "orange"  # Pivot
            elif i == comparing_idx:
                color = "yellow"  # Comparing
            else:
                color = "lightblue"  # Unsorted
                
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
            
            # Draw value on top of bar
            self.canvas.create_text(x1 + bar_width/2, y1 - 10, text=str(value), font=("Arial", 8))
            
        self.canvas.update()
        
    def update_statistics(self):
        self.comparison_label.config(text=f"Comparisons: {self.comparison_count}")
        self.swap_label.config(text=f"Swaps: {self.swap_count}")
        
    def reset_visualization(self):
        self.comparison_count = 0
        self.swap_count = 0
        self.time_label.config(text="Time: 0.00s")
        self.update_statistics()
        self.generate_data()
        
    def quicksort_visual(self, arr, low, high, sorted_indices):
        if low < high:
            # Partition the array and get the pivot index
            pi = self.partition_visual(arr, low, high, sorted_indices)
            
            # Mark the pivot as sorted
            sorted_indices.add(pi)
            self.draw_bars(pivot_idx=pi, sorted_indices=sorted_indices)
            time.sleep(float(self.speed_var.get()))
            
            # Recursively sort elements before and after partition
            self.quicksort_visual(arr, low, pi - 1, sorted_indices)
            self.quicksort_visual(arr, pi + 1, high, sorted_indices)
            
    def partition_visual(self, arr, low, high, sorted_indices):
        # Choose the rightmost element as pivot
        pivot = arr[high]
        pivot_idx = high
        
        # Index of smaller element (indicates right position of pivot)
        i = low - 1
        
        for j in range(low, high):
            # Update visualization
            self.comparison_count += 1
            self.update_statistics()
            self.draw_bars(pivot_idx=pivot_idx, comparing_idx=j, sorted_indices=sorted_indices)
            time.sleep(float(self.speed_var.get()))
            
            # If current element is smaller than or equal to pivot
            if arr[j] <= pivot:
                # Increment index of smaller element
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                self.swap_count += 1
                self.update_statistics()
                
                # Update visualization after swap
                self.draw_bars(pivot_idx=pivot_idx, comparing_idx=j, sorted_indices=sorted_indices)
                time.sleep(float(self.speed_var.get()))
                
        # Place pivot in correct position
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        self.swap_count += 1
        self.update_statistics()
        
        # Update visualization after final swap
        self.draw_bars(pivot_idx=pivot_idx, comparing_idx=i+1, sorted_indices=sorted_indices)
        time.sleep(float(self.speed_var.get()))
        
        return i + 1
        
    def start_sorting(self):
        if not self.data:
            messagebox.showerror("Error", "Please generate data first")
            return
            
        try:
            speed = float(self.speed_var.get())
            if speed <= 0:
                messagebox.showerror("Error", "Speed must be greater than 0")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid speed value")
            return
            
        # Start timing
        start_time = time.time()
        
        # Perform quicksort with visualization
        sorted_indices = set()
        self.quicksort_visual(self.data, 0, len(self.data) - 1, sorted_indices)
        
        # Mark all elements as sorted
        for i in range(len(self.data)):
            sorted_indices.add(i)
        self.draw_bars(sorted_indices=sorted_indices)
        
        # End timing
        end_time = time.time()
        elapsed_time = end_time - start_time
        self.time_label.config(text=f"Time: {elapsed_time:.2f}s")
        
        messagebox.showinfo("Sorting Complete", f"QuickSort completed in {elapsed_time:.2f} seconds!")

# Algorithm explanation panel
class AlgorithmExplanation:
    def __init__(self, parent):
        self.frame = tk.Frame(parent, bg="#f0f0f0")
        self.frame.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Title
        title = tk.Label(self.frame, text="QuickSort Algorithm Explanation", 
                        font=("Arial", 16, "bold"), bg="#f0f0f0")
        title.pack(pady=5)
        
        # Explanation text
        explanation = """
QuickSort is a highly efficient divide-and-conquer sorting algorithm. Here's how it works:

1. Choose a 'pivot' element from the array.
2. Partition the array so that:
   - Elements less than the pivot come before it
   - Elements greater than the pivot come after it
3. Recursively apply the above steps to the sub-arrays.

Time Complexity:
- Best/Average Case: O(n log n)
- Worst Case: O(n²) - when the pivot is always the smallest or largest element

Space Complexity: O(log n) - due to recursive calls

Key Features:
- In-place sorting (requires only O(log n) extra space)
- Not stable (relative order of equal elements may change)
- Generally faster than other O(n log n) algorithms
        """
        
        text_frame = tk.Frame(self.frame, bg="#f0f0f0")
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        text_widget = tk.Text(text_frame, wrap=tk.WORD, font=("Arial", 10))
        text_widget.insert(tk.END, explanation)
        text_widget.config(state=tk.DISABLED)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        text_widget.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=text_widget.yview)

def main():
    root = tk.Tk()
    app = QuickSortVisualizer(root)
    
    # Add explanation panel
    explanation_panel = AlgorithmExplanation(root)
    
    root.mainloop()

if __name__ == "__main__":
    main()