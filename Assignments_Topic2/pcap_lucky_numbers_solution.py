import random

todays_draw = []
available_nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]


class InvalidTicketException(Exception):
    pass


def lotto_draw():
    
    global todays_draw
    todays_draw = random.sample(available_nums, k=3)
    todays_draw.sort()
    
    print(f"The result of today's draw is........\n\n{todays_draw}")


def check_numbers():
    
    correct_nums = 0
    
    print('\nPlease enter your lotto numbers, separated by commas')
    user_input = input()
    
    your_numbers = user_input.split(',')
    
    try:
        if len(your_numbers) != 3: 
            raise InvalidTicketException('\nInvalid Ticket:\tShould contain three numbers')
        
        for i in range(len(your_numbers)):
            your_numbers[i] = int(your_numbers[i])
            
        for num in your_numbers:
            assert num in available_nums,'\nThis ticket contains numbers that are not in the draw (1 to 25)'
            
    except(InvalidTicketException, ValueError) as e:
        print('\n', e.args[0])
        return
    except Exception as e:
        print(e.args[0])
        return
    else:
        print('\nThank you for providing your lotto numbers. We will check them now.....')

    for num in your_numbers:
        if num in todays_draw:
            print(f'\n***{num} was drawn***')
            correct_nums += 1
    
    print(f'\nYou got {correct_nums} number/s correct!')
    
    if correct_nums == 3:
        print(f'\nWow, you have won the lotto!')


lotto_draw()
check_numbers()
