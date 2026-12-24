class JournalManager:

    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):

        entry = input("\nEnter your journal entry: ").strip()

        if not entry:
            print("Entry cannot be empty!")
            return

        try:
            try:
                with open(self.filename, "x") as file:
                    file.write(entry + "\n")

            except FileExistsError:
                with open(self.filename, "a") as file:
                    file.write(entry + "\n")

            print("Entry added successfully!")

        except PermissionError:
            print("Permission denied!")

        except OSError as e:
            print("Error while adding entry:", e)

    # View All Entries
    def view_entries(self):

        try:
            with open(self.filename, "r") as file:
                content = file.read()

                if content.strip():
                    print("\nYour Journal Entries:")
                    print("--------------------------")
                    print(content)

                else:
                    print("No journal entries found!")

        except FileNotFoundError:
            print("No journal entries found. Start by adding a new entry!")

        except PermissionError:
            print("Permission denied!")

        except OSError as e:
            print("Error while reading file:", e)

    def search_entry(self):

        search = input("\nEnter keyword to search: ").strip()

        if not search:
            print("Search keyword cannot be empty!")
            return

        try:
            found = False

            with open(self.filename, "r") as file:

                for entry in file:

                    if search.lower() in entry.lower():
                        print(entry.strip())
                        found = True

            if not found:
                print("No matching entries found!")

        except FileNotFoundError:
            print("Journal file does not exist!")

        except PermissionError:
            print("Permission denied!")

        except OSError as e:
            print("Error while searching:", e)

    # Delete All Entries
    def delete_entries(self):

        confirm = input(
            "\nAre you sure you want to delete all entries? (yes/no): "
        ).strip().lower()

        if confirm == "yes":

            try:
                with open(self.filename, "r") as file:
                    content = file.read()

                if not content.strip():
                    print("No journal entries to delete!")
                    return

                with open(self.filename, "w") as file:
                    file.write("")

                print("All journal entries have been deleted.")

            except FileNotFoundError:
                print("Journal file does not exist!")

            except PermissionError:
                print("Permission denied!")

            except OSError as e:
                print("Error while deleting:", e)

        elif confirm == "no":
            print("Deletion cancelled!")

        else:
            print("Invalid confirmation! Please enter yes or no.")

journal = JournalManager()

print("Welcome to Personal Journal Manager")

while True:

    print("\nPlease select an option:")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ").strip()

    if choice == '1':
        journal.add_entry()

    elif choice == '2':
        journal.view_entries()

    elif choice == '3':
        journal.search_entry()

    elif choice == '4':
        journal.delete_entries()

    elif choice == '5':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
