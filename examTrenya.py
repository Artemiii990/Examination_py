import random
import os

#Рекорды(общие) -----------------------------------------------------------------------------------------------
overall_record = 0
life_count_out = 0

#Функции -----------------------------------------------------------------------------------------------------

def generate_numbers():
    return random.randint(1, 100)

def plus_trainer_only():
    life_count = 3
    score = 0
    global life_count_out, overall_record
    while life_count > 0:
        first_item  = generate_numbers()
        second_item = generate_numbers()
        print(f"В тебе є {life_count} життя, якщо правильно даси відповідь то гра зарахує +1, якщо ні то -1. Гра триває, поки є життя.")
        user_input_plus_only = input(f"Скільки буде {first_item} + {second_item} = ")
        result_plus_only = first_item + second_item
        quit_item = (["quit"])
        if user_input_plus_only in quit_item:
            score = 0
            print(f"Гра була завершена вашою командою: {user_input_plus_only}, ваш рахунок за цю гру {score} а рахунок за всі ігри: {overall_record}")
            return Menu()
        try:
            user_input_int = int(user_input_plus_only)
        except ValueError:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            continue

        if user_input_int == result_plus_only:
            print("Ви правильно вирішили.")
            score += 1
            overall_record += 1
            print(f"До твого рахунку додано +1, тепер у тебе: {life_count} життя та рахунок:{score}")
        elif user_input_plus_only != result_plus_only:
            print(f"Неправильно, {first_item} + {second_item} = {result_plus_only}")
            life_count -= 1
            life_count_out +=1
            print(f"Від твого життя віднято -1, залишилося {life_count} життя(-єв), рахунок:{score}")
        else:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            return plus_trainer_only()
    else:
        print(f"Ви вичерпали всі свої життя їхня кількість {life_count},ваш рахунок виходе {score} . Гра завершена. Дякую за участь!")
        saving_data()
        best_records_user()
        function_offer_plus_only(score)



def minus_trainer_only():
    life_count = 3
    score = 0
    global life_count_out, overall_record
    while life_count > 0:
        first_item  = generate_numbers()
        second_item = generate_numbers()
        print(f"В тебе є {life_count} життя, якщо правильно даси відповідь то гра зарахує +1, якщо ні то -1. Гра триває, поки є життя.")
        user_input_minus_only = input(f"Скільки буде {first_item} - {second_item} = ")
        result_minus_only = first_item - second_item
        quit_item = (["quit"])

        if user_input_minus_only in quit_item:
            score = 0
            print(f"Гра була завершена вашою командою: {user_input_minus_only}, ваш рахунок за цю гру {score}, за усі ігри {overall_record}.")
            return Menu()

        try:
            user_input_minus_int = int(user_input_minus_only)
        except ValueError:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            continue

        if user_input_minus_int == result_minus_only:
            print("Ви правильно вирішили.")
            score += 1
            overall_record += 1
            print(f"До твого рахунку додано +1, тепер у тебе: {life_count} життя та рахунок:{score}")

        elif user_input_minus_only != result_minus_only:
            print(f"Неправильно, {first_item} - {second_item} = {result_minus_only}")
            life_count -= 1
            life_count_out +=1
            print(f"Від твого життя віднято -1, залишилося {life_count} життя(-єв), рахунок:{score}")
            
        else:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            return minus_trainer_only()
    else:
        print(f"Ви вичерпали всі свої життя їхня кількість {life_count},ваш рахунок виходе {score} . Гра завершена. Дякую за участь!")
        saving_data()
        best_records_user()
        function_offer_minus_only(score)




def multiplication_trainer_only():
    life_count = 3
    score = 0
    global life_count_out, overall_record
    while life_count > 0:
        first_item  = generate_numbers()
        second_item = generate_numbers()
        print(f"В тебе є {life_count} життя, якщо правильно даси відповідь то гра зарахує +1, якщо ні то -1. Гра триває, поки є життя.")
        user_input_multiplication_only = input(f"Скільки буде {first_item} * {second_item} = ")
        result_multi_only = first_item * second_item
        quit_item = (["quit"])

        if user_input_multiplication_only in quit_item:
            score = 0
            print(f"Гра була завершена вашою командою: {user_input_multiplication_only}, ваш рахунок за цю гру {score}, за всі інші {overall_record}.")
            return Menu()

        try:
            user_input_mult_int = int(user_input_multiplication_only)
        except ValueError:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            continue

        if user_input_mult_int == result_multi_only:
            print("Ви правильно вирішили.")
            score += 1
            overall_record += 1
            print(f"До твого рахунку додано +1, тепер у тебе: {life_count} життя та рахунок:{score}")
        elif user_input_multiplication_only != result_multi_only:
            print(f"Неправильно, {first_item} * {second_item} = {result_multi_only}")
            life_count -= 1
            life_count_out +=1
            print(f"Від твого життя віднято -1, залишилося {life_count} життя(-єв), рахунок:{score}")
        else:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            return multiplication_trainer_only()
    else:
        print(f"Ви вичерпали всі свої життя їхня кількість {life_count},ваш рахунок виходе {score} . Гра завершена. Дякую за участь!")
        saving_data()
        best_records_user()
        function_offer_multiplication_only(score)

        


def division_trainer_only():
    life_count = 3
    score = 0
    first_item  = generate_numbers()
    second_item = generate_numbers()
    global life_count_out, overall_record
    while life_count > 0:
        print(f"В тебе є {life_count} життя, якщо правильно даси відповідь то гра зарахує +1, якщо ні то -1. Гра триває, поки є життя.")
        user_input_division_only = input(f"Скільки буде {first_item} / {second_item} = ")
        result_div_only = first_item / second_item
        quit_item = (["quit"])

        if user_input_division_only in quit_item:
            score = 0
            print(f"Гра була завершена вашою командою: {user_input_division_only}, ваш рахунок за цю гру {score}, за інші {overall_record}.")
            return Menu()

        try:
            if first_item and second_item % 2:
                    user_input_div_int = int(user_input_division_only)
            else:
                user_input_div_int = float(user_input_division_only)
        except ValueError:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            continue

        if user_input_div_int == result_div_only:
            print("Ви правильно вирішили.")
            score += 1
            overall_record += 1
            print(f"До твого рахунку додано +1, тепер у тебе: {life_count} життя та рахунок:{score}")
        elif user_input_division_only != result_div_only:
            print(f"Неправильно, {first_item} / {second_item} = {result_div_only}")
            life_count -= 1
            life_count_out +=1
            print(f"Від твого життя віднято -1, залишилося {life_count} життя(-єв), рахунок:{score}")
            
        else:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            return division_trainer_only()
    else:
        print(f"Ви вичерпали всі свої життя їхня кількість {life_count},ваш рахунок виходе {score} . Гра завершена. Дякую за участь!")
        saving_data()
        best_records_user()
        function_offer_division_only(score)






def combo_mix():
    life_count = 3
    score = 0
    first_item  = generate_numbers()
    second_item = generate_numbers()
    global life_count_out, overall_record
    while life_count > 0:
        print(f"В тебе є {life_count} життя, якщо правильно даси відповідь то гра зарахує +1, якщо ні -1. Гра триває, поки є життя.")
        random_znak = random.choice(["*", "/", "+", "-"])
        quit_item = (["quit"])
        
        if random_znak == "+":
            result_mix = first_item + second_item
        elif random_znak == "-":
            result_mix = first_item - second_item
        elif random_znak == "*":
            result_mix = first_item * second_item
        elif random_znak == "/":
            result_mix = first_item / second_item

        user_input_mix_only = input(f"Скільки буде {first_item} {random_znak} {second_item} = ")
        if user_input_mix_only in quit_item:
            score = 0
            print(f"Гра була завершена вашою командою: {user_input_mix_only}, ваш рахунок за цю гру {score}, за всі інші {overall_record}.")
            return Menu()

        try:
            user_input_mix_int = int(user_input_mix_only)
        except ValueError:
            print(f"Сталась помилка, при введенні данних, будь ласка спробуйте ще раз.")
            continue

        if user_input_mix_int == result_mix:
            print("Ви правильно вирішили.")
            score += 1
            print(f"До твого рахунку додано +1, тепер у тебе: {life_count} життя та рахунок:{score}")

        else:
            print(f"Неправильно, {first_item} {random_znak} {second_item} = {result_mix}")
            life_count -= 1
            life_count_out += 1
            print(f"Від твого життя віднято -1, залишилося {life_count} життя(-єв), рахунок:{score}")
    else:
        print(f"Ви вичерпали всі свої життя їхня кількість {life_count},ваш рахунок виходе {score} . Гра завершена. Дякую за участь!")
        saving_data()
        best_records_user()
        function_offer_combo_mix(score)


#Запросы после функции ----------------------------------------------------------------------------------------------------------------------------------



def function_offer_plus_only(score):
    input_answer = input("Бажаєте повернутись в меню? чи продовжимо цю ж гру? (menu/cont)?\nВаш вибір: ")
    if input_answer == "menu":
        return Menu()
    elif input_answer == "quit":
        score = 0
        print(f"Гра була завершена, командою {input_answer}, ваш рахунок {score}.")
        return Menu()
    elif input_answer == "cont":
       return plus_trainer_only()
    else:
        print("Некорректний ввод дії.")
        return function_offer_plus_only()
        


def function_offer_minus_only(score):
    input_answer = input("Бажаєте повернутись в меню? чи продовжимо цю ж гру? (menu/cont)?\nВаш вибір: ")
    if input_answer == "menu":
        return Menu()
    elif input_answer == "quit":
        score = 0
        print(f"Гра була завершена, командою {input_answer}, ваш рахунок {score}.")
        return Menu()
    elif input_answer == "cont":
        return minus_trainer_only()
    else:
        print("Некорректний ввод дії.")
        return function_offer_minus_only()


def function_offer_multiplication_only(score):
    input_answer = input("Бажаєте повернутись в меню? чи продовжимо цю ж гру? (menu/cont)?\nВаш вибір: ")
    if input_answer == "menu":
        return Menu()
    elif input_answer == "quit":
        score = 0
        print(f"Гра була завершена, командою {input_answer}, ваш рахунок {score}.")
        return Menu()
    elif input_answer == "cont":
        return multiplication_trainer_only()
    else:
        print("Некорректний ввод дії.")
        return function_offer_multiplication_only()
        


def function_offer_division_only(score):
    input_answer = input("Бажаєте повернутись в меню? чи продовжимо цю ж гру? (menu/cont)?\nВаш вибір: ")
    if input_answer == "menu":
        return Menu()
    elif input_answer == "quit":
        score = 0
        print(f"Гра була завершена, командою {input_answer}, ваш рахунок {score}.")
        return Menu()
    elif input_answer == "cont":
        return division_trainer_only()
    else:
        print("Некорректний ввод дії.")
        return function_offer_division_only()




def function_offer_combo_mix(score):
    input_answer = input("Бажаєте повернутись в меню? чи продовжимо цю ж гру? (menu/cont)?\nВаш вибір: ")
    if input_answer == "menu":
        return Menu()
    elif input_answer == "quit":
        score = 0
        print(f"Гра була завершена, командою {input_answer}, ваш рахунок {score}.")
        return Menu()
    elif input_answer == "cont":
        return combo_mix()
    else:
        print("Некорректний ввод дії.")
        return function_offer_combo_mix()
        
#Файлы-----------------------------------------------------------------------------------------------




def saving_data():
    try:
        with open("score.txt", "w") as file_score_write: 
            file_score_write.write(f"Грав : {name}\nРахунок користувача за усі ігри: {overall_record}\nКількість використаних життів: {life_count_out}\nІсторія ігор: {name_game}")
            file_score_write.close()
        with open("score.txt","r") as file_score_read:
            file_score_read = file_score_read.read()
            print(file_score_read)
    except FileNotFoundError as e:
        print(f'Помилка у {e}.')
    

def delete_data():
    global overall_record, life_count_out, name_game
    try:
        input_user = input("Чи бажаєте ви онулити ваші досягнення? та почати спочатку?(ОНУЛИТИ-НЕ ОНУЛЯТИ)(1/2) :")
        if input_user == "1":
            overall_record = 0
            life_count_out = 0
            name_game = []
            with open("score.txt", "w") as file_result:
                file_result.write(f"Грав : {name}\n"
                                  f"Рахунок користувача за усі ігри:{overall_record}\n"
                                  f"Кількість використаних життів:{life_count_out}\n"
                                  f"Історія ігор: {name_game}")
            print("Результат був анульован.")
            return Menu()  

        elif input_user == "2":
            return Menu()

    except FileNotFoundError as e:
        print(f'Помилка у {e}.')


def best_records_user():
    global overall_record, life_count_out, name_game
    try:
        if overall_record >= 5 and life_count_out >= 2:
            with open("best_scores.txt", "w") as file_best_rec:
                file_best_rec.write(f"Грав : {name}\n"
                                    f"Рахунок користувача за СУПЕР-гру:{overall_record}\n"
                                    f"Кількість використаних життів за СУПЕР-гру:{life_count_out}\n"
                                    f"Історія СУПЕР-ігор: {name_game}")
            print("Вітаю вас)! в вас перший СУПЕР-результат.")
    except FileNotFoundError as e:
        print(f"Помилка у {e}")



def data_best_records_check():
    try:
        with open("best_scores.txt", "r") as file_best_check:
            file_best_score = file_best_check.read()
            print(file_best_score)
    except FileNotFoundError as e:
        print(f"Помилка у {e}")


def data_save_check():
    try:
        with open("score.txt", "r") as file_check:
            file_check_score = file_check.read()
            print(file_check_score)
            delete_data()
    except ValueError as e:
        print(f"Виникла помилка у {e}.")




#Меню --------------------------------------------------------------------------------------------------------

name = input("Привіт, як тебе звати? : ")
print(f"Добрий день {name}, ви запустили математичний тренажер.")

name_game = []

def Menu():
    global name_game
    try:
        input_user_function = input(f"Яку дію вы хочете обрати?\n1)Тренажер з плюсами\n2)Тренажер з мінусами\n3)Тренажер з множенням\n4)Тренажер з діленням\n5)Мікс (+,-,*,/)\n6)Показати останній результат\n7)Показати мої СУПЕР-результати\nВаш выбір:")
        if input_user_function == "1":
            name_game.append("Плюси")
            plus_trainer_only()
            return name_game
        elif input_user_function == "2":
            name_game.append("Мінуси")
            minus_trainer_only()
            return name_game
        elif input_user_function == "3":
            name_game.append("Множення")
            multiplication_trainer_only()
            return name_game
        elif input_user_function == "4":
            name_game.append("Ділення")
            division_trainer_only()
            return name_game
        elif input_user_function == "5":
            name_game.append("Комбо-Мікс")
            combo_mix() 
            return name_game
        elif input_user_function == "6":
            data_save_check()
            return name_game
        elif input_user_function == "7":
            data_best_records_check()
        else:
            print("Ви не правильно ввели дію.")
            return Menu()
    except ValueError as e:
        print(f"Сталася помилка у {e}.")

Menu()
