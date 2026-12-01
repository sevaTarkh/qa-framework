






# a, b, c = map(int, input().split())
# print(a, b, c)


# my_list = [5, 3, 7, 4, 2, 1]
# print(sorted(my_list, reverse=True))
#
# my_list_3 = [1, 2, 3]
# print(','.join(map(str, my_list_3)))
#
# my_sentense = 'Привет меня зовут Евгакедий'
# print(max(my_sentense.split(), key=len))
#
# list_6 = [-1, 2, 3, -6, -2, 54, -78, 0]
#
# print(sum(1 for n in list_6 if n>0))



# 1. Средняя температура
# Вход: температуры через пробел.
# Вывести среднее, округлённое до одного знака.
# •	Вход: 3 -2 5 0
# •	Выход: 1.5
# word='вавав'
# def is_palindrome(my_word):
#     left, right = 0, len(my_word) - 1
#     while left < right:
#         if my_word[left] != my_word[right]:
#             return False
#         left +=1
#         right -= 1
#     return True
# print(is_palindrome(word))

s = '([{}])()'
def is_brackets_ok(brackets):
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    stack = []

    for ch in brackets:
        if ch in '({[':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(is_brackets_ok(s))

prices = ['100', '250', '75']
new_prices = list(map(int, prices))
print(new_prices)

names = ['Аня', 'Константин', 'Ли']

list_lengths = list(map(len, names))
print(list_lengths)


nums = [5, -3, 0, 8, -1, 2]
positive_nums = list(filter(lambda x: x>0, nums))
print(positive_nums)





