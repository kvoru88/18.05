import random
import copy

from visualizer import draw, show_statistics
from algorithms.bubble import bubble_sort
from algorithms.selection import selection_sort
from algorithms.insertion import insertion_sort
from stats import print_stats


def input_n():
    while True:
        value = input("Введите количество элементов (2-100): ")

        try:
            n = int(value)

            if n < 2 or n > 100:
                print("Ошибка: число должно быть от 2 до 100.")
                continue

            return n

        except ValueError:
            print("Ошибка: нужно ввести целое число.")


def input_algorithm():
    print("\nВыберите алгоритм:")
    print("1 - Пузырёк")
    print("2 - Выбор")
    print("3 - Вставки")
    print("4 - Все алгоритмы")

    while True:
        choice = input("Ваш выбор: ")

        if choice in ["1", "2", "3", "4"]:
            return choice

        print("Ошибка: выберите число от 1 до 4.")


def main():
    n = input_n()
    choice = input_algorithm()

    original_array = [random.randint(1, 100) for _ in range(n)]

    print("\nИсходный массив:")
    print(original_array)

    results = {}

    if choice == "1":
        arr = copy.deepcopy(original_array)
        steps = bubble_sort(arr, draw)
        results["Пузырёк"] = steps

    elif choice == "2":
        arr = copy.deepcopy(original_array)
        steps = selection_sort(arr, draw)
        results["Выбор"] = steps

    elif choice == "3":
        arr = copy.deepcopy(original_array)
        steps = insertion_sort(arr, draw)
        results["Вставки"] = steps

    elif choice == "4":

        arr1 = copy.deepcopy(original_array)
        steps1 = bubble_sort(arr1, draw)
        results["Пузырёк"] = steps1

        arr2 = copy.deepcopy(original_array)
        steps2 = selection_sort(arr2, draw)
        results["Выбор"] = steps2

        arr3 = copy.deepcopy(original_array)
        steps3 = insertion_sort(arr3, draw)
        results["Вставки"] = steps3

    print_stats(results, n)

    if len(results) > 1:
        show_statistics(results)


if __name__ == "__main__":
    main()
