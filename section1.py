class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

    def mark_completed(self):
        self.completed = True


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def show_tasks(self):
        for task in self.tasks:
            print(task.title)


task1 = Task("Study Python")
task2 = Task("Complete coursework")

# Manage tasks
manager = TaskManager()
manager.add_task(task1)
manager.add_task(task2)

manager.show_tasks()

class Task:
    def __init__(self, title):
        self.title = title

    def show_task(self):
        print(self.title)


class RecurringTask(Task):
    def __init__(self, title, frequency):
        super().__init__(title)
        self.frequency = frequency

    def show_task(self):
        print(self.title, "-", self.frequency)


class HighPriorityTask(Task):
    def __init__(self, title):
        super().__init__(title)

    def show_task(self):
        print("HIGH PRIORITY:", self.title)


task1 = Task("Read Python notes")
task2 = RecurringTask("Exercise", "Daily")
task3 = HighPriorityTask("Submit coursework")

task1.show_task()
task2.show_task()
task3.show_task()

class Task:
    def __init__(self, title):
        self.title = title

    def show_task(self):
        print("Task:", self.title)


class RecurringTask(Task):
    def show_task(self):
        print("Recurring task:", self.title)


def display_task(task):
    task.show_task()


task1 = Task("Complete assignment")
task2 = RecurringTask("Read every day")

display_task(task1)
display_task(task2)

class Task:
    def __init__(self, title):
        self.title = title

    def mark_completed(self):
        print(self.title, "completed")

    def change_due_date(self, date):
        print("Due date changed to", date)


class RecurringTask(Task):
    def __init__(self, title, frequency):
        super().__init__(title)
        self.frequency = frequency

    def show_frequency(self):
        print("Frequency:", self.frequency)


task1 = Task("Submit report")
task1.mark_completed()
task1.change_due_date("30 November")

task2 = RecurringTask("Study Python", "Weekly")
task2.show_frequency()

class Task:
    def __init__(self, title):
        self.title = title


class RecurringTask(Task):
    def __init__(self, title, frequency):
        super().__init__(title)
        self.frequency = frequency


class TaskList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def show_tasks(self):
        for task in self.tasks:
            print(task.title)


task_list = TaskList()

task_list.add_task(Task("Complete Python lab"))
task_list.add_task(RecurringTask("Read lecture notes", "Daily"))

task_list.show_tasks()