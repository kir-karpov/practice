import unittest
from worker import Worker
from worker_service import find_workers_with_experience


class WorkerTests(unittest.TestCase):
    def setUp(self):
        self.worker = Worker('Иванов И.И.', 'Разработчик', 85000, 2020)

    def test_experience(self):
        self.assertEqual(self.worker.experience(2026), 6)

    def test_find_workers(self):
        workers = [
            self.worker,
            Worker('Петров П.П.', 'Тестировщик', 70000, 2024),
            Worker('Сидоров С.С.', 'Аналитик', 90000, 2015),
        ]
        result = find_workers_with_experience(workers, 5, 2026)
        self.assertEqual([worker.full_name for worker in result], ['Иванов И.И.', 'Сидоров С.С.'])

    def test_salary_validation(self):
        with self.assertRaises(ValueError):
            Worker('Иванов И.И.', 'Разработчик', -1, 2020)

    def test_hire_year_validation(self):
        with self.assertRaises(ValueError):
            Worker('Иванов И.И.', 'Разработчик', 85000, 1800)


if __name__ == '__main__':
    unittest.main()
