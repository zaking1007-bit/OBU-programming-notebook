# Streamlit Setup (Student Laptops)

In both units, your team's spec or brief becomes a **web app written in Python** with [Streamlit](https://streamlit.io/). Streamlit turns one `.py` file into a page in your web browser. You never write HTML, CSS, or JavaScript: every line is Python you can read.

You'll run the AI's code on **your own laptop** and test it yourself, so set this up once, in class, during Week 1.

## 1. Check Python
Open a terminal (macOS: Terminal; Windows: PowerShell) and run:

```bash
python3 --version     # macOS
py --version          # Windows
```

You need **Python 3.10 or newer**.

## 2. Install Streamlit
```bash
python3 -m pip install streamlit     # macOS
py -m pip install streamlit          # Windows
```

It downloads for a minute or two. That's the only package these units use.

## 3. Run a test app
Make a folder for the unit, and in it a file named `hello.py`:

```python
import streamlit as st

st.title("Hello, Bison!")
name = st.text_input("Your name")
if st.button("Say hi"):
    st.write("Hi, " + name + "!")
```

In the terminal, go to that folder and run:

```bash
python3 -m streamlit run hello.py    # macOS
py -m streamlit run hello.py         # Windows
```

Your browser opens to `http://localhost:8501` with the app. Type a name and click the button.

- The first time, Streamlit may ask for an email address in the terminal. Just press Enter.
- To stop the app, click in the terminal and press **Ctrl+C**.
- After you change the `.py` file, click **Rerun** in the top-right corner of the page, or choose **Always rerun**.

## How Streamlit works (one idea to know)
**Every time you click a button or change a box, Streamlit runs your whole file again from the top.** A normal variable starts over on every click. Anything that must survive a click goes in `st.session_state` (or in a file):

```python
if "count" not in st.session_state:
    st.session_state.count = 0          # runs only the first time
if st.button("Add one"):
    st.session_state.count = st.session_state.count + 1
st.write("Count:", st.session_state.count)
```

This is the most common bug in AI-written Streamlit code, so it's worth knowing when you test.

## If something goes wrong
| Problem | Fix |
|---------|-----|
| `streamlit: command not found` | Use the `python3 -m streamlit run …` (or `py -m streamlit run …`) form above. |
| `No module named streamlit` | The install went to a different Python. Install and run with the same command (`python3 -m pip …` then `python3 -m streamlit …`). |
| `Port 8501 is in use` | Another app is still running. Stop it with Ctrl+C, or use the new address Streamlit prints. |
| The browser didn't open | Open `http://localhost:8501` yourself. |
| Install is blocked on your laptop | Tell the instructor. Pair with a teammate for now; everyone still tests. |
