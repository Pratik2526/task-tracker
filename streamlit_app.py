import streamlit as st
import requests

API_URL = 'https://task-tracker-5el8.onrender.com/api'

# ✅ Initialize session
if 'token' not in st.session_state:
    st.session_state['token'] = None

if 'email' not in st.session_state:
    st.session_state['email'] = None


# ---------------- AUTH ---------------- #

def register():
    st.header("Register")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        resp = requests.post(f"{API_URL}/register/", json={
            "email": email,
            "password": password
        })

        # if resp.status_code == 201:
        #     st.success("Registration successful!")
        # else:
        #     st.error(resp.json())
        if resp.status_code != 200:
            st.error(f"Backend Error {resp.status_code}: {resp.text}")
        else:
            st.success("Success!")


def login():
    st.header("Login")
    email = st.text_input("Email", key="login_email")
    password = st.text_input("Password", type="password", key="login_password")

    if st.button("Login"):
        resp = requests.post(f"{API_URL}/login/", json={
            "email": email,
            "password": password
        })

        if resp.status_code == 200:
            data = resp.json()

            # ✅ FIX: store JWT access token
            st.session_state['token'] = data.get('access')
            st.session_state['email'] = email

            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Login failed: " + str(resp.json()))


def logout():
    st.session_state['token'] = None
    st.session_state['email'] = None
    st.success("Logged out!")
    st.rerun()


# ---------------- TASKS ---------------- #

def list_tasks():
    st.header("Your Tasks")

    token = st.session_state.get('token')
    if not token:
        st.warning("Please login first.")
        return

    status = st.selectbox("Filter by status", ["", "todo", "in-progress", "done"])
    params = {"status": status} if status else {}

    headers = {"Authorization": f"Bearer {token}"}

    resp = requests.get(f"{API_URL}/tasks/", headers=headers, params=params)

    if resp.status_code == 200:
        tasks = resp.json()

        if not tasks:
            st.info("No tasks found.")
            return

        for t in tasks:
            with st.expander(f"{t['description']} | {t['status']}"):

                # ✅ Unique keys for inputs
                new_desc = st.text_input(
                    "Edit Description",
                    value=t['description'],
                    key=f"desc_{t['id']}"
                )

                new_status = st.selectbox(
                    "Edit Status",
                    ["todo", "in-progress", "done"],
                    index=["todo", "in-progress", "done"].index(t['status']),
                    key=f"status_{t['id']}"
                )

                # ✅ FIX: Unique button keys
                if st.button("Update", key=f"update_{t['id']}"):
                    update_data = {
                        "description": new_desc,
                        "status": new_status
                    }

                    upd_resp = requests.put(
                        f"{API_URL}/tasks/{t['id']}/",
                        headers=headers,
                        json=update_data
                    )

                    if upd_resp.status_code in (200, 201):
                        st.success("Task updated!")
                        st.rerun()
                    else:
                        st.error(upd_resp.text)

                if st.button("Delete", key=f"delete_{t['id']}"):
                    del_resp = requests.delete(
                        f"{API_URL}/tasks/{t['id']}/",
                        headers=headers
                    )

                    if del_resp.status_code == 204:
                        st.success("Task deleted!")
                        st.rerun()
                    else:
                        st.error("Delete failed.")

    else:
        st.error("Failed to fetch tasks.")


def create_task():
    st.header("Create Task")

    token = st.session_state.get('token')
    if not token:
        st.warning("Please login first.")
        return

    desc = st.text_input("Description")
    status = st.selectbox("Status", ["todo", "in-progress", "done"])

    if st.button("Create Task"):
        headers = {"Authorization": f"Bearer {token}"}

        data = {
            "description": desc,
            "status": status
        }

        resp = requests.post(f"{API_URL}/tasks/", headers=headers, json=data)

        if resp.status_code == 201:
            st.success("Task created!")
            st.rerun()
        else:
            st.error("Failed: " + str(resp.json()))


# ---------------- MAIN ---------------- #

def main():
    st.title("Task Tracker App")

    # ✅ Sidebar login status
    if st.session_state.get('token'):
        st.sidebar.success(f"Logged in as {st.session_state.get('email')}")
        if st.sidebar.button("Logout"):
            logout()
    else:
        st.sidebar.warning("Not logged in")

    menu = ["Register", "Login", "List Tasks", "Create Task"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Register":
        register()
    elif choice == "Login":
        login()
    elif choice == "List Tasks":
        list_tasks()
    elif choice == "Create Task":
        create_task()


if __name__ == "__main__":
    main()