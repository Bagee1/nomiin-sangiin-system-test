"""
Гишүүний класс
"""
from datetime import datetime
import re
from typing import Optional


class Member:
    """
    Номын сангийн гишүүний мэдээлэл
    
    Attributes:
        member_id (str): Гишүүний уникаль дугаар
        name (str): Гишүүний нэр
        email (str): Имэйл хаяг (уникаль)
        phone (str): Утасны дугаар
        address (str): Хаяг
        registration_date (datetime): Бүртгэлийн огноо
        active (bool): Идэвхтэй эсэх
    """
    
    _member_counter = 1000  # Автомат ID үүсгэхэд ашиглана
    
    def __init__(
        self,
        name: str,
        email: str,
        phone: str,
        address: str,
        member_id: Optional[str] = None
    ):
        """
        Гишүүн үүсгэх
        
        Args:
            name: Гишүүний нэр (заавал)
            email: Имэйл хаяг (заавал, уникаль)
            phone: Утасны дугаар (заавал)
            address: Хаяг
            member_id: Гишүүний ID (optional, автоматаар үүснэ)
            
        Raises:
            ValueError: Буруу өгөгдөл оруулсан тохиолдолд
        """
        # Валидаци
        if not name or not isinstance(name, str):
            raise ValueError("Гишүүний нэр заавал шаардлагатай")
        if not email or not self._validate_email(email):
            raise ValueError("Имэйл формат буруу")
        if not phone or not isinstance(phone, str):
            raise ValueError("Утасны дугаар заавал шаардлагатай")
        if not address or not isinstance(address, str):
            raise ValueError("Хаяг заавал шаардлагатай")
        
        # ID үүсгэх эсвэл assign хийх
        if member_id:
            self.member_id = member_id
        else:
            self.member_id = self._generate_member_id()
        
        self.name = name
        self.email = email.lower()  # Email-г жижиг үсгээр хадгална
        self.phone = phone
        self.address = address
        self.registration_date = datetime.now()
        self.active = True
    
    @staticmethod
    def _validate_email(email: str) -> bool:
        """
        Имэйлийн формат шалгах
        
        Args:
            email: Имэйл хаяг
            
        Returns:
            bool: Зөв формат бол True
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @classmethod
    def _generate_member_id(cls) -> str:
        """
        Автоматаар гишүүний ID үүсгэх
        
        Returns:
            str: Шинэ member ID (M1000, M1001, ...)
        """
        member_id = f"M{cls._member_counter}"
        cls._member_counter += 1
        return member_id
    
    def update_info(
        self,
        name: Optional[str] = None,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        address: Optional[str] = None
    ) -> None:
        """
        Гишүүний мэдээлэл засах
        
        Args:
            name: Шинэ нэр
            email: Шинэ имэйл
            phone: Шинэ утас
            address: Шинэ хаяг
            
        Raises:
            ValueError: Буруу имэйл формат
        """
        if name:
            self.name = name
        if email:
            if not self._validate_email(email):
                raise ValueError("Имэйл формат буруу")
            self.email = email.lower()
        if phone:
            self.phone = phone
        if address:
            self.address = address
    
    def deactivate(self) -> None:
        """Гишүүнийг идэвхгүй болгох"""
        self.active = False
    
    def activate(self) -> None:
        """Гишүүнийг идэвхтэй болгох"""
        self.active = True
    
    def __str__(self) -> str:
        """String representation"""
        return f"Member({self.name}, ID: {self.member_id})"
    
    def __repr__(self) -> str:
        """Detailed representation"""
        return (
            f"Member(id='{self.member_id}', name='{self.name}', "
            f"email='{self.email}', active={self.active})"
        )
    
    def to_dict(self) -> dict:
        """
        Гишүүний мэдээллийг dictionary болгох
        
        Returns:
            dict: Гишүүний мэдээлэл
        """
        return {
            'member_id': self.member_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'registration_date': self.registration_date.isoformat(),
            'active': self.active
        }
