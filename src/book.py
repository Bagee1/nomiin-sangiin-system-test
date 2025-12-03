"""
Номын класс
"""
from datetime import datetime
from typing import Optional


class Book:
    """
    Номын мэдээлэл хадгалах класс
    
    Attributes:
        isbn (str): Номын уникаль ISBN дугаар
        title (str): Номын нэр
        author (str): Зохиогч
        published_year (int): Хэвлэсэн он
        category (str): Категори
        location (str): Байршил (optional)
        copies (int): Тоо ширхэг
        available_copies (int): Зээлэх боломжтой тоо
    """
    
    def __init__(
        self, 
        isbn: str, 
        title: str, 
        author: str, 
        published_year: int, 
        category: str,
        location: Optional[str] = None,
        copies: int = 1
    ):
        """
        Ном үүсгэх
        
        Args:
            isbn: Номын ISBN (заавал)
            title: Номын нэр (заавал)
            author: Зохиогч (заавал)
            published_year: Хэвлэсэн он (1000-2025)
            category: Категори (заавал)
            location: Байршил (optional)
            copies: Тоо ширхэг (default: 1)
            
        Raises:
            ValueError: Буруу өгөгдөл оруулсан тохиолдолд
        """
        # Валидаци
        if not isbn or not isinstance(isbn, str):
            raise ValueError("ISBN заавал шаардлагатай")
        if not title or not isinstance(title, str):
            raise ValueError("Номын нэр заавал шаардлагатай")
        if not author or not isinstance(author, str):
            raise ValueError("Зохиогч заавал шаардлагатай")
        if not isinstance(published_year, int) or published_year < 1000 or published_year > datetime.now().year:
            raise ValueError(f"Хэвлэсэн он 1000-{datetime.now().year} хооронд байх ёстой")
        if not category or not isinstance(category, str):
            raise ValueError("Категори заавал шаардлагатай")
        if copies < 0:
            raise ValueError("Тоо ширхэг 0-ээс их байх ёстой")
        
        self.isbn = isbn
        self.title = title
        self.author = author
        self.published_year = published_year
        self.category = category
        self.location = location
        self.copies = copies
        self.available_copies = copies
        
    def is_available(self) -> bool:
        """
        Ном зээлэхэд бэлэн эсэхийг шалгах
        
        Returns:
            bool: Зээлэх боломжтой бол True
        """
        return self.available_copies > 0
    
    def borrow(self) -> bool:
        """
        Ном зээлэх (available_copies -1)
        
        Returns:
            bool: Амжилттай бол True
        """
        if self.is_available():
            self.available_copies -= 1
            return True
        return False
    
    def return_book(self) -> bool:
        """
        Ном буцаах (available_copies +1)
        
        Returns:
            bool: Амжилттай бол True
        """
        if self.available_copies < self.copies:
            self.available_copies += 1
            return True
        return False
    
    def update_info(
        self, 
        title: Optional[str] = None,
        author: Optional[str] = None,
        category: Optional[str] = None,
        location: Optional[str] = None
    ) -> None:
        """
        Номын мэдээлэл засах
        
        Args:
            title: Шинэ нэр
            author: Шинэ зохиогч
            category: Шинэ категори
            location: Шинэ байршил
        """
        if title:
            self.title = title
        if author:
            self.author = author
        if category:
            self.category = category
        if location is not None:
            self.location = location
    
    def __str__(self) -> str:
        """String representation"""
        return f"Book('{self.title}' by {self.author}, ISBN: {self.isbn})"
    
    def __repr__(self) -> str:
        """Detailed representation"""
        return (
            f"Book(isbn='{self.isbn}', title='{self.title}', "
            f"author='{self.author}', year={self.published_year}, "
            f"category='{self.category}', available={self.available_copies}/{self.copies})"
        )
    
    def to_dict(self) -> dict:
        """
        Номын мэдээллийг dictionary болгох
        
        Returns:
            dict: Номын мэдээлэл
        """
        return {
            'isbn': self.isbn,
            'title': self.title,
            'author': self.author,
            'published_year': self.published_year,
            'category': self.category,
            'location': self.location,
            'copies': self.copies,
            'available_copies': self.available_copies
        }
