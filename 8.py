name = input('Здравствуйте! Как Вас зовут? ')
print(f'Очень приятно, {name}! Меня зовут Марк.')
user_age = int(input('Сколько Вам лет? '))
machine_age = 78
difference = abs(user_age - machine_age)
if user_age < machine_age:
    print(f'Да, {name}, я старше вас на {difference} лет')
elif user_age > machine_age:
    print(f'Да, {name}, Вы старше меня на {difference} лет')
else:
    print(f'Да, {name}, мы с Вами одного возраста')
question = input('Вам нравится программировать? ').lower()
if question == 'да':
    print('Превосходно! Уверен, у Вас получится написать множество полезных и хороших программ.')
elif question == 'нет':
    print('Жаль. Я думал, Вы сможете написать интересную программу для меня.')