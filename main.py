import json


class Task:
    id = 0

    def __init__(self, title, desc, priority):
        self.title = title
        self.desc = desc
        self.priority = priority
        self.comp = False
        self.id = Task.id
        Task.id += 1

    def complete(self):
        self.comp = True

    def display(self):
        print(f"[{self.id}] ", end= "")
        print("[✓]" if self.comp else "[ ]", end= " ")
        print(f"{self.title.capitalize()}")
        print(f"Priority: {self.priority}")
        print(f"Description: {self.desc}")
        print()

def find_task():
    uid = input("Enter task id: ")
    if uid.isnumeric():
        for task in tasks:
            if task.id == int(uid):
                return task
    print(f"Task with id {uid} not found.")
    return None

def create_task():
    while True:
        title = input("Enter task title: ").strip()
        if title == "":
            print("Invalid title.")
            continue
        break

    desc = input("Enter description: ")
    while True:
        priority = input("Priority (low/medium/high): ").lower().strip()
        if priority not in ('low', 'medium', 'high') and priority != "":
            print("Invalid priority.")
            continue
        elif priority == "":
            priority = "medium"
        break
    tasks.append(Task(title=title, desc=desc, priority=priority))
    print("Task created.")

def delete_task():
    task = find_task()
    if task is None:
        return
    tasks.remove(task)
    print("Task deleted.")

def complete_task():
    task = find_task()
    if task is None:
        return
    if task.comp:
        print("Task already completed.")
        return
    task.complete()
    print("Task completed.")

def show_tasks():
    if tasks:
        for task in tasks:
            task.display()
    else:
        print("No tasks available.")

def initialize_save():
    data = {'id': 0, 'tasks': []}
    try:
        with open('save.json', 'x') as file:
            json.dump(data, file, indent=4)
    except FileExistsError:
        pass

def load_tasks_save():
    with open('save.json', 'r') as file:
        data = json.load(file)
        for saved_task in data['tasks']:
            task = Task(saved_task['title'], saved_task['desc'], saved_task['priority'])

            task.id = saved_task['id']
            task.comp = saved_task['comp']

            tasks.append(task)
        Task.id = data['id']

def save():
    task_data = [task.__dict__ for task in tasks]
    data = {'id': Task.id, 'tasks': task_data}
    with open('save.json', 'w') as save_file:
        json.dump(data, save_file, indent=4)

def main():
    initialize_save()
    load_tasks_save()
    print("Welcome to TaskFlow!")
    print("\n1. View Tasks")
    print("2. Add task")
    print("3. Complete task")
    print("4. Delete task")
    print("5. exit")
    while True:
        try:
            option = int(input("Select an option: "))
        except ValueError:
            print("Invalid option.")
            continue

        if option in range(1, 6):
            if option == 1:
                show_tasks()
            if option == 2:
                create_task()
                save()
            if option == 3:
                complete_task()
                save()

            if option == 4:
                delete_task()
                save()
            if option == 5:
                save()
                break
        else:
            print("Invalid option.")
            continue



if __name__ == '__main__':
    tasks = []
    main()