def add(contacts):
  name = input("Enter the name: ")
  number = input("Enter the number: ")

  if len(number) == 10 and number.isdigit():
    contacts.append({"name": name, "number": number})
    print("Contact added.")
  else:
    print("Invalid number. Please enter a 10-digit number.")


def view(contacts):
  if not contacts:
    print("Contacts are empty.")
  else:
    for contact in contacts:
      print(f"Name: {contact['name']}, Number: {contact['number']}")


def search(contacts):
  target = input("Enter the name to search: ")
  found = False

  for contact in contacts:
    if contact["name"].lower() == target.lower():
      print(f"Found -> Name: {contact['name']}, Number: {contact['number']}")
      found = True

  if not found:
    print("Contact not found.")

def main():
    print("Welcome to the Contact Book!")
    contacts = []
    while True:
        choice = input("1. Add, 2. View, 3. Search, 4. Exit\nChoose an option: ").strip()
        match choice:
            case "1":
                add(contacts)
            case "2":
                view(contacts)
            case "3":
                search(contacts)
            case "4":
                print("Exiting program. Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter 1, 2, 3, or 4.\n")
if __name__ == "__main__":
    main()
