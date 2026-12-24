def ask():
    n=int(input("Введите количество оценок: "))
    result1=0
    result2=0
    if n>0:
        for i in range(n):
            grade=int(input("Введите оценку: "))
            if 2<=grade<=5:
                weight=int(input("Введите вес оценки: "))
                if 1<=weight<=10:
                    inall=grade*weight
                    result1+=inall
                    result2+=weight
                else:
                    print("!ОШИБКА! Проверьте, что вы правильно вписали вес оценки")
            else:
                print("!ОШИБКА! Проверьте, что вы правильно вписали оценку")
    else:
        print("!ОШИБКА! Проверьте, что вы правильно ввели количество оценок")
    return result1, result2
def average():
    result1,result2=ask()
    if result2>0:
        print("Средний балл:", round(result1/result2, 2))
    else:
        print("!ОШИБКА! Нет ни одной подходящей оценки")
def needed_grades():
    result1,result2=ask()
    if result2>0:
        goal=float(input("Введите желаемый средний балл: "))
        grade_goal=int(input("Введите какими оценками вы хотите изменить ваш средний балл: "))
        weight_goal=int(input("Введите вес оценок, который должен быть для получения необходимого балла: "))
        n=1
        ok=True
        if not 2<=grade_goal<=5:
            print("!ОШИБКА! Проверьте, что вы правильно ввели оценку, используемую для изменения балла")
            ok=False
        if not 2<=goal<=5:
            print("!ОШИБКА! Проверьте, что вы правильно ввели желаемый средний балл")
            ok=False
        if not 1<=weight_goal<=10:
            print("!ОШИБКА! Проверьте, что вы правильно ввели вес оценок, который должен быть для получения необходимого балла")
            ok=False
        if ok and not grade_goal>goal:
            print("!ОШИБКА! Добавляемая оценка должна быть выше желаемого среднего")
            ok=False
        if ok:
            while True:
                if result1/result2>=goal:
                    print("Необходимый балл уже есть")
                    break
                else:
                    product=(result1+n*grade_goal*weight_goal)/(result2+n*weight_goal)
                    if product<goal:
                        n+=1
                    else:
                        print("Вам необходимо", n, "раз(a) получить оценку", grade_goal, "весом", weight_goal, "для получения", goal)
                        break
    else:
        print("!ОШИБКА! Нет ни одной подходящей оценки")
print("Made by Artishon (GitHub)")
while True:
    print("\n0-Выход\n1-подсчёт среднего балла\n2-подсчёт количества необходимых оценок для определённого среднего балла")
    try:
        x=int(input("Введите номер команды: "))
        if x==1:
            while True:
                try:
                    average()
                    break
                except ValueError:
                    print("!ОШИБКА! Данные необходимо ввести цифрами, попробуйте заново")
        elif x==2:
            while True:
                try:
                    needed_grades()
                    break
                except ValueError:
                    print("!ОШИБКА! Данные необходимо ввести цифрами, попробуйте заново")
        elif x==0:
                break
        else:
            print("!ОШИБКА! Проверьте, что вы правильно ввели номер команды")
    except ValueError:
        print("!ОШИБКА! Данные необходимо ввести цифрами, попробуйте заново")
input("Нажмите Enter, чтобы выйти")