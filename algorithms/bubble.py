def bubble_sort(array, draw):

    n = len(array)
    steps = 0

    sorted_indices = []

    for i in range(n):

        swapped = False

        for j in range(0, n - i - 1):

            steps += 1

            draw(
                array,
                comparing=[j, j + 1],
                sorted_indices=sorted_indices,
                title="Сортировка пузырьком",
                step_count=steps
            )

            if array[j] > array[j + 1]:

                array[j], array[j + 1] = array[j + 1], array[j]

                swapped = True

                draw(
                    array,
                    comparing=[j, j + 1],
                    sorted_indices=sorted_indices,
                    title="Сортировка пузырьком",
                    step_count=steps
                )

        sorted_indices.append(n - i - 1)

        if not swapped:
            break

    draw(
        array,
        sorted_indices=list(range(n)),
        title="Сортировка пузырьком завершена",
        step_count=steps
    )

    return steps
