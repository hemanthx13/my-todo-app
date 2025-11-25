FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """
    Read the Text file and return the list
    of the to-do items.
    """
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local

#print(help(get_todos)) # Shows the Doc String

def write_todos(todos_arg, filepath=FILEPATH):
    """
    Write the todo items in test file
    """
    with open(filepath, "w") as file:
        file.writelines(todos_arg)

if __name__=="__main__":
    print("Hello")
    print(get_todos())