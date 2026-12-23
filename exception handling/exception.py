try:
    a=10
    b=int(input())
    print(a/b)
except  ZeroDivisionError:
    print("Division by zero  is not allowed")
except ValueError:
    print("invalid value")
else:
    print("bye!!")
finally:
    print("Thankyou")