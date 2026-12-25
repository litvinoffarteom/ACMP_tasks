from decimal import*
print(Decimal("2.7182818284590452353602875").quantize(Decimal(f"1e-{int(input())}")))