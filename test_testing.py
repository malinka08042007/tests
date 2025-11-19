def bubble(a):
    flag=True
    while flag:
        flag=False
        for i in range(len(a)-1):
            if a[i]>a[i+1]:
                a[i],a[i+1]=a[i+1],a[i]
                flag=True
    return a
#сортировка выборкой 
def insertion(a):
    for i in range (1,len(a)):
        insert=a[i]
        j=i-1
        while j>=0 and a[j]>insert:
            a[j+1]=a[j]
            j-= 1
        a[j+1]=insert
    return(a)
def selection(a):
    for i in range(len(a)):
        minn=i #наименьшее значение индекса
        for j in range(i+1,len(a)):
            if a[j]<a[minn]:
                minn=j
        a[i],a[minn]=a[minn],a[i]
    return(a)
def semirich(x):
    s=''
    while x > 0:
        s=str(x%7)+s
        x=x//7
    return(int(s))
def test_semirich():
    assert semirich(120)==231
def celsius_to_fahrenheit(celsius):
    #Конвертирует градусы Цельсия в Фаренгейты
    return celsius * 9/5 + 32
def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(-40) == -40
    assert celsius_to_fahrenheit(20) == 68

def is_triangle(a, b, c):
    return (a + b > c) and (a + c > b) and (b + c > a)
def test_is_triangle():
    assert is_triangle(3, 4, 5) == True 

def calculate_discount(price, discount_percent):
    #Вычисляет цену со скидкой
    discount = price * discount_percent / 100
    return round(price - discount, 2)

def test_calculate_discount():
    assert calculate_discount(100, 10) == 90.0
    assert calculate_discount(50, 20) == 40.0
    assert calculate_discount(1000, 0) == 1000.0

def is_leap_year(year):
    #Проверяет, является ли год високосным
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def test_is_leap_year():
    assert is_leap_year(2020) == True
    assert is_leap_year(1900) == False
    assert is_leap_year(2000) == True
    assert is_leap_year(2021) == False

def test_bubble():
    a=[1,4,3,6,2]
    b=[1,2,3,4,6]
    assert bubble(a)==b
def test_selection():
    a=[1,4,3,6,2]
    b=[1,2,3,4,6]
    assert selection(a)==b
def test_insertion():
    a=[1,4,3,6,2]
    b=[1,2,3,4,6]
    assert insertion(a)==b
def sum2(x,y):
    return x + y
def test_sum2():
    assert sum2(2,3) == 5