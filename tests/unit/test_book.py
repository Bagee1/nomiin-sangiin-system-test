"""
Book классын unit тестүүд
"""
import pytest
from datetime import datetime
import sys
import os

# src фолдерыг path-д нэмэх
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.book import Book


class TestBookCreation:
    """Ном үүсгэх тестүүд"""
    
    def test_create_book_success(self):
        """TC-001: Ном амжилттай үүсгэх"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        assert book.isbn == "978-0-123456-78-9"
        assert book.title == "Python Programming"
        assert book.author == "John Smith"
        assert book.published_year == 2020
        assert book.category == "Programming"
        assert book.copies == 1
        assert book.available_copies == 1
    
    def test_create_book_with_location(self):
        """Байршил бүхий ном үүсгэх"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming",
            location="Shelf A1"
        )
        
        assert book.location == "Shelf A1"
    
    def test_create_book_multiple_copies(self):
        """Олон хувь бүхий ном"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming",
            copies=5
        )
        
        assert book.copies == 5
        assert book.available_copies == 5
    
    def test_create_book_empty_isbn(self):
        """TC-002 хэсэг: Хоосон ISBN"""
        with pytest.raises(ValueError, match="ISBN заавал шаардлагатай"):
            Book(
                isbn="",
                title="Python Programming",
                author="John Smith",
                published_year=2020,
                category="Programming"
            )
    
    def test_create_book_empty_title(self):
        """Хоосон нэр"""
        with pytest.raises(ValueError, match="Номын нэр заавал шаардлагатай"):
            Book(
                isbn="978-0-123456-78-9",
                title="",
                author="John Smith",
                published_year=2020,
                category="Programming"
            )
    
    def test_create_book_empty_author(self):
        """Хоосон зохиогч"""
        with pytest.raises(ValueError, match="Зохиогч заавал шаардлагатай"):
            Book(
                isbn="978-0-123456-78-9",
                title="Python Programming",
                author="",
                published_year=2020,
                category="Programming"
            )
    
    def test_create_book_invalid_year_future(self):
        """TC-003: Ирээдүйн он"""
        current_year = datetime.now().year
        with pytest.raises(ValueError, match="Хэвлэсэн он"):
            Book(
                isbn="978-0-123456-78-9",
                title="Future Book",
                author="John Smith",
                published_year=current_year + 10,
                category="Programming"
            )
    
    def test_create_book_invalid_year_too_old(self):
        """Хэт хуучин он"""
        with pytest.raises(ValueError, match="Хэвлэсэн он"):
            Book(
                isbn="978-0-123456-78-9",
                title="Ancient Book",
                author="John Smith",
                published_year=999,
                category="Programming"
            )
    
    def test_create_book_negative_copies(self):
        """Сөрөг тоо ширхэг"""
        with pytest.raises(ValueError, match="Тоо ширхэг"):
            Book(
                isbn="978-0-123456-78-9",
                title="Python Programming",
                author="John Smith",
                published_year=2020,
                category="Programming",
                copies=-1
            )


class TestBookAvailability:
    """Номын боломжтой байдлын тестүүд"""
    
    def test_is_available_true(self):
        """Ном боломжтой"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        assert book.is_available() == True
    
    def test_is_available_false(self):
        """Ном боломжгүй"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        book.available_copies = 0
        
        assert book.is_available() == False


class TestBookBorrow:
    """Ном зээлэх тестүүд"""
    
    def test_borrow_success(self):
        """Ном амжилттай зээлэх"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming",
            copies=2
        )
        
        result = book.borrow()
        assert result == True
        assert book.available_copies == 1
    
    def test_borrow_last_copy(self):
        """Сүүлийн хувийг зээлэх"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        result = book.borrow()
        assert result == True
        assert book.available_copies == 0
        assert book.is_available() == False
    
    def test_borrow_when_unavailable(self):
        """Боломжгүй үед зээлэх оролдлого"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        book.available_copies = 0
        
        result = book.borrow()
        assert result == False
        assert book.available_copies == 0


class TestBookReturn:
    """Ном буцаах тестүүд"""
    
    def test_return_success(self):
        """Ном амжилттай буцаах"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming",
            copies=2
        )
        book.borrow()  # available = 1
        
        result = book.return_book()
        assert result == True
        assert book.available_copies == 2
    
    def test_return_when_all_available(self):
        """Бүх ном байхад буцаах оролдлого"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        result = book.return_book()
        assert result == False
        assert book.available_copies == 1


class TestBookUpdate:
    """Номын мэдээлэл засах тестүүд"""
    
    def test_update_title(self):
        """Нэр засах"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        book.update_info(title="Advanced Python")
        assert book.title == "Advanced Python"
    
    def test_update_author(self):
        """Зохиогч засах"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        book.update_info(author="Jane Doe")
        assert book.author == "Jane Doe"
    
    def test_update_multiple_fields(self):
        """Олон талбар засах"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        book.update_info(
            title="Advanced Python",
            category="Advanced Programming",
            location="Shelf B2"
        )
        
        assert book.title == "Advanced Python"
        assert book.category == "Advanced Programming"
        assert book.location == "Shelf B2"
        assert book.author == "John Smith"  # Өөрчлөгдөөгүй


class TestBookRepresentation:
    """Ном харуулах тестүүд"""
    
    def test_str(self):
        """__str__ метод"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        result = str(book)
        assert "Python Programming" in result
        assert "John Smith" in result
        assert "978-0-123456-78-9" in result
    
    def test_repr(self):
        """__repr__ метод"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming"
        )
        
        result = repr(book)
        assert "Book" in result
        assert "978-0-123456-78-9" in result
    
    def test_to_dict(self):
        """to_dict метод"""
        book = Book(
            isbn="978-0-123456-78-9",
            title="Python Programming",
            author="John Smith",
            published_year=2020,
            category="Programming",
            location="Shelf A1",
            copies=3
        )
        
        result = book.to_dict()
        
        assert result['isbn'] == "978-0-123456-78-9"
        assert result['title'] == "Python Programming"
        assert result['author'] == "John Smith"
        assert result['published_year'] == 2020
        assert result['category'] == "Programming"
        assert result['location'] == "Shelf A1"
        assert result['copies'] == 3
        assert result['available_copies'] == 3
