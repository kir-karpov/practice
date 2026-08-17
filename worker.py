from datetime import date


class Worker:
    def __init__(self, full_name='', position='', salary=0.0, hire_year=0):
        self.full_name = full_name
        self.position = position
        self.salary = salary
        self.hire_year = hire_year

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        if not isinstance(value, str):
            raise TypeError('ФИО должно быть строкой.')
        self._full_name = value.strip()

    @property
    def position(self):
        return self._position

    @position.setter
    def position(self, value):
        if not isinstance(value, str):
            raise TypeError('Должность должна быть строкой.')
        self._position = value.strip()

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        value = float(value)
        if value < 0:
            raise ValueError('Заработная плата не может быть отрицательной.')
        self._salary = value

    @property
    def hire_year(self):
        return self._hire_year

    @hire_year.setter
    def hire_year(self, value):
        value = int(value)
        current_year = date.today().year
        if value < 1900 or value > current_year:
            raise ValueError(f'Год поступления должен быть в диапазоне 1900–{current_year}.')
        self._hire_year = value

    def experience(self, current_year=None):
        year = current_year or date.today().year
        return year - self.hire_year

    def update(self, full_name=None, position=None, salary=None, hire_year=None):
        if full_name is not None:
            self.full_name = full_name
        if position is not None:
            self.position = position
        if salary is not None:
            self.salary = salary
        if hire_year is not None:
            self.hire_year = hire_year

    def to_dict(self):
        return {
            'ФИО': self.full_name,
            'Должность': self.position,
            'Заработная плата': self.salary,
            'Год поступления': self.hire_year,
        }

    def __str__(self):
        return (f'{self.full_name}; должность: {self.position}; '
                f'зарплата: {self.salary:.2f} руб.; год поступления: {self.hire_year}')

    def __del__(self):
        pass
