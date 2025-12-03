"""
Library component тестүүд - Бүрэн систем нэгдэлтэй тест
"""
import pytest
from datetime import datetime, timedelta
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.library import Library
from src.book import Book
from src.member import Member


class TestLibraryBookManagement:
    """Номын удирдлагын component тестүүд"""
    
    def test_add_book_success(self):
        """TC-001: Ном амжилттай нэмэх"""
        library = Library("Test Library")
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        result = library.add_book(book)
        
        assert result == True
        assert len(library.books) == 1
        assert library.get_book("978-0-123456-78-9") == book
    
    def test_add_duplicate_book(self):
        """TC-002: Давхардсан ISBN"""
        library = Library()
        book1 = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        book2 = Book(
            isbn="978-0-123456-78-9",
            title="Another Book",
            author="Jane Doe",
            published_year=2021,
            category="Programming"
        )
        
        library.add_book(book1)
        
        with pytest.raises(ValueError, match="ISBN.*аль хэдийн байна"):
            library.add_book(book2)
    
    def test_remove_book_success(self):
        """TC-005: Ном амжилттай устгах"""
        library = Library()
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        library.add_book(book)
        result = library.remove_book("978-0-123456-78-9")
        
        assert result == True
        assert len(library.books) == 0
    
    def test_remove_nonexistent_book(self):
        """Байхгүй номыг устгах"""
        library = Library()
        
        with pytest.raises(ValueError, match="олдсонгүй"):
            library.remove_book("978-0-123456-78-9")
    
    def test_search_books_by_title(self):
        """TC-004: Номын нэрээр хайх"""
        library = Library()
        library.add_book(Book("111", "Python Basics", "Author1", 2020, "Programming"))
        library.add_book(Book("222", "Advanced Python", "Author2", 2021, "Programming"))
        library.add_book(Book("333", "Java Programming", "Author3", 2020, "Programming"))
        
        results = library.search_books("Python", search_by="title")
        
        assert len(results) == 2
        assert all("Python" in book.title for book in results)
    
    def test_search_books_by_author(self):
        """Зохиогчоор хайх"""
        library = Library()
        library.add_book(Book("111", "Book1", "John Smith", 2020, "Category1"))
        library.add_book(Book("222", "Book2", "Jane Smith", 2021, "Category2"))
        library.add_book(Book("333", "Book3", "Bob Jones", 2020, "Category1"))
        
        results = library.search_books("Smith", search_by="author")
        
        assert len(results) == 2
    
    def test_get_available_books(self):
        """Боломжтой номууд"""
        library = Library()
        book1 = Book("111", "Book1", "Author1", 2020, "Category1")
        book2 = Book("222", "Book2", "Author2", 2021, "Category2")
        
        library.add_book(book1)
        library.add_book(book2)
        
        # book1-ийг зээлэх
        book1.borrow()
        
        available = library.get_available_books()
        assert len(available) == 1
        assert available[0] == book2


class TestLibraryMemberManagement:
    """Гишүүдийн удирдлагын component тестүүд"""
    
    def test_add_member_success(self):
        """TC-006: Гишүүн амжилттай нэмэх"""
        library = Library()
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        result = library.add_member(member)
        
        assert result == member.member_id
        assert len(library.members) == 1
        assert library.get_member(member.member_id) == member
    
    def test_add_duplicate_email(self):
        """TC-007: Давхардсан имэйл"""
        library = Library()
        member1 = Member("Батбаяр", "bat@email.com", "99001122", "УБ хот")
        member2 = Member("Дорж", "bat@email.com", "88001122", "УБ хот")
        
        library.add_member(member1)
        
        with pytest.raises(ValueError, match="Имэйл.*бүртгэлтэй"):
            library.add_member(member2)
    
    def test_remove_member_success(self):
        """Гишүүн амжилттай устгах"""
        library = Library()
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ хот")
        
        library.add_member(member)
        result = library.remove_member(member.member_id)
        
        assert result == True
        assert len(library.members) == 0
    
    def test_search_members_by_name(self):
        """Гишүүн нэрээр хайх"""
        library = Library()
        library.add_member(Member("Батбаяр", "bat@email.com", "99001122", "УБ"))
        library.add_member(Member("Батжаргал", "batjargal@email.com", "88001122", "УБ"))
        library.add_member(Member("Дорж", "dorj@email.com", "77001122", "УБ"))
        
        results = library.search_members("Бат")
        
        assert len(results) == 2


class TestLibraryBorrowReturn:
    """Зээл өгөх, буцаах component тестүүд"""
    
    def test_borrow_book_success(self):
        """TC-009: Ном амжилттай зээлэх"""
        library = Library()
        
        # Бэлтгэл
        book = Book("978-0-123456-78-9", "Python", "Author", 2020, "Programming")
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        
        library.add_book(book)
        library.add_member(member)
        
        # Зээлэх
        loan = library.borrow_book(member.member_id, book.isbn)
        
        assert loan is not None
        assert loan.member_id == member.member_id
        assert loan.isbn == book.isbn
        assert loan.status == "active"
        assert book.available_copies == 0
    
    def test_borrow_nonexistent_book(self):
        """Байхгүй номыг зээлэх"""
        library = Library()
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        library.add_member(member)
        
        with pytest.raises(ValueError, match="олдсонгүй"):
            library.borrow_book(member.member_id, "nonexistent-isbn")
    
    def test_borrow_nonexistent_member(self):
        """Байхгүй гишүүн зээлэх"""
        library = Library()
        book = Book("978-0-123456-78-9", "Python", "Author", 2020, "Programming")
        library.add_book(book)
        
        with pytest.raises(ValueError, match="олдсонгүй"):
            library.borrow_book("nonexistent-member", book.isbn)
    
    def test_borrow_unavailable_book(self):
        """TC-011: Зээлэгдсэн номыг дахин зээлэх"""
        library = Library()
        
        book = Book("978-0-123456-78-9", "Python", "Author", 2020, "Programming")
        member1 = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        member2 = Member("Дорж", "dorj@email.com", "88001122", "УБ")
        
        library.add_book(book)
        library.add_member(member1)
        library.add_member(member2)
        
        # member1 зээлэх
        library.borrow_book(member1.member_id, book.isbn)
        
        # member2 мөн зээлэх оролдлого
        with pytest.raises(ValueError, match="зээлэгдсэн"):
            library.borrow_book(member2.member_id, book.isbn)
    
    def test_borrow_exceeds_limit(self):
        """TC-010: 5-аас илүү ном зээлэх"""
        library = Library()
        
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        library.add_member(member)
        
        # 5 ном нэмэх ба зээлүүлэх
        for i in range(5):
            book = Book(f"ISBN-{i}", f"Book {i}", "Author", 2020, "Category")
            library.add_book(book)
            library.borrow_book(member.member_id, f"ISBN-{i}")
        
        # 6 дахь ном нэмэх
        book6 = Book("ISBN-6", "Book 6", "Author", 2020, "Category")
        library.add_book(book6)
        
        # 6 дахь номыг зээлэх оролдлого
        with pytest.raises(ValueError, match="5-аас илүү"):
            library.borrow_book(member.member_id, "ISBN-6")
    
    def test_borrow_with_overdue_loans(self):
        """TC-014: Хугацаа хэтэрсэн зээлтэй гишүүн"""
        library = Library()
        
        book1 = Book("ISBN-1", "Book 1", "Author", 2020, "Category")
        book2 = Book("ISBN-2", "Book 2", "Author", 2020, "Category")
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        
        library.add_book(book1)
        library.add_book(book2)
        library.add_member(member)
        
        # Хуучин огноогоор зээл үүсгэх
        loan = library.borrow_book(member.member_id, "ISBN-1")
        loan.borrow_date = datetime.now() - timedelta(days=20)
        loan.due_date = loan.borrow_date + timedelta(days=14)
        
        # Шинэ ном зээлэх оролдлого
        with pytest.raises(ValueError, match="Хугацаа хэтэрсэн"):
            library.borrow_book(member.member_id, "ISBN-2")
    
    def test_return_book_success(self):
        """TC-012: Ном амжилттай буцаах"""
        library = Library()
        
        book = Book("978-0-123456-78-9", "Python", "Author", 2020, "Programming")
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        
        library.add_book(book)
        library.add_member(member)
        
        # Зээлэх
        loan = library.borrow_book(member.member_id, book.isbn)
        assert book.available_copies == 0
        
        # Буцаах
        return_info = library.return_book(loan.loan_id)
        
        assert return_info['was_overdue'] == False
        assert return_info['late_fee'] == 0
        assert book.available_copies == 1
        assert loan.status == "returned"
    
    def test_return_nonexistent_loan(self):
        """Байхгүй зээлийг буцаах"""
        library = Library()
        
        with pytest.raises(ValueError, match="олдсонгүй"):
            library.return_book("nonexistent-loan-id")


class TestLibraryStatistics:
    """Статистикийн тестүүд"""
    
    def test_get_statistics(self):
        """Системийн статистик"""
        library = Library("Test Library")
        
        # Өгөгдөл нэмэх
        book1 = Book("ISBN-1", "Book 1", "Author", 2020, "Category", copies=3)
        book2 = Book("ISBN-2", "Book 2", "Author", 2020, "Category", copies=2)
        library.add_book(book1)
        library.add_book(book2)
        
        member1 = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        member2 = Member("Дорж", "dorj@email.com", "88001122", "УБ")
        library.add_member(member1)
        library.add_member(member2)
        
        # Зээл үүсгэх
        loan = library.borrow_book(member1.member_id, "ISBN-1")
        
        # Статистик авах
        stats = library.get_statistics()
        
        assert stats['total_books'] == 2
        assert stats['total_copies'] == 5
        assert stats['available_copies'] == 4
        assert stats['total_members'] == 2
        assert stats['active_members'] == 2
        assert stats['active_loans'] == 1
        assert stats['library_name'] == "Test Library"
        
        # Ном буцаах
        library.return_book(loan.loan_id)
        
        stats2 = library.get_statistics()
        assert stats2['active_loans'] == 0
        assert stats2['returned_loans'] == 1


class TestLibraryOverdueLoans:
    """Хугацаа хэтэрсэн зээлийн тестүүд"""
    
    def test_get_overdue_loans(self):
        """Хугацаа хэтэрсэн зээлүүд"""
        library = Library()
        
        book1 = Book("ISBN-1", "Book 1", "Author", 2020, "Category")
        book2 = Book("ISBN-2", "Book 2", "Author", 2020, "Category")
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        
        library.add_book(book1)
        library.add_book(book2)
        library.add_member(member)
        
        # 2 зээл үүсгэх
        loan1 = library.borrow_book(member.member_id, "ISBN-1")
        loan2 = library.borrow_book(member.member_id, "ISBN-2")
        
        # loan1-ийг хугацаа хэтэрсэн болгох
        loan1.borrow_date = datetime.now() - timedelta(days=20)
        loan1.due_date = loan1.borrow_date + timedelta(days=14)
        
        # Хугацаа хэтэрсэн зээлүүдийг авах
        overdue = library.get_overdue_loans()
        
        assert len(overdue) == 1
        assert overdue[0].loan_id == loan1.loan_id
