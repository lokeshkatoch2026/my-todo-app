import streamlit as st

from functions import get_todos, update_todos


def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    update_todos(todos)
    st.session_state["new_todo"] = ""

todos = get_todos()
st.title("My todo App")
st.subheader("Manage List")
st.write("This will help you in tracking day-day activities")

for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        update_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="", placeholder="Add new todo",on_change=add_todo, key='new_todo')