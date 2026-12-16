import time

# Автомат Мура

state = "Ожидание"

def get_output(state):
    if state == "Ожидание":
        return "Готова к работе"
    elif state == "Разогрев":
        return "Идет разогрев"
    elif state == "Пауза":
        return "Разогрев остановлен"
    elif state == "Завершено":
        return "Разогрев закончен"


def moore(event):
    global state

    if state == "Ожидание" and event == "start":
        state = "Разогрев"
    elif state == "Разогрев" and event == "open":
        state = "Пауза"
    elif state == "Разогрев" and event == "timer":
        state = "Завершено"
    elif state == "Пауза" and event == "close":
        state = "Разогрев"
    elif state == "Завершено" and event == "start":
        state = "Разогрев"

    return get_output(state)


# Автомат Мили

state2 = "Ожидание"

def mealy(event):
    global state2

    if state2 == "Ожидание" and event == "start":
        state2 = "Разогрев"
        return "Разогрев начался"

    elif state2 == "Разогрев" and event == "open":
        state2 = "Пауза"
        return "Дверца открыта, пауза"

    elif state2 == "Разогрев" and event == "timer":
        state2 = "Завершено"
        return "Разогрев закончен"

    elif state2 == "Пауза" and event == "close":
        state2 = "Разогрев"
        return "Разогрев продолжен"

    elif state2 == "Завершено" and event == "start":
        state2 = "Разогрев"
        return "Разогрев начался"

    return "Ничего не происходит"


# Сравнение и таймер

events = ["start", "open", "close", "timer"] * 10000
start = time.time()

for event in events:
    moore(event)

time_moore = time.time() - start
start = time.time()

for event in events:
    mealy(event)

time_mealy = time.time() - start

print("Время автомата Мура:", time_moore)
print("Время автомата Мили:", time_mealy)


# Машина Тьюринга

tape = ["S", "O", "C", "T"]
head = 0
state3 = "Ожидание"

while head < len(tape):

    symbol = tape[head]

    if state3 == "Ожидание" and symbol == "S":
        state3 = "Разогрев"

    elif state3 == "Разогрев" and symbol == "O":
        state3 = "Пауза"

    elif state3 == "Разогрев" and symbol == "T":
        state3 = "Завершено"

    elif state3 == "Пауза" and symbol == "C":
        state3 = "Разогрев"

    head += 1

print("Результат машины Тьюринга:", state3)
