print("1. Add Task")
print("2. View Tasks")
print("3. Delete Task")
print("4. Exit")
while True:
    try:
        choice = int(input("Choose an option: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    if choice == 1:
        try:
            task = input("Enter a task: ")
        except Exception as e:
            print("enter a valid task.")
        else:
            with open("tasks.txt", "a") as file:
                file.write(task + "\n")
    elif choice == 2:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
        for i in tasks:
            print("Tasks:" + i.strip())
    elif choice == 3:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
        for i in range(0, len(tasks)):
            print(str(i+1) + ". " + tasks[i].strip())
        try:
            task_num = int(input("Enter the number of the task to delete: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        try:
            tasks.pop(task_num-1)
        except IndexError:
            print("Invalid task number.")
        else:
            with open("tasks.txt", "w") as file:
                file.writelines(tasks)
    elif choice == 4:
        break
    else:
        print("Invalid option. Please try again.")