def binar(list, x):
    left = 0
    right = len(list) - 1
    while left <= right:
        centr = (left + right) // 2
        if list[centr] == x:
            return True
        elif list[centr] < x:
            left = centr + 1
        else:
            right = centr - 1
    return False
