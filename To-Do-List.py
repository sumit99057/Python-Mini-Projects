import os

def clear_screen():
    # This command clears the terminal for a cleaner look on linux
    os.system('clear')

def show_menu():
    print("\n--- MintTasker Menu ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

def main():
    tasks = []

    while True:
        show_menu()
        choice = input("\nChoose an option (1-4): ")

        if choice == '1':
            clear_screen()
            print("--- Your Tasks ---")
            if not tasks:
                print("Your list is empty!")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

        elif choice == '2':
            new_task = input("Enter the task: ")
            tasks.append(new_task)
            print("Task added!")

        elif choice == '3':
            if not tasks:
                print("Nothing to remove.")
            else:
                try:
                    task_num = int(input("Enter the numer to remove: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"Removed: {removed}")
                    else: 
                        print("Invelid number.")
                except ValueError:
                    print("Please enter a valid number.")
        
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
    