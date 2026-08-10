# Contact Book - stores contacts as a list of dictionaries
# Each contact: {"name": str, "phone": str, "email": str}

contacts = []


def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    # Check for duplicate name
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print(f"A contact named '{name}' already exists.")
            return

    contacts.append({"name": name, "phone": phone, "email": email})
    print(f"Contact '{name}' added successfully!")


def view_all_contacts():
    print("\n--- All Contacts ---")
    if not contacts:
        print("No contacts found.")
        return

    # Sort alphabetically by name
    sorted_contacts = sorted(contacts, key=lambda c: c["name"].lower())
    for i, contact in enumerate(sorted_contacts, start=1):
        print(f"{i}. Name : {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")
        print()


def search_contact():
    print("\n--- Search Contact ---")
    query = input("Enter name to search: ").strip().lower()
    if not query:
        print("Search query cannot be empty.")
        return

    results = [c for c in contacts if query in c["name"].lower()]

    if not results:
        print(f"No contacts found matching '{query}'.")
        return

    print(f"Found {len(results)} result(s):")
    for contact in results:
        print(f"  Name : {contact['name']}")
        print(f"  Phone: {contact['phone']}")
        print(f"  Email: {contact['email']}")
        print()


def delete_contact():
    print("\n--- Delete Contact ---")
    name = input("Enter name of contact to delete: ").strip().lower()
    if not name:
        print("Name cannot be empty.")
        return

    for i, contact in enumerate(contacts):
        if contact["name"].lower() == name:
            confirm = input(f"Delete '{contact['name']}'? (yes/no): ").strip().lower()
            if confirm in ("yes", "y"):
                contacts.pop(i)
                print(f"Contact '{contact['name']}' deleted.")
            else:
                print("Deletion cancelled.")
            return

    print(f"No contact found with name '{name}'.")


def show_menu():
    print("\n====== Contact Book ======")
    print("1. Add contact")
    print("2. View all contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")
    print("==========================")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_all_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()
