import tkinter as tk

list = []

def ttask():
    task = entry.get()
    if task != "":
        list.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
def delete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        listbox.delete(index)
        list.pop(index)

root = tk.Tk(screenName=None, baseName=None, className='To-Do-List', useTk=1)
lable = tk.Label(root, text="input")
entry = tk.Entry(root)
lable.grid(row=0, column=0)
entry.grid(row=0, column=1)
button = tk.Button(root, text="Add Task", command = ttask)
button.grid(row=1, column=0, columnspan=2)
listbox = tk.Listbox(root)
listbox.grid(row=2, column=0, columnspan=2)
delete_btn = tk.Button(root, text="Delete Task", command=delete_task)
delete_btn.grid(row=3, column=0, columnspan=2)
root.mainloop()