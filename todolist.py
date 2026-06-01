todo_list = []

while True:
    print("\n==== To Do List Menu ====")
    print("1. Create Task")
    print("2. Read Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter Your Choice (1-5): ") 

    if choice == "1":
        task = input("Enter Task: ")
        todo_list.append(task)
        print("Task Added Successfully")

# Read

    elif choice == "2":
        if len(todo_list) == 0:
            print("No task Available")
        else:
            print("\nYour Task")  

            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task} ")


# update

    elif choice == "3":
        if len(todo_list) == 0:
            print("No task Available in update")
        else:    
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}.{task} ")

            try:
                task_no = int(input("Enter task number to Updated"))  
                if i <= task_no <= len(todo_list):
                    new_task = input("Enter New Task")
                    todo_list[task_no - 1] = new_task
                    print("Task Updated Successfully")
                else:
                    print("Invalid Task Number") 

            except ValueError:
                print("Enter the Valid Number") 

# delete

    elif choice == "4":
        if len(todo_list) == 0:
            print("No Task available to delete") 
        else:      
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}.{task} ")  

            try:
                task_no = int(input("Enter task number to delete"))  
                if i <= task_no <= len(todo_list):
                    deleted_task = todo_list.pop(task_no - 1)
                    print(f"Deleted '{deleted_task}' Deleted Successfully")
                else:
                    print("Invalid Task Number") 

            except ValueError:
                    print("Enter the Valid Number")               

# exit

    elif choice == "5":
        print("Thank You for Using To Do List!")
        break

    else:
        print("Invalid Choice, Please Valid Number")

