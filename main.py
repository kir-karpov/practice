from worker_service import add_worker, find_workers_with_experience


def read_number(prompt, converter):
    while True:
        try:
            return converter(input(prompt).strip().replace(',', '.'))
        except ValueError:
            print('Введено некорректное значение. Повторите ввод.')


def add_worker_from_input(workers):
    while True:
        full_name = input('Фамилия и инициалы: ')
        position = input('Должность: ')
        salary = read_number('Заработная плата: ', float)
        hire_year = read_number('Год поступления на работу: ', int)
        try:
            add_worker(workers, full_name, position, salary, hire_year)
            return
        except (TypeError, ValueError) as error:
            print(f'Ошибка: {error}. Введите данные работника заново.')


def main():
    workers = []
    count = read_number('Введите количество работников: ', int)
    while count < 0:
        print('Количество работников не может быть отрицательным.')
        count = read_number('Введите количество работников: ', int)

    for number in range(1, count + 1):
        print(f'\nРаботник № {number}')
        add_worker_from_input(workers)

    minimum_experience = read_number('\nВведите значение стажа (в годах): ', int)
    matching_workers = find_workers_with_experience(workers, minimum_experience)

    if matching_workers:
        print('\nРаботники со стажем больше введённого значения:')
        for worker in matching_workers:
            print(worker.full_name)
    else:
        print('\nРаботники со стажем больше введённого значения отсутствуют.')


if __name__ == '__main__':
    main()
