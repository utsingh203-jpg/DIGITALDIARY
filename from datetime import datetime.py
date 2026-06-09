from datetime import datetime

class Node:
    def __init__(self, entry):
        self.entry = entry
        self.next = None

class DigitalDiary:
    def __init__(self):
        self.head = None

    # Add new entry
    def add_entry(self, text):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[{timestamp}] {text}"
        new_node = Node(entry)

        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        print("Entry added successfully!")

    #  View all entries
    def view_entries(self):
        if not self.head:
            print("Diary is empty.")
            return
        current = self.head
        while current:
            print(current.entry)
            current = current.next

    #  Search entries by keyword
    def search_entries(self, keyword):
        current = self.head
        found = False
        while current:
            if keyword.lower() in current.entry.lower():
                print(current.entry)
                found = True
            current = current.next
        if not found:
            print("No entries found with that keyword.")

    #  Delete entry by keyword
    def delete_entry(self, keyword):
        current = self.head
        prev = None
        while current:
            if keyword.lower() in current.entry.lower():
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print(f"Deleted entry: {current.entry}")
                return
            prev = current
            current = current.next
        print("Entry not found.")

# -------------------------
#  Menu-driven interface
# -------------------------
def main():
    diary = DigitalDiary()

    while True:
        print("\n--- Digital Diary ---")
        print("1. Add Entry")
        print("2. View Entries")
        print("3. Search Entries")
        print("4. Delete Entry")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            text = input("Write your entry: ")
            diary.add_entry(text)
        elif choice == "2":
            diary.view_entries()
        elif choice == "3":
            keyword = input("Enter keyword to search: ")
            diary.search_entries(keyword)
        elif choice == "4":
            keyword = input("Enter keyword to delete: ")
            diary.delete_entry(keyword)
        elif choice == "5":
            print("Exiting diary. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
