def average_entry(fills: list[tuple[int, float]]) -> float | None:
    if not fills:
        return None
    total_quantity = 0
    total_cost = 0.0
    for quantity, price in fills:
        total_quantity += quantity
        total_cost += quantity * price
    return total_cost / total_quantity


print(average_entry([(100, 10.0), (300, 12.0)]))
print(average_entry([]))
