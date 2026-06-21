FILEPATH = "todos.txt"
def get_todos():
    """This function Read the filepath and returns its content"""
    with open(FILEPATH, 'r') as file:
        todos_list = file.readlines()
    return todos_list

def update_todos(todosList):
    with open(FILEPATH, 'w') as file:
        file.writelines(todosList)

if __name__ == "__main__":
    print("Hello")