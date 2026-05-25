def insertion_sort(array, draw):

    steps = 0

    for i in range(1, len(array)):

        key = array[i]
        j = i - 1

        while j >= 0 and array[j] > key:

            steps += 1

            draw(
                array,
                comparing=[j, j + 1],
                sorted_indices=list(range(i)),
                title="Сортировка вставками",
                step_count=steps
            )

            array[j + 1] = array[j]

            draw(
                array,
                comparing=[j, j + 1],
                sorted_indices=list(range(i)),
                title="Сортировка вставками",
                step_count=steps
            )

            j -= 1

        array[j + 1] = key

    draw(
        array,
        sorted_indices=list(range(len(array))),
        title="Сортировка вставками завершена",
        step_count=steps
    )

    return steps
