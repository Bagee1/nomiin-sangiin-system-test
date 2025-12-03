"""
System тестүүд - End-to-end тестлэл
"""
import pytest
from datetime import datetime, timedelta
import sys
import os
import time

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.library import Library
from src.book import Book
from src.member import Member


class TestEndToEndBorrowReturnWorkflow:
    """TC-015: Бүрэн зээлийн процесс (End-to-End)"""
    
    def test_complete_library_workflow(self):
        """Бүрэн ажлын урсгал: Бүртгэх -> Зээлэх -> Буцаах -> Статистик"""
        # 1. Номын сан үүсгэх
        library = Library("Төв номын сан")
        
        # 2. Гишүүн бүртгэх
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        library.add_member(member)
        
        assert len(library.members) == 1
        assert member.active == True
        
        # 3. Ном нэмэх
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming",
            copies=2
        )
        library.add_book(book)
        
        assert len(library.books) == 1
        assert book.available_copies == 2
        
        # 4. Ном зээлэх
        loan = library.borrow_book(member.member_id, book.isbn)
        
        assert loan is not None
        assert loan.status == "active"
        assert book.available_copies == 1
        
        # 5. Зээлийн түүх харах
        loan_history = library.get_member_loan_history(member.member_id)
        assert len(loan_history) == 1
        assert loan_history[0].loan_id == loan.loan_id
        
        # 6. Идэвхтэй зээлүүд харах
        active_loans = library.get_member_active_loans(member.member_id)
        assert len(active_loans) == 1
        
        # 7. Ном буцаах
        return_info = library.return_book(loan.loan_id)
        
        assert return_info['was_overdue'] == False
        assert return_info['late_fee'] == 0
        assert book.available_copies == 2
        assert loan.status == "returned"
        
        # 8. Статистик шалгах
        stats = library.get_statistics()
        
        assert stats['total_books'] == 1
        assert stats['total_members'] == 1
        assert stats['active_loans'] == 0
        assert stats['returned_loans'] == 1
        
        print("✅ Бүрэн ажлын урсгал амжилттай гүйцэтгэгдлээ")
    
    def test_multiple_members_workflow(self):
        """Олон гишүүдийн үйл ажиллагаа"""
        library = Library()
        
        # Олон гишүүн бүртгэх
        members = []
        for i in range(3):
            member = Member(
                name=f"Гишүүн {i+1}",
                email=f"member{i+1}@email.com",
                phone=f"9900{i:04d}",
                address="УБ хот"
            )
            library.add_member(member)
            members.append(member)
        
        # Олон ном нэмэх
        books = []
        for i in range(5):
            book = Book(
                isbn=f"ISBN-{i:03d}",
                title=f"Book {i+1}",
                author=f"Author {i+1}",
                published_year=2020,
                category="Category"
            )
            library.add_book(book)
            books.append(book)
        
        # Гишүүд ном зээлэх
        library.borrow_book(members[0].member_id, books[0].isbn)
        library.borrow_book(members[0].member_id, books[1].isbn)
        library.borrow_book(members[1].member_id, books[2].isbn)
        
        # Статистик шалгах
        stats = library.get_statistics()
        assert stats['total_books'] == 5
        assert stats['total_members'] == 3
        assert stats['active_loans'] == 3
        
        # Гишүүн 1-ийн зээлүүд
        member1_loans = library.get_member_active_loans(members[0].member_id)
        assert len(member1_loans) == 2


class TestSystemPerformance:
    """TC-016: Гүйцэтгэлийн тест"""
    
    def test_search_performance(self):
        """Хайлтын хурд 1 секундээс хурдан байх"""
        library = Library()
        
        # 1000 ном нэмэх
        for i in range(1000):
            book = Book(
                isbn=f"ISBN-{i:06d}",
                title=f"Book Title {i}",
                author=f"Author {i % 100}",
                published_year=2020,
                category=f"Category {i % 10}"
            )
            library.add_book(book)
        
        # Хайлт хийх ба хугацааг хэмжих
        start_time = time.time()
        results = library.search_books("Book Title 500", search_by="title")
        end_time = time.time()
        
        search_time = end_time - start_time
        
        assert len(results) > 0
        assert search_time < 1.0, f"Хайлт {search_time:.3f} секунд (1 секундээс удаан)"
        
        print(f"✅ Хайлт {search_time:.3f} секундад гүйцэтгэгдлээ")
    
    def test_multiple_operations_performance(self):
        """Олон үйлдлийн гүйцэтгэл"""
        library = Library()
        
        start_time = time.time()
        
        # 100 ном нэмэх
        for i in range(100):
            book = Book(
                isbn=f"ISBN-{i:04d}",
                title=f"Book {i}",
                author=f"Author {i % 20}",
                published_year=2020,
                category="Category"
            )
            library.add_book(book)
        
        # 50 гишүүн бүртгэх
        member_ids = []
        for i in range(50):
            member = Member(
                name=f"Member {i}",
                email=f"member{i}@email.com",
                phone=f"9900{i:04d}",
                address="Address"
            )
            member_id = library.add_member(member)
            member_ids.append(member_id)
        
        # 30 зээл үүсгэх
        for i in range(30):
            library.borrow_book(member_ids[i % 50], f"ISBN-{i:04d}")
        
        end_time = time.time()
        total_time = end_time - start_time
        
        assert total_time < 5.0, f"Үйлдлүүд {total_time:.3f} секунд (5 секундээс удаан)"
        
        print(f"✅ 180 үйлдэл {total_time:.3f} секундад гүйцэтгэгдлээ")


class TestSystemLoadCapacity:
    """TC-017: Багтаамжийн тест"""
    
    def test_large_dataset(self):
        """10,000 ном, 1,000 гишүүнтэй систем"""
        library = Library()
        
        print("Том өгөгдөл үүсгэж байна...")
        
        # 10,000 ном нэмэх
        for i in range(10000):
            book = Book(
                isbn=f"ISBN-{i:06d}",
                title=f"Book {i}",
                author=f"Author {i % 500}",
                published_year=2020,
                category=f"Category {i % 20}"
            )
            library.add_book(book)
            
            if (i + 1) % 2000 == 0:
                print(f"  {i+1} ном нэмэгдлээ")
        
        # 1,000 гишүүн бүртгэх
        for i in range(1000):
            member = Member(
                name=f"Member {i}",
                email=f"member{i}@email.com",
                phone=f"9900{i:04d}",
                address="Address"
            )
            library.add_member(member)
        
        # Статистик
        stats = library.get_statistics()
        assert stats['total_books'] == 10000
        assert stats['total_members'] == 1000
        
        # Хайлт хийх
        start_time = time.time()
        results = library.search_books("Book 5000", search_by="title")
        search_time = time.time() - start_time
        
        assert len(results) > 0
        assert search_time < 2.0, "Том өгөгдөлд хайлт 2 секундээс удаан"
        
        print(f"✅ Систем 10,000 ном, 1,000 гишүүнтэй ажиллана")
        print(f"✅ Хайлт {search_time:.3f} секундад гүйцэтгэгдлээ")


class TestSystemReliability:
    """Найдвартай байдлын тест"""
    
    def test_data_integrity_after_operations(self):
        """Өгөгдлийн бүрэн бүтэн байдал"""
        library = Library()
        
        # Өгөгдөл нэмэх
        book = Book("ISBN-001", "Book 1", "Author", 2020, "Category", copies=3)
        library.add_book(book)
        
        member1 = Member("Member 1", "m1@email.com", "99001111", "Address")
        member2 = Member("Member 2", "m2@email.com", "99002222", "Address")
        library.add_member(member1)
        library.add_member(member2)
        
        # Олон үйлдэл хийх
        loan1 = library.borrow_book(member1.member_id, "ISBN-001")
        loan2 = library.borrow_book(member2.member_id, "ISBN-001")
        
        assert book.available_copies == 1
        
        # Буцаах
        library.return_book(loan1.loan_id)
        assert book.available_copies == 2
        
        # Дахин зээлэх
        loan3 = library.borrow_book(member1.member_id, "ISBN-001")
        assert book.available_copies == 1
        
        # Статистик шалгах
        stats = library.get_statistics()
        assert stats['total_loans'] == 3
        assert stats['active_loans'] == 2
        assert stats['returned_loans'] == 1
        
        print("✅ Өгөгдлийн бүрэн бүтэн байдал хадгалагдсан")


class TestSystemErrorHandling:
    """Алдаа зохицуулалтын тест"""
    
    def test_cascading_operations_with_errors(self):
        """Алдаатай үйлдлүүдийн дараа систем ажиллана"""
        library = Library()
        
        book = Book("ISBN-001", "Book 1", "Author", 2020, "Category")
        member = Member("Member 1", "m1@email.com", "99001111", "Address")
        
        library.add_book(book)
        library.add_member(member)
        
        # Зөв үйлдэл
        loan = library.borrow_book(member.member_id, "ISBN-001")
        
        # Алдаатай үйлдэл оролдох
        try:
            library.borrow_book(member.member_id, "ISBN-001")  # Давхар зээлэх
        except ValueError:
            pass  # Хүлээгдсэн алдаа
        
        try:
            library.borrow_book("invalid-member", "ISBN-001")  # Буруу гишүүн
        except ValueError:
            pass
        
        # Системийн төлөв шалгах
        assert book.available_copies == 0
        assert len(library.get_all_active_loans()) == 1
        
        # Зөв үйлдэл үргэлжлүүлэх
        library.return_book(loan.loan_id)
        assert book.available_copies == 1
        
        print("✅ Алдаанаас хойш систем ажиллаж байна")
