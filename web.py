import streamlit as st
import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)
    st.session_state["new_todo"] = ""  # Clear the input box after adding


st.title("My Todo App")
st.subheader("This is My todo app.")
st.write("This App Increases your productivity")

# Display checkboxes and store checked states in session_state
for index, todo in enumerate(todos):
    st.checkbox(todo, key=f"todo_{index}")

# Button to complete selected todos
if st.button("Complete Selected"):
    # Collect unchecked todos to keep
    todos = [todo for index, todo in enumerate(todos) if not st.session_state.get(f"todo_{index}", False)]
    functions.write_todos(todos)
    # Clear checked states from session state for completed todos
    for key in list(st.session_state.keys()):
        if key.startswith("todo_"):
            del st.session_state[key]
    st.rerun()

st.text_input(label="", placeholder="Add new todo...", on_change=add_todo, key="new_todo")
