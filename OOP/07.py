class Task:
    def __init__(self, title, description, due_date , status):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status

    def display_task(self):
        print(f"Title : {self.title}")
        print(f"Description : {self.description}")
        print(f"Due_Date : {self.due_date}")
        print(f"Status : {self.status}")
        print('------------------------------------------')
    def mark_as_complete(self):
        self.status = 'complete'


task1 = Task('Review syntax', 'Review how to create a clss ','2024-09-28','imcomplete')
task2 = Task('Review syntax', 'Review how to create  an object','2024-09-29','imcomplete')

task1.display_task()
task2.display_task()

task1.mark_as_complete()
task1.display_task()