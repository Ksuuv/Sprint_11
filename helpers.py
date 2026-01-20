import allure
import random
import string


@allure.step('Метод для генерации строк')
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

email = generate_random_string(10)
password = generate_random_string(10)