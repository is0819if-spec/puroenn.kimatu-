# char = input("文字列：")
# for char2 in range(len(char)):
#     print(char[char2].isdigit())
#     # 数字ならTRUE、数字でなければFALSE

char=input("文字列:")
result=""
for c in char :
    if  c.isdigit():
        result += c
print(result)
# このコードは数字のコードのみを出したいときだけ
# 文字のみだけだとifの後にnotをつける