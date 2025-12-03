"""
Номын сангийн системийн интерактив демо
Хэрэглэгч өөрөө үйлдлүүдийг хийнэ
"""
from src.library import Library
from src.book import Book
from src.member import Member


def print_menu():
    """Үндсэн цэс харуулах"""
    print("\n" + "=" * 60)
    print("   НОМЫН САНГИЙН СИСТЕМ - ИНТЕРАКТИВ ЦЭС")
    print("=" * 60)
    print("\n📚 НОМЫН ҮЙЛДЛҮҮД:")
    print("  1. Ном нэмэх")
    print("  2. Бүх номыг харах")
    print("  3. Ном хайх")
    print("\n👥 ГИШҮҮНИЙ ҮЙЛДЛҮҮД:")
    print("  4. Гишүүн бүртгэх")
    print("  5. Бүх гишүүдийг харах")
    print("\n📖 ЗЭЭЛИЙН ҮЙЛДЛҮҮД:")
    print("  6. Ном зээлэх")
    print("  7. Ном буцаах")
    print("  8. Идэвхтэй зээлүүдийг харах")
    print("\n📊 БУСАД:")
    print("  9. Статистик харах")
    print("  0. Гарах")
    print("=" * 60)


def add_book(library):
    """Ном нэмэх"""
    print("\n📚 ШИНЭ НОМ НЭМЭХ")
    print("-" * 40)
    try:
        isbn = input("ISBN: ").strip()
        title = input("Номын нэр: ").strip()
        author = input("Зохиогч: ").strip()
        year = int(input("Он: ").strip())
        category = input("Төрөл: ").strip()
        copies = int(input("Хувь (ширхэг): ").strip())
        
        book = Book(isbn, title, author, year, category, copies=copies)
        library.add_book(book)
        print(f"\n✅ '{title}' ном амжилттай нэмэгдлээ!")
    except ValueError as e:
        print(f"\n❌ Алдаа: {e}")
    except Exception as e:
        print(f"\n❌ Алдаа гарлаа: {e}")


def list_books(library):
    """Бүх номыг харуулах"""
    print("\n📚 БҮРТГЭЛТЭЙ НОМУУД")
    print("-" * 40)
    books = library.books
    if not books:
        print("Ном бүртгэгдээгүй байна.")
        return
    
    for i, book in enumerate(books.values(), 1):
        print(f"\n{i}. {book.title}")
        print(f"   ISBN: {book.isbn}")
        print(f"   Зохиогч: {book.author}")
        print(f"   Он: {book.published_year} | Төрөл: {book.category}")
        print(f"   Нийт: {book.copies} хувь | Боломжтой: {book.available_copies} хувь")


def search_books(library):
    """Ном хайх"""
    print("\n🔍 НОМ ХАЙХ")
    print("-" * 40)
    print("1. Нэрээр хайх")
    print("2. Зохиогчоор хайх")
    print("3. ISBN-ээр хайх")
    
    choice = input("\nСонголт (1-3): ").strip()
    search_by_map = {"1": "title", "2": "author", "3": "isbn"}
    
    if choice not in search_by_map:
        print("❌ Буруу сонголт")
        return
    
    query = input("Хайлтын үг: ").strip()
    results = library.search_books(query, search_by=search_by_map[choice])
    
    if not results:
        print("\n❌ Ном олдсонгүй")
        return
    
    print(f"\n✅ {len(results)} ном олдлоо:")
    for i, book in enumerate(results, 1):
        print(f"{i}. {book.title} - {book.author} ({book.published_year})")


def add_member(library):
    """Гишүүн бүртгэх"""
    print("\n👥 ШИНЭ ГИШҮҮН БҮРТГЭХ")
    print("-" * 40)
    try:
        name = input("Нэр: ").strip()
        email = input("Имэйл: ").strip()
        phone = input("Утас: ").strip()
        address = input("Хаяг: ").strip()
        
        member = Member(name, email, phone, address)
        library.add_member(member)
        print(f"\n✅ {name} амжилттай бүртгэгдлээ!")
        print(f"   Гишүүний дугаар: {member.member_id}")
    except Exception as e:
        print(f"\n❌ Алдаа гарлаа: {e}")


def list_members(library):
    """Бүх гишүүдийг харуулах"""
    print("\n👥 БҮРТГЭЛТЭЙ ГИШҮҮД")
    print("-" * 40)
    members = library.members
    if not members:
        print("Гишүүн бүртгэгдээгүй байна.")
        return
    
    for i, member in enumerate(members.values(), 1):
        print(f"\n{i}. {member.name}")
        print(f"   ID: {member.member_id}")
        print(f"   Имэйл: {member.email}")
        print(f"   Утас: {member.phone}")
        print(f"   Хаяг: {member.address}")


def borrow_book(library):
    """Ном зээлэх"""
    print("\n📖 НОМ ЗЭЭЛЭХ")
    print("-" * 40)
    try:
        member_id = input("Гишүүний ID: ").strip()
        isbn = input("Номын ISBN: ").strip()
        
        loan = library.borrow_book(member_id, isbn)
        print(f"\n✅ Ном амжилттай зээлэгдлээ!")
        print(f"   Зээлийн ID: {loan.loan_id}")
        print(f"   Буцаах огноо: {loan.due_date.strftime('%Y-%m-%d')}")
    except ValueError as e:
        print(f"\n❌ Алдаа: {e}")
    except Exception as e:
        print(f"\n❌ Алдаа гарлаа: {e}")


def return_book(library):
    """Ном буцаах"""
    print("\n↩️  НОМ БУЦААХ")
    print("-" * 40)
    try:
        loan_id = input("Зээлийн ID: ").strip()
        
        result = library.return_book(loan_id)
        print(f"\n✅ Ном амжилттай буцаагдлаа!")
        print(f"   Хугацаа хэтэрсэн: {'Тийм' if result['was_overdue'] else 'Үгүй'}")
        if result['was_overdue']:
            print(f"   Хоцорсон хоног: {result['days_overdue']}")
            print(f"   Торгууль: {result['late_fee']}₮")
    except ValueError as e:
        print(f"\n❌ Алдаа: {e}")
    except Exception as e:
        print(f"\n❌ Алдаа гарлаа: {e}")


def list_active_loans(library):
    """Идэвхтэй зээлүүдийг харуулах"""
    print("\n📋 ИДЭВХТЭЙ ЗЭЭЛҮҮД")
    print("-" * 40)
    
    active_loans = [loan for loan in library.loans.values() if loan.return_date is None]
    
    if not active_loans:
        print("Идэвхтэй зээл байхгүй.")
        return
    
    for i, loan in enumerate(active_loans, 1):
        book = library.books.get(loan.isbn)
        member = library.members.get(loan.member_id)
        print(f"\n{i}. Зээлийн ID: {loan.loan_id}")
        print(f"   Ном: {book.title if book else 'Тодорхойгүй'}")
        print(f"   Гишүүн: {member.name if member else 'Тодорхойгүй'}")
        print(f"   Зээлсэн огноо: {loan.borrow_date.strftime('%Y-%m-%d')}")
        print(f"   Буцаах огноо: {loan.due_date.strftime('%Y-%m-%d')}")


def show_statistics(library):
    """Статистик харуулах"""
    print("\n📊 СТАТИСТИК")
    print("-" * 40)
    stats = library.get_statistics()
    
    print(f"\n📚 Номууд:")
    print(f"   • Нийт ном: {stats['total_books']}")
    print(f"   • Нийт хувь: {stats['total_copies']}")
    print(f"   • Боломжтой хувь: {stats['available_copies']}")
    
    print(f"\n👥 Гишүүд:")
    print(f"   • Нийт гишүүн: {stats['total_members']}")
    
    print(f"\n📖 Зээл:")
    print(f"   • Идэвхтэй зээл: {stats['active_loans']}")
    print(f"   • Буцаагдсан зээл: {stats['returned_loans']}")


def load_sample_data(library):
    """Жишээ өгөгдөл ачаалах"""
    print("\n📦 Жишээ өгөгдөл ачаалж байна...")
    
    # Номууд нэмэх
    books = [
        Book("978-0-123456-78-9", "Python Programming", "John Smith", 2020, "Programming", copies=3),
        Book("978-0-123456-79-0", "Advanced Python", "Jane Doe", 2021, "Programming", copies=2),
        Book("978-0-123456-80-6", "Web Development", "Bob Jones", 2019, "Web", copies=2),
        Book("978-0-123456-81-3", "Data Science", "Alice Brown", 2022, "Data Science", copies=2),
    ]
    
    for book in books:
        library.add_book(book)
    
    # Гишүүд бүртгэх
    members = [
        Member("Батбаяр", "bat@email.com", "99001122", "УБ хот, 1-р хороо"),
        Member("Дорж", "dorj@email.com", "99002233", "УБ хот, 2-р хороо"),
        Member("Сарнай", "sarnai@email.com", "99003344", "УБ хот, 3-р хороо"),
    ]
    
    for member in members:
        library.add_member(member)
    
    print("✅ Жишээ өгөгдөл ачаалагдлаа!")
    print(f"   • {len(books)} ном нэмэгдлээ")
    print(f"   • {len(members)} гишүүн бүртгэгдлээ")


def main():
    """Үндсэн програм"""
    print("\n" + "=" * 60)
    print("   НОМЫН САНГИЙН СИСТЕМ")
    print("=" * 60)
    
    library_name = input("\nНомын сангийн нэр оруулна уу: ").strip() or "Төв номын сан"
    library = Library(library_name)
    print(f"\n✅ {library.name} амжилттай үүсгэгдлээ!")
    
    # Жишээ өгөгдөл ачаалах эсэх
    load_sample = input("\nЖишээ өгөгдөл ачаалах уу? (т/ү): ").strip().lower()
    if load_sample == 'т' or load_sample == 'y':
        load_sample_data(library)
    
    # Үндсэн цикл
    while True:
        print_menu()
        choice = input("\nСонголт оруулна уу (0-9): ").strip()
        
        if choice == "1":
            add_book(library)
        elif choice == "2":
            list_books(library)
        elif choice == "3":
            search_books(library)
        elif choice == "4":
            add_member(library)
        elif choice == "5":
            list_members(library)
        elif choice == "6":
            borrow_book(library)
        elif choice == "7":
            return_book(library)
        elif choice == "8":
            list_active_loans(library)
        elif choice == "9":
            show_statistics(library)
        elif choice == "0":
            print("\n👋 Баяртай! Дахин уулзъя!")
            break
        else:
            print("\n❌ Буруу сонголт. 0-9 хооронд сонгоно уу.")
        
        input("\n⏎ Enter дарж үргэлжлүүлнэ үү...")


if __name__ == "__main__":
    main()
