from worker import Worker


def find_workers_with_experience(workers, minimum_experience, current_year=None):
    if minimum_experience < 0:
        raise ValueError('Значение стажа не может быть отрицательным.')
    return [worker for worker in workers
            if worker.experience(current_year) > minimum_experience]


def add_worker(workers, full_name, position, salary, hire_year):
    worker = Worker(full_name, position, salary, hire_year)
    workers.append(worker)
    return worker
