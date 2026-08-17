import math
import matplotlib.pyplot as plt
from itertools import permutations

INF = float('inf')


# ---------------------------------------------------------
# TSP using Brute Force
# ---------------------------------------------------------
def tsp_brute_force(cost, n):
    """Find optimal TSP tour using brute force."""

    cities = list(range(1, n))

    best_cost = INF
    best_path = None

    for perm in permutations(cities):

        path = [0] + list(perm) + [0]

        total_cost = 0

        for i in range(n):
            total_cost += cost[path[i]][path[i + 1]]

        if total_cost < best_cost:
            best_cost = total_cost
            best_path = path

    return best_path, best_cost


# ---------------------------------------------------------
# 5-City Cost Matrix
# ---------------------------------------------------------
cost = [
    [INF, 10, 8, 9, 7],
    [10, INF, 10, 5, 6],
    [8, 10, INF, 8, 9],
    [9, 5, 8, INF, 6],
    [7, 6, 9, 6, INF]
]

cities = ['A', 'B', 'C', 'D', 'E']

n = len(cost)


# ---------------------------------------------------------
# Find Optimal Tour
# ---------------------------------------------------------
best_path, best_cost = tsp_brute_force(cost, n)


# ---------------------------------------------------------
# Display Cost Matrix
# ---------------------------------------------------------
print("5-City TSP - Cost Matrix")
print("-" * 40)

print(f"{'':>5}", end="")

for city in cities:
    print(f"{city:>7}", end="")

print()

for i, row in enumerate(cost):

    print(f"{cities[i]:>5}", end="")

    for value in row:

        if value == INF:
            print(f"{'INF':>7}", end="")
        else:
            print(f"{value:>7}", end="")

    print()


# ---------------------------------------------------------
# Display Optimal Tour
# ---------------------------------------------------------
tour = " -> ".join(cities[i] for i in best_path)

print("\nOptimal Tour:")
print(tour)

print("\nMinimum Cost:")
print(best_cost)


# ---------------------------------------------------------
# Path Verification
# ---------------------------------------------------------
print("\nPath Verification:")
print("-" * 40)

for i in range(n):

    u = best_path[i]
    v = best_path[i + 1]

    print(
        f"{cities[u]} -> {cities[v]} : "
        f"cost = {cost[u][v]}"
    )


# ---------------------------------------------------------
# GRAPH 1: Complete TSP Graph
# ---------------------------------------------------------

# Coordinates for displaying cities
positions = {
    0: (0, 2),
    1: (2, 4),
    2: (4, 2),
    3: (3, 0),
    4: (1, 0)
}

plt.figure(figsize=(9, 7))

# Draw all connections
for i in range(n):

    for j in range(i + 1, n):

        if cost[i][j] != INF:

            x1, y1 = positions[i]
            x2, y2 = positions[j]

            plt.plot(
                [x1, x2],
                [y1, y2],
                linestyle="--",
                linewidth=1
            )

            # Edge cost
            mx = (x1 + x2) / 2
            my = (y1 + y2) / 2

            plt.text(
                mx,
                my,
                str(cost[i][j]),
                fontsize=10
            )


# Draw cities
for i, city in enumerate(cities):

    x, y = positions[i]

    plt.scatter(
        x,
        y,
        s=700,
        zorder=5
    )

    plt.text(
        x,
        y,
        city,
        ha="center",
        va="center",
        fontsize=12,
        fontweight="bold"
    )


plt.title("5-City Traveling Salesman Problem")
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")

plt.axis("off")
plt.tight_layout()
plt.show()


# ---------------------------------------------------------
# GRAPH 2: Optimal TSP Tour
# ---------------------------------------------------------

plt.figure(figsize=(9, 7))

# Draw optimal path
for i in range(n):

    u = best_path[i]
    v = best_path[i + 1]

    x1, y1 = positions[u]
    x2, y2 = positions[v]

    plt.plot(
        [x1, x2],
        [y1, y2],
        linewidth=3,
        marker="o"
    )

    # Display edge cost
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2

    plt.text(
        mx,
        my,
        str(cost[u][v]),
        fontsize=11,
        fontweight="bold"
    )


# Draw city nodes
for i, city in enumerate(cities):

    x, y = positions[i]

    plt.scatter(
        x,
        y,
        s=800,
        zorder=5
    )

    plt.text(
        x,
        y,
        city,
        ha="center",
        va="center",
        fontsize=12,
        fontweight="bold"
    )


plt.title(
    f"Optimal TSP Tour\n"
    f"{tour} | Minimum Cost = {best_cost}"
)

plt.axis("off")
plt.tight_layout()
plt.show()


# ---------------------------------------------------------
# GRAPH 3: Cost of Each Edge in Optimal Tour
# ---------------------------------------------------------

edge_names = []
edge_costs = []

for i in range(n):

    u = best_path[i]
    v = best_path[i + 1]

    edge_names.append(
        f"{cities[u]}-{cities[v]}"
    )

    edge_costs.append(
        cost[u][v]
    )


plt.figure(figsize=(9, 5))

bars = plt.bar(
    edge_names,
    edge_costs
)

plt.xlabel("Tour Edges")
plt.ylabel("Travel Cost")
plt.title("Cost of Each Edge in the Optimal Tour")

for bar, value in zip(bars, edge_costs):

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value,
        str(value),
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.show()