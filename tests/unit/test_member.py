"""
Member классын unit тестүүд
"""
import pytest
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.member import Member


class TestMemberCreation:
    """Гишүүн үүсгэх тестүүд"""
    
    def test_create_member_success(self):
        """TC-006: Гишүүн амжилттай үүсгэх"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        assert member.name == "Батбаяр"
        assert member.email == "bat@email.com"
        assert member.phone == "99001122"
        assert member.address == "УБ хот"
        assert member.member_id.startswith("M")
        assert member.active == True
        assert isinstance(member.registration_date, datetime)
    
    def test_create_member_with_custom_id(self):
        """Custom ID-тэй гишүүн"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот",
            member_id="M9999"
        )
        
        assert member.member_id == "M9999"
    
    def test_create_member_email_lowercase(self):
        """Имэйл жижиг үсэгт хөрвөх"""
        member = Member(
            name="Батбаяр",
            email="BAT@EMAIL.COM",
            phone="99001122",
            address="УБ хот"
        )
        
        assert member.email == "bat@email.com"
    
    def test_create_member_empty_name(self):
        """Хоосон нэр"""
        with pytest.raises(ValueError, match="Гишүүний нэр заавал шаардлагатай"):
            Member(
                name="",
                email="bat@email.com",
                phone="99001122",
                address="УБ хот"
            )
    
    def test_create_member_invalid_email(self):
        """TC-008: Буруу имэйл формат"""
        with pytest.raises(ValueError, match="Имэйл формат буруу"):
            Member(
                name="Батбаяр",
                email="invalid-email",
                phone="99001122",
                address="УБ хот"
            )
    
    def test_create_member_invalid_email_no_at(self):
        """@ тэмдэггүй имэйл"""
        with pytest.raises(ValueError, match="Имэйл формат буруу"):
            Member(
                name="Батбаяр",
                email="batemail.com",
                phone="99001122",
                address="УБ хот"
            )
    
    def test_create_member_invalid_email_no_domain(self):
        """Домэйнгүй имэйл"""
        with pytest.raises(ValueError, match="Имэйл формат буруу"):
            Member(
                name="Батбаяр",
                email="bat@",
                phone="99001122",
                address="УБ хот"
            )
    
    def test_create_member_empty_phone(self):
        """Хоосон утас"""
        with pytest.raises(ValueError, match="Утасны дугаар заавал шаардлагатай"):
            Member(
                name="Батбаяр",
                email="bat@email.com",
                phone="",
                address="УБ хот"
            )
    
    def test_create_member_empty_address(self):
        """Хоосон хаяг"""
        with pytest.raises(ValueError, match="Хаяг заавал шаардлагатай"):
            Member(
                name="Батбаяр",
                email="bat@email.com",
                phone="99001122",
                address=""
            )


class TestMemberIDGeneration:
    """Member ID үүсгэх тестүүд"""
    
    def test_auto_generated_ids_unique(self):
        """Автомат ID уникаль байх"""
        member1 = Member(
            name="Батбаяр",
            email="bat1@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        member2 = Member(
            name="Дорж",
            email="dorj@email.com",
            phone="99001133",
            address="УБ хот"
        )
        
        assert member1.member_id != member2.member_id
    
    def test_auto_generated_id_format(self):
        """ID формат зөв байх (M + тоо)"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        assert member.member_id.startswith("M")
        assert member.member_id[1:].isdigit()


class TestMemberUpdate:
    """Гишүүний мэдээлэл засах тестүүд"""
    
    def test_update_name(self):
        """Нэр засах"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        member.update_info(name="Батжаргал")
        assert member.name == "Батжаргал"
    
    def test_update_email(self):
        """Имэйл засах"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        member.update_info(email="new@email.com")
        assert member.email == "new@email.com"
    
    def test_update_email_invalid(self):
        """Буруу имэйлээр засах"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        with pytest.raises(ValueError, match="Имэйл формат буруу"):
            member.update_info(email="invalid-email")
    
    def test_update_phone(self):
        """Утас засах"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        member.update_info(phone="88001122")
        assert member.phone == "88001122"
    
    def test_update_address(self):
        """Хаяг засах"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        member.update_info(address="Дархан хот")
        assert member.address == "Дархан хот"
    
    def test_update_multiple_fields(self):
        """Олон талбар засах"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        member.update_info(
            name="Батжаргал",
            email="batjargal@email.com",
            phone="88001122"
        )
        
        assert member.name == "Батжаргал"
        assert member.email == "batjargal@email.com"
        assert member.phone == "88001122"
        assert member.address == "УБ хот"  # Өөрчлөгдөөгүй


class TestMemberActivation:
    """Гишүүний идэвхжүүлэлтийн тестүүд"""
    
    def test_deactivate_member(self):
        """Гишүүнийг идэвхгүй болгох"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        assert member.active == True
        member.deactivate()
        assert member.active == False
    
    def test_activate_member(self):
        """Гишүүнийг идэвхтэй болгох"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        member.deactivate()
        assert member.active == False
        
        member.activate()
        assert member.active == True


class TestMemberEmailValidation:
    """Имэйл валидацийн тестүүд (White Box Testing)"""
    
    def test_validate_email_valid(self):
        """Зөв имэйл форматууд"""
        valid_emails = [
            "test@example.com",
            "user.name@example.com",
            "user+tag@example.co.uk",
            "user_123@test-domain.org"
        ]
        
        for email in valid_emails:
            result = Member._validate_email(email)
            assert result == True, f"Email {email} should be valid"
    
    def test_validate_email_invalid(self):
        """Буруу имэйл форматууд"""
        invalid_emails = [
            "notanemail",
            "@example.com",
            "user@",
            "user @example.com",
            "user@example"
        ]
        
        for email in invalid_emails:
            result = Member._validate_email(email)
            assert result == False, f"Email {email} should be invalid"


class TestMemberRepresentation:
    """Гишүүн харуулах тестүүд"""
    
    def test_str(self):
        """__str__ метод"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        result = str(member)
        assert "Батбаяр" in result
        assert member.member_id in result
    
    def test_repr(self):
        """__repr__ метод"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        result = repr(member)
        assert "Member" in result
        assert member.member_id in result
        assert "bat@email.com" in result
    
    def test_to_dict(self):
        """to_dict метод"""
        member = Member(
            name="Батбаяр",
            email="bat@email.com",
            phone="99001122",
            address="УБ хот"
        )
        
        result = member.to_dict()
        
        assert result['name'] == "Батбаяр"
        assert result['email'] == "bat@email.com"
        assert result['phone'] == "99001122"
        assert result['address'] == "УБ хот"
        assert result['member_id'] == member.member_id
        assert result['active'] == True
        assert 'registration_date' in result
