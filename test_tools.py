"""Directly test the functions in tools.py to see how relative/absolute paths behave.

Bypasses the agent/LLM, calling the functions directly to save API calls and run fast.
Usage (from the project root): python test_tools.py
"""

import os

import tools

print("Current working directory (cwd):", os.getcwd())
print()

# 1. list_files -- relative path vs absolute path
print("--- list_files ---")
print("Relative path 'source':", tools.list_files("source"))

abs_source = os.path.abspath("source")
print(f"Absolute path '{abs_source}':", tools.list_files(abs_source))
print()

# 2. read_file -- relative path vs absolute path
print("--- read_file ---")
print("Relative path 'source/notes.txt':")
print(tools.read_file("source/notes.txt"))

abs_notes = os.path.abspath("source/notes.txt")
print(f"Absolute path '{abs_notes}':")
print(tools.read_file(abs_notes))
print()

# 3. copy_file -- relative path vs absolute path
print("--- copy_file ---")
print(tools.copy_file("source/hello.txt", "backup/hello_relative_test.txt"))

abs_hello = os.path.abspath("source/hello.txt")
abs_dest = os.path.abspath("backup/hello_absolute_test.txt")
print(tools.copy_file(abs_hello, abs_dest))
print()

print("Contents of backup folder now:", tools.list_files("backup"))
