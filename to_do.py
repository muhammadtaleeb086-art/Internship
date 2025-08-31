FILENAME = "tasks.txt"

def load_task():
  try:
   with open (FILENAME , "r") as file:
    task = [line.strip() for line in file.readlines()]
  except FileNotFoundError:
   task = []
   return task 
  
def save_task(tasks):
 with open(FILENAME , "w") as file :
  for task in tasks:
   file.write(task + "\n")

def show_tasks(tasks):
 if not tasks:
  print("No tasks found")
 else:
  print("\n Your To-do list : ")
  for i, task in enumerate(tasks, 1):
   print("")
