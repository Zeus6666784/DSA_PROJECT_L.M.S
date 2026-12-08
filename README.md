# Library Management System

![Python 3](https://img.shields.io/badge/Python%203-305B86?style=flat-square) ![Data structures](https://img.shields.io/badge/Data%20structures-67518A?style=flat-square)

A terminal-based library catalogue that uses ordinary borrowing and search operations to demonstrate classical data structures.

| Try this | What happens internally |
| --- | --- |
| Look up a title | Linear search checks the catalogue |
| Find a book by ID | Records are sorted before binary search |
| Display tree traversals | Inorder, preorder, and postorder visit the same tree in different orders |
| Undo a supported action | A stack tracks the action to reverse |

## Run and explore

```sh
python LIBRARY_MANAGEMENT_SYSTEM_DSA_PROJECT.py
```

Add two books with different IDs, borrow a copy, then search for the same book by title and by ID. Select the traversal option to compare visit order. The program uses the Python standard library and keeps records in memory for the session.
