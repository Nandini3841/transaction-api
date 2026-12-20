from enum import Enum


class TransactionStatus(Enum):
    COMPLETED = 1
    PENDING = 2
    FAILED = 3
    REFUNDED = 4


def calculate_fee(amount: float, fee:float):
    return (amount * fee)/100

def is_valid_amount(amount:float):
    return amount > 0

def is_refundable(status: TransactionStatus):
    return status == TransactionStatus.COMPLETED

print(calculate_fee(200, 2.5))
print(is_valid_amount(100))
print(is_valid_amount(0))
print(is_refundable(TransactionStatus.COMPLETED))
print(is_refundable(TransactionStatus.REFUNDED))