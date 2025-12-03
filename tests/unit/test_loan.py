"""
Loan классын unit тестүүд
"""
import pytest
from datetime import datetime, timedelta
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.loan import Loan


class TestLoanCreation:
    """Зээл үүсгэх тестүүд"""
    
    def test_create_loan_success(self):
        """Зээл амжилттай үүсгэх"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9"
        )
        
        assert loan.member_id == "M1000"
        assert loan.isbn == "978-0-123456-78-9"
        assert loan.loan_id.startswith("L")
        assert loan.status == "active"
        assert loan.return_date is None
        assert isinstance(loan.borrow_date, datetime)
        assert isinstance(loan.due_date, datetime)
    
    def test_create_loan_with_custom_id(self):
        """Custom ID-тэй зээл"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            loan_id="L9999"
        )
        
        assert loan.loan_id == "L9999"
    
    def test_create_loan_with_custom_date(self):
        """Тодорхой өдрөөр зээл үүсгэх"""
        borrow_date = datetime(2023, 1, 1, 12, 0, 0)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        assert loan.borrow_date == borrow_date
        assert loan.due_date == borrow_date + timedelta(days=14)
    
    def test_loan_period_14_days(self):
        """Зээлийн хугацаа 14 хоног байх"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9"
        )
        
        delta = loan.due_date - loan.borrow_date
        assert delta.days == 14


class TestLoanOverdue:
    """Хугацаа хэтэрсэн зээлийн тестүүд"""
    
    def test_is_overdue_false_within_period(self):
        """Хугацаанд нь - хэтрээгүй"""
        borrow_date = datetime.now() - timedelta(days=7)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        assert loan.is_overdue() == False
    
    def test_is_overdue_false_on_due_date(self):
        """Буцаах өдөр - хэтрээгүй"""
        borrow_date = datetime.now() - timedelta(days=14)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        assert loan.is_overdue() == False
    
    def test_is_overdue_true_after_due_date(self):
        """TC-013 хэсэг: Хугацаа хэтэрсэн"""
        borrow_date = datetime.now() - timedelta(days=20)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        assert loan.is_overdue() == True
    
    def test_is_overdue_false_after_return(self):
        """Буцаасны дараа хэтрээгүй"""
        borrow_date = datetime.now() - timedelta(days=20)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        loan.return_book()
        assert loan.is_overdue() == False
    
    def test_days_overdue_zero(self):
        """Хугацаанд нь - 0 хоног хоцорсон"""
        borrow_date = datetime.now() - timedelta(days=7)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        assert loan.days_overdue() == 0
    
    def test_days_overdue_6_days(self):
        """TC-013: 6 хоног хоцорсон"""
        borrow_date = datetime.now() - timedelta(days=20)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        assert loan.days_overdue() == 6


class TestLoanLateFee:
    """Торгуулийн тестүүд"""
    
    def test_calculate_late_fee_zero(self):
        """Хугацаанд нь - торгууль 0"""
        borrow_date = datetime.now() - timedelta(days=7)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        assert loan.calculate_late_fee() == 0
    
    def test_calculate_late_fee_6_days(self):
        """TC-013: 6 хоног хоцорсон - 6000₮ торгууль"""
        borrow_date = datetime.now() - timedelta(days=20)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        assert loan.calculate_late_fee() == 6000  # 6 days * 1000₮
    
    def test_calculate_late_fee_with_custom_date(self):
        """Тодорхой өдрөөр торгууль тооцоолох"""
        borrow_date = datetime(2023, 1, 1)
        check_date = datetime(2023, 1, 20)  # 19 хоногийн дараа, 5 хоног хоцорсон
        
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        late_fee = loan.calculate_late_fee(check_date)
        assert late_fee == 5000  # 5 days * 1000₮


class TestLoanReturn:
    """Ном буцаах тестүүд"""
    
    def test_return_book_success(self):
        """TC-012: Ном амжилттай буцаах"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9"
        )
        
        result = loan.return_book()
        
        assert result['loan_id'] == loan.loan_id
        assert result['was_overdue'] == False
        assert result['days_overdue'] == 0
        assert result['late_fee'] == 0
        assert loan.status == "returned"
        assert loan.return_date is not None
    
    def test_return_book_overdue(self):
        """TC-013: Хугацаа хэтэрсэн ном буцаах"""
        borrow_date = datetime.now() - timedelta(days=20)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        result = loan.return_book()
        
        assert result['was_overdue'] == True
        assert result['days_overdue'] == 6
        assert result['late_fee'] == 6000
        assert loan.status == "returned"
    
    def test_return_book_with_custom_date(self):
        """Тодорхой өдрөөр буцаах"""
        borrow_date = datetime(2023, 1, 1)
        return_date = datetime(2023, 1, 10)  # 9 хоногийн дараа, хугацаанд нь
        
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        result = loan.return_book(return_date)
        
        assert result['was_overdue'] == False
        assert loan.return_date == return_date
    
    def test_return_book_already_returned(self):
        """Буцаагдсан номыг дахин буцаах"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9"
        )
        
        loan.return_book()
        
        with pytest.raises(ValueError, match="Ном аль хэдийн буцаагдсан"):
            loan.return_book()


class TestLoanStatus:
    """Зээлийн статусын тестүүд"""
    
    def test_update_status_active(self):
        """Хугацаанд нь - active"""
        borrow_date = datetime.now() - timedelta(days=7)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        loan.update_status()
        assert loan.status == "active"
    
    def test_update_status_overdue(self):
        """Хугацаа хэтэрсэн - overdue"""
        borrow_date = datetime.now() - timedelta(days=20)
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9",
            borrow_date=borrow_date
        )
        
        loan.update_status()
        assert loan.status == "overdue"
    
    def test_update_status_returned(self):
        """Буцаасан - returned (өөрчлөгдөхгүй)"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9"
        )
        
        loan.return_book()
        loan.update_status()
        
        assert loan.status == "returned"


class TestLoanRepresentation:
    """Зээл харуулах тестүүд"""
    
    def test_str(self):
        """__str__ метод"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9"
        )
        
        result = str(loan)
        assert loan.loan_id in result
        assert "M1000" in result
        assert "978-0-123456-78-9" in result
    
    def test_repr(self):
        """__repr__ метод"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9"
        )
        
        result = repr(loan)
        assert "Loan" in result
        assert loan.loan_id in result
        assert "active" in result
    
    def test_to_dict(self):
        """to_dict метод"""
        loan = Loan(
            member_id="M1000",
            isbn="978-0-123456-78-9"
        )
        
        result = loan.to_dict()
        
        assert result['loan_id'] == loan.loan_id
        assert result['member_id'] == "M1000"
        assert result['isbn'] == "978-0-123456-78-9"
        assert result['status'] == "active"
        assert result['is_overdue'] == False
        assert result['days_overdue'] == 0
        assert result['late_fee'] == 0
        assert result['return_date'] is None
