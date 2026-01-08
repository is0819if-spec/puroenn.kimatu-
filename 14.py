numbers = {"いち":1,"に":2,"さん":3,"し":4,"ご":5}
for keys,values in numbers.items():
    if values%2 == 0:
        print(keys,values,"偶数")
    else:
        print(keys,values)