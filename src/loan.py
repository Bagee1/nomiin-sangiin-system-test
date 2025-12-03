"""
Зээлийн класс
"""
from datetime import datetime, timedelta
from typing import Optional


class Loan:
    """
    Номын зээлийн мэдээлэл
    
    Attributes:
        loan_id (str): Зээлийн уникаль дугаар
        member_id (str): Гишүүний ID
        isbn (str): Номын ISBN
        borrow_date (datetime): Зээлсэн огноо
        due_date (datetime): Буцаах огноо
        return_date (Optional[datetime]): Буцаасан огноо
        status (str): Статус (active, returned, overdue)
    """
    
    _loan_counter = 1000
    LOAN_PERIOD_DAYS = 14  # Зээлийн хугацаа: 14 хоног
    LATE_FEE_PER_DAY = 1000  # Хоног бүрийн торгууль: 1000₮
    
    def __init__(
        self,
        member_id: str,
        isbn: str,
        loan_id: Optional[str] = None,
        borrow_date: Optional[datetime] = None
    ):
        """
        Зээл үүсгэх
        
        Args:
            member_id: Гишүүний ID
            isbn: Номын ISBN
            loan_id: Зээлийн ID (optional)
            borrow_date: Зээлсэн огноо (optional, default: одоо)
        """
        if loan_id:
            self.loan_id = loan_id
        else:
            self.loan_id = self._generate_loan_id()
        
        self.member_id = member_id
        self.isbn = isbn
        self.borrow_date = borrow_date if borrow_date else datetime.now()
        self.due_date = self.borrow_date + timedelta(days=self.LOAN_PERIOD_DAYS)
        self.return_date: Optional[datetime] = None
        self.status = "active"
    
    @classmethod
    def _generate_loan_id(cls) -> str:
        """
        Автоматаар зээлийн ID үүсгэх
        
        Returns:
            str: Шинэ loan ID (L1000, L1001, ...)
        """
        loan_id = f"L{cls._loan_counter}"
        cls._loan_counter += 1
        return loan_id
    
    def is_overdue(self, current_date: Optional[datetime] = None) -> bool:
        """
        Хугацаа хэтэрсэн эсэхийг шалгах
        
        Args:
            current_date: Шалгах огноо (optional, default: одоо)
            
        Returns:
            bool: Хугацаа хэтэрсэн бол True
        """
        if self.status == "returned":
            return False
        
        check_date = current_date if current_date else datetime.now()
        return check_date > self.due_date
    
    def days_overdue(self, current_date: Optional[datetime] = None) -> int:
        """
        Хэдэн хоног хугацаа хэтэрснийг тооцоолох
        
        Args:
            current_date: Шалгах огноо (optional, default: одоо)
            
        Returns:
            int: Хоцорсон хоногийн тоо (0 эсвэл түүнээс их)
        """
        if not self.is_overdue(current_date):
            return 0
        
        check_date = current_date if current_date else datetime.now()
        delta = check_date - self.due_date
        return delta.days
    
    def calculate_late_fee(self, current_date: Optional[datetime] = None) -> int:
        """
        Торгуулийн хэмжээг тооцоолох
        
        Args:
            current_date: Шалгах огноо (optional, default: одоо)
            
        Returns:
            int: Торгуулийн дүн (₮)
        """
        days = self.days_overdue(current_date)
        return days * self.LATE_FEE_PER_DAY
    
    def return_book(self, return_date: Optional[datetime] = None) -> dict:
        """
        Ном буцаах
        
        Args:
            return_date: Буцаасан огноо (optional, default: одоо)
            
        Returns:
            dict: Буцаалтын мэдээлэл (late_fee, days_overdue гэх мэт)
        """
        if self.status == "returned":
            raise ValueError("Ном аль хэдийн буцаагдсан")
        
        self.return_date = return_date if return_date else datetime.now()
        
        # Хугацаа хэтэрсэн эсэхийг шалгах
        overdue = self.is_overdue(self.return_date)
        days = self.days_overdue(self.return_date)
        late_fee = self.calculate_late_fee(self.return_date)
        
        self.status = "returned"
        
        return {
            'loan_id': self.loan_id,
            'return_date': self.return_date,
            'was_overdue': overdue,
            'days_overdue': days,
            'late_fee': late_fee
        }
    
    def update_status(self) -> None:
        """
        Зээлийн статусыг шинэчлэх (overdue эсэхийг шалгаж)
        """
        if self.status == "returned":
            return
        
        if self.is_overdue():
            self.status = "overdue"
        else:
            self.status = "active"
    
    def __str__(self) -> str:
        """String representation"""
        return f"Loan({self.loan_id}: Member {self.member_id} - ISBN {self.isbn})"
    
    def __repr__(self) -> str:
        """Detailed representation"""
        return (
            f"Loan(id='{self.loan_id}', member='{self.member_id}', "
            f"isbn='{self.isbn}', status='{self.status}')"
        )
    
    def to_dict(self) -> dict:
        """
        Зээлийн мэдээллийг dictionary болгох
        
        Returns:
            dict: Зээлийн мэдээлэл
        """
        return {
            'loan_id': self.loan_id,
            'member_id': self.member_id,
            'isbn': self.isbn,
            'borrow_date': self.borrow_date.isoformat(),
            'due_date': self.due_date.isoformat(),
            'return_date': self.return_date.isoformat() if self.return_date else None,
            'status': self.status,
            'is_overdue': self.is_overdue(),
            'days_overdue': self.days_overdue(),
            'late_fee': self.calculate_late_fee()
        }
