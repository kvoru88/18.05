import matplotlib.pyplot as plt


plt.ion()


def draw(array,
         comparing=[],
         sorted_indices=[],
         title="",
         step_count=0):

    plt.clf()

    colors = []

    for i in range(len(array)):

        if i in sorted_indices:
            colors.append("green")

        elif i in comparing:
            colors.append("red")

        else:
            colors.append("blue")

    bars = plt.bar(range(len(array)), array, color=colors)

    if len(array) <= 30:
        for bar, value in zip(bars, array):
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                value + 1,
                str(value),
                ha='center',
                fontsize=8
            )

    plt.title(f"{title} | Шагов: {step_count}")

    plt.xlabel("Индекс")
    plt.ylabel("Значение")

    plt.pause(0.05)


def show_statistics(results):

    plt.ioff()

    names = list(results.keys())
    values = list(results.values())

    plt.figure(figsize=(8, 5))
    plt.bar(names, values)

    plt.title("Сравнение алгоритмов")
    plt.xlabel("Алгоритм")
    plt.ylabel("Количество сравнений")

    plt.show()
