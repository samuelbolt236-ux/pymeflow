from dataclasses import dataclass


@dataclass
class Customer:
    """entidad o dominio que representa a un cliente"""

    id: int
    name: str
    email: str
    phone_number: str
    is_active: bool = True
