import random

def get_ticket_numbers(min_num: int, max_num: int, quantity: int) -> list:
    result = []
    if 1 <= min_num < max_num <= 1000 and 0 < quantity <= (max_num - min_num + 1):
        while len(result) < quantity:
            number = random.randint(min_num, max_num)
            if number not in result:
                result.append(number)
    return sorted(result)

print(f"The winning numbers are: {get_ticket_numbers(10, 100, 6)}")