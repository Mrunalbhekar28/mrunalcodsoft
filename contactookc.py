import json
import os

class ContactBook:
    def __init__(self):
        self.file = "contacts.json"
        self.contacts = self.load()
    
    def load(self):
        if os.path.exists(self.file):
            with open(self.file, 'r') as f:
                return json.load(f)
        return []
    
    def save(self):
        with open(self.file, 'w') as f:
            json.dump(self.contacts, f)
    
    def add(self):
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        
        self.contacts.append({"name": name, "phone": phone, "email": email})
        self.save()
        print("Contact added")
    
    def view(self):
        if not self.contacts:
            print("No contacts")
            return
        for i, c in enumerate(self.contacts, 1):
            print(f"{i}. {c['name']} - {c['phone']}")
    
    def search(self):
        query = input("Search: ").lower()
        for c in self.contacts:
            if query in c['name'].lower() or query in c['phone']:
                print(f"{c['name']} - {c['phone']} - {c['email']}")
    
    def delete(self):
        self.view()
        try:
            i = int(input("Number to delete: ")) - 1
            name = self.contacts[i]['name']
            del self.contacts[i]
            self.save()
            print("Deleted")
        except:
            print("Error")
    
    def main(self):
        while True:
            print("\n1. View")
            print("2. Add") 
            print("3. Search")
            print("4. Delete")
            print("0. Quit")
            
            choice = input("> ")
            if choice == '1':
                self.view()
            elif choice == '2':
                self.add()
            elif choice == '3':
                self.search()
            elif choice == '4':
                self.delete()
            elif choice == '0':
                break

if __name__ == "__main__":
    app = ContactBook()
    app.main()
