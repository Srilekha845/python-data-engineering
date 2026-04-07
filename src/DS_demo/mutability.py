num = [1,"two",3]
def number():
    num.append(4)
    a = num
    return a
def alfa():
    num.append("four")
    b = num
    return b
def num_add():
    c = num+[4]
    return c
def alfa_add():
    d = num+['four']
    return d

print("number function:",number())
print("alfa function:",alfa())
print("number careful add", num_add())
print("alfa_add_careful:", alfa_add())

