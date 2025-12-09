# decimal_utils.py
from decimal import Decimal, getcontext

# 전체 precision 설정 (원하는 prec로 조정)
getcontext().prec = 28  # 예: 28자리 정도면 충분히 넉넉

def D(value) -> Decimal:
    """어떤 값이 들어와도 Decimal로 변환"""
    if isinstance(value, Decimal):
        return value
    return Decimal(str(value))
