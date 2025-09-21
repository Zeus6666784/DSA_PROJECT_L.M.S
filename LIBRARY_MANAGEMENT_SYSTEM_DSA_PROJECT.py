# =============================
# Library Management System (Menu Driven)
# =============================


from array import *


# ----- Book Storage -----
books = []
undo_stack = []
waiting_queue = []
book_table = {}


# ----- Safe Integer Input -----
def get_int_input(message):
    while True:
        user_input = input(message).strip()
        if user_input.isdigit():
            return int(user_input)
        else:
            print("⚠️ Invalid input! Please enter numbers only.")


# ----- BST Implementation -----
class Node:
    def __init__(self, book):
        self.book = book
        self.left = None
        self.right = None


def insert_bst(root, book):
    if root is None:
        return Node(book)
    if book["id"] < root.book["id"]:
        root.left = insert_bst(root.left, book)
    else:
        root.right = insert_bst(root.right, book)
    return root


def inorder(root):
    if root:
        inorder(root.left)
        print("ID:", root.book["id"], " Title:", root.book["title"], " Copies:", root.book["copies"])
        inorder(root.right)


def preorder(root):
    if root:
        print("ID:", root.book["id"], " Title:", root.book["title"], " Copies:", root.book["copies"])
        preorder(root.left)
        preorder(root.right)


def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print("ID:", root.book["id"], " Title:", root.book["title"], " Copies:", root.book["copies"])


# ----- Searching -----
def linear_search(title):
    for book in books:
        if book["title"].lower() == title.lower():
            return book
    return None


def binary_search(book_list, book_id):
    low = 0
    high = len(book_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if book_list[mid]["id"] == book_id:
            return book_list[mid]
        elif book_list[mid]["id"] < book_id:
            low = mid + 1
        else:
            high = mid - 1
    return None


# ----- Sorting (Bubble Sort) -----
def bubble_sort():
    n = len(books)
    for i in range(n):
        for j in range(0, n - i - 1):
            if books[j]["id"] > books[j + 1]["id"]:
                books[j], books[j + 1] = books[j + 1], books[j]


# ----- Book Operations -----
def add_book(book_id, title, author, copies):
    book = {"id": book_id, "title": title, "author": author, "copies": copies}
    books.append(book)
    book_table[book_id] = book
    undo_stack.append(("add", book))
    print("✅ Book added successfully.")
    return book


def delete_book(book_id):
    for b in books:
        if b["id"] == book_id:
            books.remove(b)
            book_table.pop(book_id)
            undo_stack.append(("delete", b))
            print("🗑️ Book deleted successfully.")
            return
    print("⚠️ Book not found.")


def borrow_book(book_id):
    if book_id in book_table:
        book = book_table[book_id]
        if book["copies"] > 0:
            book["copies"] -= 1
            undo_stack.append(("borrow", book))
            print("📖 You borrowed:", book["title"])
        else:
            waiting_queue.append(book_id)
            print("⏳ No copies available. Added to waiting list.")
    else:
        print("⚠️ Book not found.")


def return_book(book_id):
    if book_id in book_table:
        book = book_table[book_id]
        book["copies"] += 1
        undo_stack.append(("return", book))
        print("✅ You returned:", book["title"])
        if waiting_queue and waiting_queue[0] == book_id:
            waiting_queue.pop(0)
            book["copies"] -= 1
            print("📦 Book assigned to next waiting user:", book["title"])
    else:
        print("⚠️ Book not found.")


def undo_last():
    global bst_root
    if not undo_stack:
        print("⚠️ Nothing to undo.")
        return
    action, book = undo_stack.pop()
    if action == "add":
        books.remove(book)
        book_table.pop(book["id"])
        print("↩️ Undo: Book addition removed.")
    elif action == "delete":
        books.append(book)
        book_table[book["id"]] = book
        print("↩️ Undo: Book restored.")
    elif action == "borrow":
        book["copies"] += 1
        print("↩️ Undo: Borrow action reverted.")
    elif action == "return":
        book["copies"] -= 1
        print("↩️ Undo: Return action reverted.")
    bst_root = rebuild_bst()  # Rebuild BST after undo


# Rebuild BST
def rebuild_bst():
    root = None
    for b in books:
        root = insert_bst(root, b)
    return root


# =============================
# MAIN PROGRAM (Menu Driven)
# =============================
bst_root = rebuild_bst()
while True:
    print("\n===== 📚 LIBRARY MANAGEMENT MENU =====")
    print("1.  📥 Add a New Book to Library")
    print("2.  🗑️  Remove an Existing Book")
    print("3.  🔍 Search Book by Title (Linear Search)")
    print("4.  🔎 Search Book by ID (Binary Search)")
    print("5.  📖 Borrow a Book")
    print("6.  📦 Return a Book")
    print("7.  📋 Display All Books in Library")
    print("8.  🌳 Display Books using BST Traversals")
    print("9.  ↩️  Undo Last Action")
    print("10. 🚪 Exit System")
    choice = input("👉 Enter your choice (1-10): ").strip()


    if choice == "1":
        bid = get_int_input("Enter Book ID (Numbers-only): ")
        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()
        copies = get_int_input("Enter Number of Copies (Numbers-only): ")
        book = add_book(bid, title, author, copies)
        bst_root = insert_bst(bst_root, book)


    elif choice == "2":
        bid = get_int_input("Enter Book ID to delete: ")
        delete_book(bid)
        bst_root = rebuild_bst()


    elif choice == "3":
        title = input("Enter Title to search: ").strip()
        book = linear_search(title)
        if book:
            print("✅ Book Found:", book["title"])
        else:
            print("⚠️ Book Not Found")


    elif choice == "4":
        bubble_sort()  # automatically sort before binary search
        bid = get_int_input("Enter Book ID to search: ")
        book = binary_search(books, bid)
        if book:
            print("✅ Book Found:", book["title"])
        else:
            print("⚠️ Book Not Found")


    elif choice == "5":
        bid = get_int_input("Enter Book ID to borrow: ")
        borrow_book(bid)
        bst_root = rebuild_bst()


    elif choice == "6":
        bid = get_int_input("Enter Book ID to return: ")
        return_book(bid)
        bst_root = rebuild_bst()


    elif choice == "7":
        if not books:
            print("⚠️ No books available in library.")
        else:
            bubble_sort()  # always display in sorted order
            print("\n--- 📋 All Books in Library ---")
            for b in books:
                print("ID:", b["id"], " Title:", b["title"],
                      " Author:", b["author"], " Copies:", b["copies"])


    elif choice == "8":
        print("\n🌳 Inorder Traversal:")
        inorder(bst_root)
        print("\n🌳 Preorder Traversal:")
        preorder(bst_root)
        print("\n🌳 Postorder Traversal:")
        postorder(bst_root)


    elif choice == "9":
        undo_last()


    elif choice == "10":
        print("👋 Exiting Library System... Goodbye!")
        break


    else:
        print("⚠️ Invalid choice. Please try again.")
        