from fastapi import FastAPI

app = FastAPI()

a = float(input("첫 번째 숫자: "))
op = input("연산자 입력 (+, -, *, /): ")
b = float(input("두 번째 숫자: "))

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
else:
    print("잘못된 연산자입니다.")