import sqlite3

def show_all():
    conn = sqlite3.connect("data_bundle.db")
    c = conn.cursor()

    c.execute("SELECT * FROM purchases")
    rows = c.fetchall()

    print("\n==== PURCHASE HISTORY ====\n")
    for row in rows:
        print(row)

    conn.close()

def search_by_phone(phone):
    conn = sqlite3.connect("data_bundle.db")
    c = conn.cursor()

    c.execute("SELECT * FROM purchases WHERE phone=?", (phone,))
    rows = c.fetchall()

    print("\n==== SEARCH RESULTS ====\n")
    for row in rows:
        print(row)

    conn.close()

def delete_by_receipt(receipt):
    conn = sqlite3.connect("data_bundle.db")
    c = conn.cursor()

    c.execute("DELETE FROM purchases WHERE receipt=?", (receipt,))
    conn.commit()
    conn.close()

    print("\nRecord deleted successfully.\n")

def main():
    print("1. View all records")
    print("2. Search by phone")
    print("3. Delete by receipt")

    choice = input("\nSelect option (1/2/3): ")

    if choice == "1":
        show_all()
    elif choice == "2":
        phone = input("Enter phone: ")
        search_by_phone(phone)
    elif choice == "3":
        receipt = input("Enter receipt: ")
        delete_by_receipt(receipt)
    else:
        print("Invalid option.")

if __name__ == "__main__":
    main()
