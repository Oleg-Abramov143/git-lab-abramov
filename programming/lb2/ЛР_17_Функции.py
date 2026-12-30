#1
def kinetic_energy(mass: float, velocity: float, system: str = 'SI') -> float:
    """Вычисляет кинетическую энергию тела в системах SI (Дж) или CGS (эрг)."""
    energy = 0.5 * mass * (velocity ** 2)
    return energy if system.upper() == 'SI' else energy * 1e7

#2
def filter_intervals(numbers: list, *intervals: tuple) -> list:
    """Возвращает числа из списка, входящие в переданные интервалы (min, max)."""
    result = []
    for num in numbers:
        for low, high in intervals:
            if low <= num <= high:
                result.append(num)
                break
    return result

#3
def get_columns(matrix: list) -> list:
    """Транспонирует матрицу и возвращает список её столбцов."""
    return [list(col) for col in zip(*matrix)]
