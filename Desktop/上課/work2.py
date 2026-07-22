def add(num_list: list[int]) -> int:
    return num_list[0] + num_list[1] + num_list[2]

def average(num: list[int]) -> float:
    total = add(num)
    return total /3

n1 = int(input())
n2 = int(input())
n3 = int(input())

number = [n1, n2, n3]
print (average(number))