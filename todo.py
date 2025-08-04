#todo_app.py
TODO_FILE = "tasks.txt"
   
def load_tasks():
    try:
        with open(TODO_FILE,"r")as file:
            return [line.strip()for line in file.readlines()]
    except FileNotFoundError:
        return[] 

def save_tasks(tasks):
    with open(TODO_FILE,"w") as file:
        for task in tasks:
            file.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("No tasks found") 
    else:
        print("\n your tasks")   
        for i,task in enumerate(tasks,start=1):
            print(f"{i}. {task}")   
        print() 

def add_tasks(tasks):
    task = input("Enter a new task:").strip() 
    if task:
           tasks.append("[ ] " + task) 
           save_tasks(tasks) 
           print("task added")
    else:
        print("task cannot be empty")

def mark_done(tasks):
    show_tasks(tasks) 
    try:
        task_num = int(input("Enter task number to mark as done:"))
        if 1<= task_num <= len(tasks):
            if tasks[task_num-1].startswith("[✓]"):
                print("task already completed")
            else:
                tasks[task_num-1] = tasks[task_num-1].replace("[]","[✓]",1)   
                save_tasks(tasks)
                print("Task marked as done")
        else:
            print("invalid task number")
    except ValueError:
        print("please enter valid number.")

def delete_task(tasks):
    show_tasks(tasks)    
    try:
        task_num = int(input("Enter task number to delete:"))
        if 1<= task_num <= len(tasks):
            removed = tasks.pop(task_num-1)
            save_tasks(tasks) 
            print(f"deleted : {removed}")
        else:
            print("invalid task number") 
    except ValueError:
        print("plese Enter a valid number")

def main():
    print("To do list app")
    print("------------------")

    tasks = load_tasks()

    while True:
        print("\nChoose an option")
        print("1. Add tasks")
        print("2. view tasks")
        print("3. Mark as done")
        print("4. delete task")
        print("5. EXIT")                                  
        
        choice = input("Enter a choice:")

        if choice == '1':
            add_tasks(tasks)
        elif choice == '2' :
            show_tasks(tasks)
        elif choice == '3':
            mark_done(tasks) 
        elif  choice == '4':
            delete_task(tasks)   
        elif choice == '5':
            print("Exiting to do App , Have a creative day")
            break
        else:
            print("invalid choice,try again")

if __name__ == "__main__":
 main()                       