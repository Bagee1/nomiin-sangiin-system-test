"""
Integration тестүүд - Модулууд хамтарч ажиллах
"""
import pytest
from datetime import datetime, timedelta
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.library import Library
from src.book import Book
from src.member import Member
from src.loan import Loan


class TestBookMemberIntegration:
    """Ном болон гишүүний интеграци"""
    
    def test_member_borrows_multiple_books(self):
        """Нэг гишүүн олон ном зээлэх"""
        library = Library()
        
        # 3 ном үүсгэх
        books = []
        for i in range(3):
            book = Book(f"ISBN-{i}", f"Book {i}", "Author", 2020, "Category")
            library.add_book(book)
            books.append(book)
        
        # Гишүүн үүсгэх
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        library.add_member(member)
        
        # 3 ном зээлэх
        loans = []
        for book in books:
            loan = library.borrow_book(member.member_id, book.isbn)
            loans.append(loan)
        
        # Шалгах
        active_loans = library.get_member_active_loans(member.member_id)
        assert len(active_loans) == 3
        
        # Бүх ном зээлэгдсэн
        for book in books:
            assert book.available_copies == 0


class TestLoanLifecycleIntegration:
    """Зээлийн бүрэн мөчлөг"""
    
    def test_complete_loan_lifecycle(self):
        """Зээлийн бүрэн мөчлөг: Үүсгэх -> Хугацаа хэтрэх -> Буцаах"""
        library = Library()
        
        book = Book("ISBN-001", "Book", "Author", 2020, "Category")
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        
        library.add_book(book)
        library.add_member(member)
        
        # Зээл үүсгэх
        loan = library.borrow_book(member.member_id, book.isbn)
        assert loan.status == "active"
        assert loan.is_overdue() == False
        
        # Хугацаа хэтрэх
        loan.borrow_date = datetime.now() - timedelta(days=20)
        loan.due_date = loan.borrow_date + timedelta(days=14)
        
        assert loan.is_overdue() == True
        assert loan.days_overdue() == 6
        assert loan.calculate_late_fee() == 6000
        
        # Буцаах
        return_info = library.return_book(loan.loan_id)
        
        assert return_info['was_overdue'] == True
        assert return_info['days_overdue'] == 6
        assert return_info['late_fee'] == 6000
        assert loan.status == "returned"
        assert book.available_copies == 1


class TestMultiMemberMultiBookIntegration:
    """Олон гишүүн, олон номын интеграци"""
    
    def test_complex_borrowing_scenario(self):
        """Нарийн төвөгтэй зээлийн хэв маяг"""
        library = Library()
        
        # 5 ном нэмэх
        for i in range(5):
            book = Book(f"ISBN-{i}", f"Book {i}", "Author", 2020, "Category", copies=2)
            library.add_book(book)
        
        # 3 гишүүн нэмэх
        members = []
        for i in range(3):
            member = Member(f"Member {i}", f"m{i}@email.com", f"9900{i:04d}", "Address")
            library.add_member(member)
            members.append(member)
        
        # Янз бүрийн зээл үүсгэх
        library.borrow_book(members[0].member_id, "ISBN-0")  # Member 0 -> Book 0
        library.borrow_book(members[0].member_id, "ISBN-1")  # Member 0 -> Book 1
        library.borrow_book(members[1].member_id, "ISBN-0")  # Member 1 -> Book 0 (2 дахь хувь)
        library.borrow_book(members[2].member_id, "ISBN-2")  # Member 2 -> Book 2
        
        # Статистик шалгах
        stats = library.get_statistics()
        assert stats['active_loans'] == 4
        
        # Member 0-ийн зээлүүд
        member0_loans = library.get_member_active_loans(members[0].member_id)
        assert len(member0_loans) == 2
        
        # Book 0-ийн байдал (2 хувиас 2 зээлэгдсэн)
        book0 = library.get_book("ISBN-0")
        assert book0.available_copies == 0
        assert book0.is_available() == False
        
        # Book 2-ийн байдал (2 хувиас 1 зээлэгдсэн)
        book2 = library.get_book("ISBN-2")
        assert book2.available_copies == 1
        assert book2.is_available() == True


class TestOverdueLoanManagement:
    """Хугацаа хэтэрсэн зээлийн удирдлага"""
    
    def test_overdue_loan_prevents_new_loans(self):
        """TC-014: Хугацаа хэтэрсэн зээлтэй гишүүн шинэ ном зээлэх боломжгүй"""
        library = Library()
        
        # Олон ном үүсгэх
        book1 = Book("ISBN-1", "Book 1", "Author", 2020, "Category")
        book2 = Book("ISBN-2", "Book 2", "Author", 2020, "Category")
        library.add_book(book1)
        library.add_book(book2)
        
        # Гишүүн үүсгэх
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        library.add_member(member)
        
        # Эхний номыг зээлэх ба хугацаа хэтрүүлэх
        loan1 = library.borrow_book(member.member_id, "ISBN-1")
        loan1.borrow_date = datetime.now() - timedelta(days=20)
        loan1.due_date = loan1.borrow_date + timedelta(days=14)
        
        # Хугацаа хэтэрсэн гишүүн шинэ ном зээлж чадахгүй
        with pytest.raises(ValueError, match="Хугацаа хэтэрсэн"):
            library.borrow_book(member.member_id, "ISBN-2")
        
        # Эхний номыг буцаасны дараа шинэ ном зээлж болно
        library.return_book(loan1.loan_id)
        
        # Одоо зээлж болно
        loan2 = library.borrow_book(member.member_id, "ISBN-2")
        assert loan2 is not None
        assert loan2.status == "active"


class TestMemberDeactivationIntegration:
    """Гишүүн идэвхгүй болох интеграци"""
    
    def test_inactive_member_cannot_borrow(self):
        """Идэвхгүй гишүүн зээлж болохгүй"""
        library = Library()
        
        book = Book("ISBN-001", "Book", "Author", 2020, "Category")
        member = Member("Батбаяр", "bat@email.com", "99001122", "УБ")
        
        library.add_book(book)
        library.add_member(member)
        
        # Гишүүнийг идэвхгүй болгох
        member.deactivate()
        
        # Зээлэх оролдлого
        with pytest.raises(ValueError, match="Идэвхгүй гишүүн"):
            library.borrow_book(member.member_id, "ISBN-001")
