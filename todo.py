def todo():
    task = []
    while True:
        print("TO do list using python")
        print("1.Add new task")
        print("2.Show task")
        print("3.Mark task as done")
        print("4.Exit")
        choice = int(input("enter your choice:"))
        if choice == 1:
            how_many = int(input("How many task gonna add ?: "))
            for i in range(how_many):
                todoo = str(input ("enter your task: "))
                task.append({"tasks":todoo,"done":False})
                print("Task added")
        elif choice == 2:
            print("\nShowing all tasks:")
            for i, t in enumerate(task):
                status = "Done" if t["done"] else "Not Done"
                print(f"{i + 1}. {t['tasks']} - {status}")

        elif choice == 3:
            print("mark task as done")
        elif choice == 3:
            print("\nTasks:")
            for i, t in enumerate(task):
                status = "Done" if t["done"] else "Not Done"
                print(f"{i + 1}. {t['tasks']} - {status}")
            
            task_index = int(input("Enter the task number to mark as done: ")) - 1
            if 0 <= task_index < len(task):
                task[task_index]["done"] = True
                print("Task marked as done!")
            else:
                print("Invalid task number.")
        elif choice ==3:
            if not task:
                print("No tasks available to mark as done.")
            else:
                print("\nTasks:")
                for i, t in enumerate(task):
                    status = "Done" if t["done"] else "Not Done"
                    print(f"{i + 1}. {t['tasks']} - {status}")
                
                task_index = int(input("Enter the task number to mark as done: ")) - 1
                if 0 <= task_index < len(task):
                    task[task_index]["done"] = True
                    print("Task marked as done!")
                else:
                    print("Invalid task number.")

        elif choice == 4:
            break
todo()






# def todo():
#     task = []
#     while True:
#         print("\nTO-DO List using Python")
#         print("1. Add new task")
#         print("2. Show tasks")
#         print("3. Mark task as done")
#         print("4. Exit")

#         choice = int(input("Enter your choice: "))

#         if choice == 1:
#             how_many = int(input("How many tasks to add? "))
#             for i in range(how_many):
#                 todoo = input("Enter your task: ")
#                 task.append({"tasks": todoo, "done": False})
#                 print("Task added!")

#         elif choice == 2:
#             print("\nShowing all tasks:")
#             for i, t in enumerate(task):
#                 status = "Done" if t["done"] else "Not Done"
#                 print(f"{i + 1}. {t['tasks']} - {status}")

#         elif choice == 3:
#             if not task:
#                 print("No tasks available to mark as done.")
#             else:
#                 print("\nTasks:")
#                 for i, t in enumerate(task):
#                     status = "Done" if t["done"] else "Not Done"
#                     print(f"{i + 1}. {t['tasks']} - {status}")
                
#                 task_index = int(input("Enter the task number to mark as done: ")) - 1
#                 if 0 <= task_index < len(task):
#                     task[task_index]["done"] = True
#                     print("Task marked as done!")
#                 else:
#                     print("Invalid task number.")

#         elif choice == 4:
#             print("Bye!")
#             break

#         else:
#             print("Invalid choice. Please try again.")
# todo()
