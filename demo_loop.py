"""
Номын сангийн системийн демо - Тасралтгүй хувилбар
"""
import time
from src.library import Library
from src.book import Book
from src.member import Member


def run_demo():
    """Системийн демо"""
    print("=" * 60)
    print("   НОМЫН САНГИЙН УДИРДЛАГЫН СИСТЕМ - ДЕМО")
    print("=" * 60)
    print()
    
    # 1. Номын сан үүсгэх
    library = Library("Төв номын сан")
    print(f"✅ {library.name} үүсгэгдлээ")
    print()
    
    # 2. Номууд нэмэх
    print("📚 Номууд нэмж байна...")
    books = [
        Book("978-0-123456-78-9", "Python Programming", "John Smith", 2020, "Programming", copies=3),
        Book("978-0-123456-79-0", "Advanced Python", "Jane Doe", 2021, "Programming", copies=2),
        Book("978-0-123456-80-6", "Web Development", "Bob Jones", 2019, "Web", copies=2),
    ]
    
    for book in books:
        library.add_book(book)
        print(f"  ✓ {book.title} - {book.author}")
    print()
    
    # 3. Гишүүд бүртгэх
    print("👥 Гишүүд бүртгэж байна...")
    members = [
        Member("Батбаяр", "bat@email.com", "99001122", "УБ хот"),
        Member("Дорж", "dorj@email.com", "99002233", "УБ хот"),
    ]
    
    for member in members:
        library.add_member(member)
        print(f"  ✓ {member.name} ({member.member_id})")
    print()
    
    # 4. Ном зээлэх
    print("📖 Ном зээлж байна...")
    loan1 = library.borrow_book(members[0].member_id, books[0].isbn)
    print(f"  ✓ {members[0].name} → {books[0].title}")
    print(f"    Зээлийн ID: {loan1.loan_id}")
    print(f"    Буцаах огноо: {loan1.due_date.strftime('%Y-%m-%d')}")
    print()
    
    loan2 = library.borrow_book(members[1].member_id, books[1].isbn)
    print(f"  ✓ {members[1].name} → {books[1].title}")
    print()
    
    # 5. Статистик харах
    print("📊 Статистик:")
    stats = library.get_statistics()
    print(f"  • Нийт ном: {stats['total_books']}")
    print(f"  • Нийт хувь: {stats['total_copies']}")
    print(f"  • Боломжтой хувь: {stats['available_copies']}")
    print(f"  • Нийт гишүүн: {stats['total_members']}")
    print(f"  • Идэвхтэй зээл: {stats['active_loans']}")
    print()
    
    # 6. Хайлт хийх
    print("🔍 Хайлт хийж байна...")
    results = library.search_books("Python", search_by="title")
    print(f"  'Python' гэсэн нэртэй {len(results)} ном олдлоо:")
    for book in results:
        print(f"    • {book.title} - {book.author}")
    print()
    
    # 7. Ном буцаах
    print("↩️  Ном буцааж байна...")
    return_info = library.return_book(loan1.loan_id)
    print(f"  ✓ {books[0].title} буцаагдлаа")
    print(f"    Хугацаа хэтэрсэн: {'Тийм' if return_info['was_overdue'] else 'Үгүй'}")
    print(f"    Торгууль: {return_info['late_fee']}₮")
    print()
    
    # 8. Эцсийн статистик
    print("📊 Эцсийн статистик:")
    final_stats = library.get_statistics()
    print(f"  • Идэвхтэй зээл: {final_stats['active_loans']}")
    print(f"  • Буцаагдсан зээл: {final_stats['returned_loans']}")
    print()
    
    print("=" * 60)
    print("   ДЕМО ДУУСЛАА ✅")
    print("=" * 60)


def main():
    """Тасралтгүй демо ажиллуулах"""
    print("\n🔄 Тасралтгүй демо эхэллээ (Ctrl+C дарж зогсооно уу)\n")
    
    iteration = 1
    try:
        while True:
            print(f"\n{'='*60}")
            print(f"   ДАВТАЛТ #{iteration}")
            print(f"{'='*60}\n")
            
            run_demo()
            
            print(f"\n⏳ 5 секунд хүлээж байна...\n")
            time.sleep(5)
            
            iteration += 1
            
    except KeyboardInterrupt:
        print("\n\n❌ Програм зогссон")
        print(f"Нийт {iteration - 1} удаа ажилласан\n")


if __name__ == "__main__":
    main()
