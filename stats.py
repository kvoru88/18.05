def print_stats(results, n):

    print("\n" + "=" * 45)
    print(f"Сравнение алгоритмов (N = {n})")
    print("=" * 45)

    print(f"{'Алгоритм':20} {'Шагов'}")
    print("-" * 45)

    for name, steps in results.items():
        print(f"{name:20} {steps}")

    print("=" * 45)

    winner = min(results, key=results.get)

    print(f"Победитель по шагам: {winner}")

    print("=" * 45)
