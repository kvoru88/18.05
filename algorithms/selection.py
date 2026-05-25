def selection_sort(array, draw):

    n = len(array)
    steps = 0

    sorted_indices = []

    for i in range(n):

        min_index = i

        for j in range(i + 1, n):

            steps += 1

            draw(
                array,
                comparing=[min_index, j],
                sorted_indices=sorted_indices,
                title="Сортировка выбором",
                step_count=steps
            )

            if array[j] < array[min_index]:
                min_index = j

        array[i], array[min_index] = array[min_index], array[i]

        draw(
            array,
            comparing=[i, min_index],
            sorted_indices=sorted_indices,
            title="Сортировка выбором",
            step_count=steps
        )

        sorted_indices.append(i)

    draw(
        array,
        sorted_indices=list(range(n)),
        title="Сортировка выбором завершена",
        step_count=steps
    )

    return steps
