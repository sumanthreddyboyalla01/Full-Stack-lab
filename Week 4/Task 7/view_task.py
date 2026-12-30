def view_tasks(tasks):
    for number, task in enumerate(tasks, 1):
        print(f"{number}. {task['name']} - {'Done' if task['done'] else 'Pending'}")
    print(f"Total tasks: {len(tasks)}")
