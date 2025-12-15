import streamlit as st
with open("version_check.txt", "w") as f:
    f.write(st.__version__)
