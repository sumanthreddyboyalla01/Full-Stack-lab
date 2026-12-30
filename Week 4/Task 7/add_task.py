def add_task(tasks, name):
    name = name.strip()
    if not name:
        return False
    tasks.append({"name": name, "done": False})
    return True
