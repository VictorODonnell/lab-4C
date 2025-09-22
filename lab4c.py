# 1a
KPL_TO_MPG = 2.352
MPG_TO_KPL = 0.425

def convert(direction, *values):
    out = []
    if direction == "kpl->mpg":
        for v in values:
            out.append(v * KPL_TO_MPG)
    elif direction == "mpg->kpl":
        for v in values:
            out.append(v * MPG_TO_KPL)
    return out

direction = input("Convert 'kpl->mpg' or 'mpg->kpl'? ").strip().lower()
nums = input("Enter values separated by spaces: ").split()
vals = []
for x in nums:
    try:
        vals.append(float(x))
    except:
        pass

res = convert(direction, *vals)
unit = "mpg" if direction == "kpl->mpg" else "kpl"
print("1a:", res, unit)

# 1b
def print_rev(*args):
    i = len(args) - 1
    while i >= 0:
        print(args[i])
        i -= 1

print("1b:")
print_rev(1, "two", 3.0, 4)

# 1c
def change_list(L):
    L.append(9)

def safe_list(L):
    L2 = L[:]
    L2.append(10)
    return L2

lst = [1, 2, 3]
change_list(lst)
print("1c list changed:", lst)

orig = [5, 6]
copy = safe_list(orig)
print("1c safe copy:", orig, copy)

def change_dict(d):
    d["x"] = 99

data = {"a": 1}
change_dict(data)
print("1c dict changed:", data)

# 1d
x = 5
def funct_1():
    x = 3

def funct_2():
    global x
    x = 2

funct_1()
print("1d after funct_1:", x)  # still 5
funct_2()
print("1d after funct_2:", x)  # now 2

# 2a
def my_func(a, b, *args, **c):
    print("args:", args)
    print("kwargs:", c)

print("2a:")
my_func(1, 2, 3, 4, 5)

# 2b
def my_func_global():
    global x
    x = 100

x = 10
my_func_global()
print("2b:", x)  # now 100

# for about a week I had issues with parsing multiple numeric inputs on one line was tricky at first with how the bad tokens caused crashes until I wrapped float() in a try/except and skipped invalid entries
# trying to understand all of this especially with the information I gathered outside of course work. I feel I am starting to get confused between learning python, c++ and c# around the same time
