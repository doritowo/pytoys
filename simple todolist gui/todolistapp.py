import tkinter as tk

root = tk.Tk()         # Create a window
root.title("To-Do List")
root.geometry("400x600")

label = tk.Label(root, text="TO-DO LIST!" , font=("Times New Roman", 20, "bold"))
label.pack()

task_entry = tk.Entry(root, width=40) # input field
task_entry.pack(pady=10)    # spacing

def task_add():
    task = task_entry.get() # acts like the input in normal python
    if task: 
        task_listbox.insert(tk.END,task) # add to list box
        task_entry.delete(0, tk.END) # clears input field
        task_save()

add_button = tk.Button(root, text="Add Task", command=task_add) #button(s)
add_button.pack(pady=5)

task_listbox = tk.Listbox(root, width=40, height=15)
task_listbox.pack(pady=10)

def task_delete():
    select = task_listbox.curselection() # select in task list
    if select:
        task_listbox.delete(select)
        task_save()

delete_button = tk.Button(root, text="Delete Task", command=task_delete) #button(s)
delete_button.pack(pady=5)

def task_check():
    select = task_listbox.curselection()
    if select:
        index = select[0]
        task = task_listbox.get(index)
        task_listbox.delete(index)
        task_listbox.insert(index, f"[Finished] {task}")
        task_save()

finish_button = tk.Button(root, text="Mark as Completed", command=task_check) #button(s)
finish_button.pack(pady=5)

try: # create "TASKS.txt" since does not exist YET
    with open("TASKS.txt", "r") as file: # read(r) reads or loads file 
        for line in file:
            task_listbox.insert(tk.END, line.strip())
except FileNotFoundError:
    pass

def task_save(): 
    with open("TASKS.txt", "w") as file: # write(w) saves file
        for i in range(task_listbox.size()):
            file.write(task_listbox.get(i) + "\n")


root.mainloop()        # Keeps thewindow open

