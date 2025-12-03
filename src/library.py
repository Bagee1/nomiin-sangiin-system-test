"""
Номын сангийн үндсэн систем
"""
from typing import List, Optional, Dict
from datetime import datetime

from .book import Book
from .member import Member
from .loan import Loan


class Library:
    """
    Номын сангийн удирдлагын систем
    
    Энэ класс нь номын сан, гишүүд, зээлүүдийг удирдах бүх функцуудыг агуулна.
    """
    
    MAX_LOANS_PER_MEMBER = 5  # Нэг гишүүн хамгийн ихдээ 5 ном зээлж болно
    
    def __init__(self, name: str = "Номын сан"):
        """
        Номын сан үүсгэх
        
        Args:
            name: Номын сангийн нэр
        """
        self.name = name
        self.books: Dict[str, Book] = {}  # ISBN -> Book
        self.members: Dict[str, Member] = {}  # member_id -> Member
        self.loans: Dict[str, Loan] = {}  # loan_id -> Loan
        self.member_emails: Dict[str, str] = {}  # email -> member_id (уникаль байдлыг хангах)
    
    # ==================== Номын удирдлага ====================
    
    def add_book(self, book: Book) -> bool:
        """
        Ном нэмэх
        
        Args:
            book: Book объект
            
        Returns:
            bool: Амжилттай бол True
            
        Raises:
            ValueError: ISBN давхардсан бол
        """
        if book.isbn in self.books:
            raise ValueError(f"ISBN {book.isbn} аль хэдийн байна")
        
        self.books[book.isbn] = book
        return True
    
    def remove_book(self, isbn: str) -> bool:
        """
        Ном устгах
        
        Args:
            isbn: Устгах номын ISBN
            
        Returns:
            bool: Амжилттай бол True
            
        Raises:
            ValueError: Ном олдохгүй эсвэл зээлэгдсэн бол
        """
        if isbn not in self.books:
            raise ValueError(f"ISBN {isbn}-тэй ном олдсонгүй")
        
        # Зээлэгдсэн эсэхийг шалгах
        book = self.books[isbn]
        if book.available_copies < book.copies:
            raise ValueError("Зээлэгдсэн номыг устгах боломжгүй")
        
        del self.books[isbn]
        return True
    
    def get_book(self, isbn: str) -> Optional[Book]:
        """
        Ном авах
        
        Args:
            isbn: Номын ISBN
            
        Returns:
            Book эсвэл None
        """
        return self.books.get(isbn)
    
    def search_books(
        self, 
        query: str, 
        search_by: str = "title"
    ) -> List[Book]:
        """
        Ном хайх
        
        Args:
            query: Хайх утга
            search_by: Хайх талбар (title, author, isbn, category)
            
        Returns:
            List[Book]: Олдсон номуудын жагсаалт
        """
        query_lower = query.lower()
        results = []
        
        for book in self.books.values():
            if search_by == "title" and query_lower in book.title.lower():
                results.append(book)
            elif search_by == "author" and query_lower in book.author.lower():
                results.append(book)
            elif search_by == "isbn" and query_lower in book.isbn.lower():
                results.append(book)
            elif search_by == "category" and query_lower in book.category.lower():
                results.append(book)
        
        return results
    
    def list_all_books(self) -> List[Book]:
        """
        Бүх номуудын жагсаалт
        
        Returns:
            List[Book]: Бүх номууд
        """
        return list(self.books.values())
    
    def get_available_books(self) -> List[Book]:
        """
        Зээлэхэд бэлэн номуудын жагсаалт
        
        Returns:
            List[Book]: Боломжтой номууд
        """
        return [book for book in self.books.values() if book.is_available()]
    
    # ==================== Гишүүний удирдлага ====================
    
    def add_member(self, member: Member) -> str:
        """
        Гишүүн бүртгэх
        
        Args:
            member: Member объект
            
        Returns:
            str: Гишүүний ID
            
        Raises:
            ValueError: Имэйл давхардсан бол
        """
        # Имэйлийн давхардлыг шалгах
        if member.email in self.member_emails:
            raise ValueError(f"Имэйл {member.email} аль хэдийн бүртгэлтэй")
        
        self.members[member.member_id] = member
        self.member_emails[member.email] = member.member_id
        return member.member_id
    
    def remove_member(self, member_id: str) -> bool:
        """
        Гишүүн устгах
        
        Args:
            member_id: Гишүүний ID
            
        Returns:
            bool: Амжилттай бол True
            
        Raises:
            ValueError: Гишүүн олдохгүй эсвэл идэвхтэй зээлтэй бол
        """
        if member_id not in self.members:
            raise ValueError(f"Гишүүн {member_id} олдсонгүй")
        
        # Идэвхтэй зээл байгаа эсэхийг шалгах
        active_loans = self.get_member_active_loans(member_id)
        if active_loans:
            raise ValueError("Идэвхтэй зээлтэй гишүүнийг устгах боломжгүй")
        
        member = self.members[member_id]
        del self.member_emails[member.email]
        del self.members[member_id]
        return True
    
    def get_member(self, member_id: str) -> Optional[Member]:
        """
        Гишүүн авах
        
        Args:
            member_id: Гишүүний ID
            
        Returns:
            Member эсвэл None
        """
        return self.members.get(member_id)
    
    def search_members(self, query: str) -> List[Member]:
        """
        Гишүүн хайх (нэрээр)
        
        Args:
            query: Хайх нэр
            
        Returns:
            List[Member]: Олдсон гишүүд
        """
        query_lower = query.lower()
        return [
            member for member in self.members.values()
            if query_lower in member.name.lower() or query_lower in member.member_id.lower()
        ]
    
    def list_all_members(self) -> List[Member]:
        """
        Бүх гишүүдийн жагсаалт
        
        Returns:
            List[Member]: Бүх гишүүд
        """
        return list(self.members.values())
    
    # ==================== Зээлийн удирдлага ====================
    
    def borrow_book(self, member_id: str, isbn: str) -> Loan:
        """
        Ном зээлэх
        
        Args:
            member_id: Гишүүний ID
            isbn: Номын ISBN
            
        Returns:
            Loan: Үүссэн зээл
            
        Raises:
            ValueError: Зээлж болохгүй тохиолдол
        """
        # Гишүүн байгаа эсэхийг шалгах
        member = self.get_member(member_id)
        if not member:
            raise ValueError(f"Гишүүн {member_id} олдсонгүй")
        
        if not member.active:
            raise ValueError("Идэвхгүй гишүүн зээлэх боломжгүй")
        
        # Ном байгаа эсэхийг шалгах
        book = self.get_book(isbn)
        if not book:
            raise ValueError(f"ISBN {isbn}-тэй ном олдсонгүй")
        
        # Ном боломжтой эсэхийг шалгах
        if not book.is_available():
            raise ValueError("Ном аль хэдийн зээлэгдсэн")
        
        # Зээлийн лимит шалгах
        active_loans = self.get_member_active_loans(member_id)
        if len(active_loans) >= self.MAX_LOANS_PER_MEMBER:
            raise ValueError(f"{self.MAX_LOANS_PER_MEMBER}-аас илүү ном зээлэх боломжгүй")
        
        # Хугацаа хэтэрсэн зээл шалгах
        overdue_loans = [loan for loan in active_loans if loan.is_overdue()]
        if overdue_loans:
            raise ValueError("Хугацаа хэтэрсэн зээлтэй гишүүн")
        
        # Зээл үүсгэх
        loan = Loan(member_id, isbn)
        self.loans[loan.loan_id] = loan
        
        # Номын тоог бууруулах
        book.borrow()
        
        return loan
    
    def return_book(self, loan_id: str) -> dict:
        """
        Ном буцаах
        
        Args:
            loan_id: Зээлийн ID
            
        Returns:
            dict: Буцаалтын мэдээлэл
            
        Raises:
            ValueError: Зээл олдохгүй
        """
        loan = self.loans.get(loan_id)
        if not loan:
            raise ValueError(f"Зээл {loan_id} олдсонгүй")
        
        # Номыг буцаах
        book = self.get_book(loan.isbn)
        if book:
            book.return_book()
        
        # Зээлийн мэдээлэл шинэчлэх
        return_info = loan.return_book()
        
        return return_info
    
    def get_loan(self, loan_id: str) -> Optional[Loan]:
        """
        Зээл авах
        
        Args:
            loan_id: Зээлийн ID
            
        Returns:
            Loan эсвэл None
        """
        return self.loans.get(loan_id)
    
    def get_member_active_loans(self, member_id: str) -> List[Loan]:
        """
        Гишүүний идэвхтэй зээлүүд
        
        Args:
            member_id: Гишүүний ID
            
        Returns:
            List[Loan]: Идэвхтэй зээлүүд
        """
        return [
            loan for loan in self.loans.values()
            if loan.member_id == member_id and loan.status != "returned"
        ]
    
    def get_member_loan_history(self, member_id: str) -> List[Loan]:
        """
        Гишүүний зээлийн түүх
        
        Args:
            member_id: Гишүүний ID
            
        Returns:
            List[Loan]: Бүх зээлүүд
        """
        return [
            loan for loan in self.loans.values()
            if loan.member_id == member_id
        ]
    
    def get_all_active_loans(self) -> List[Loan]:
        """
        Бүх идэвхтэй зээлүүд
        
        Returns:
            List[Loan]: Идэвхтэй зээлүүд
        """
        return [
            loan for loan in self.loans.values()
            if loan.status != "returned"
        ]
    
    def get_overdue_loans(self) -> List[Loan]:
        """
        Хугацаа хэтэрсэн зээлүүд
        
        Returns:
            List[Loan]: Хугацаа хэтэрсэн зээлүүд
        """
        overdue = []
        for loan in self.loans.values():
            loan.update_status()
            if loan.status == "overdue":
                overdue.append(loan)
        return overdue
    
    # ==================== Статистик ====================
    
    def get_statistics(self) -> dict:
        """
        Номын сангийн статистик
        
        Returns:
            dict: Статистик мэдээлэл
        """
        active_loans = self.get_all_active_loans()
        overdue_loans = self.get_overdue_loans()
        
        return {
            'total_books': len(self.books),
            'total_copies': sum(book.copies for book in self.books.values()),
            'available_copies': sum(book.available_copies for book in self.books.values()),
            'total_members': len(self.members),
            'active_members': len([m for m in self.members.values() if m.active]),
            'total_loans': len(self.loans),
            'active_loans': len(active_loans),
            'returned_loans': len([l for l in self.loans.values() if l.status == "returned"]),
            'overdue_loans': len(overdue_loans),
            'library_name': self.name
        }
    
    def __str__(self) -> str:
        """String representation"""
        return f"Library('{self.name}', {len(self.books)} books, {len(self.members)} members)"
    
    def __repr__(self) -> str:
        """Detailed representation"""
        stats = self.get_statistics()
        return (
            f"Library(name='{self.name}', books={stats['total_books']}, "
            f"members={stats['total_members']}, active_loans={stats['active_loans']})"
        )
