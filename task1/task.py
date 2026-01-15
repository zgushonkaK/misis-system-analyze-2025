from typing import List, Tuple, Dict


def dfs_depth_search(
    start_vertex: int,
    current_vertex: int,
    adjacency_dict: Dict[int, List[int]],
    reachability_matrix: List[List[bool]],
) -> None:
    for neighbor in adjacency_dict[current_vertex]:
        if not reachability_matrix[start_vertex - 1][neighbor - 1]:
            reachability_matrix[start_vertex - 1][neighbor - 1] = True
            dfs_depth_search(
                start_vertex, neighbor, adjacency_dict, reachability_matrix
            )


def main(s: str, e: str) -> Tuple[float, float]:
    edges = [tuple(map(int, edge_str.split(","))) for edge_str in s.strip().split("\n")]

    vertex_count = max(max(source, target) for source, target in edges)

    direct_parent = [[False] * vertex_count for _ in range(vertex_count)]
    for source, target in edges:
        direct_parent[source - 1][target - 1] = True

    direct_child = [[False] * vertex_count for _ in range(vertex_count)]
    for i in range(vertex_count):
        for j in range(vertex_count):
            direct_child[i][j] = direct_parent[j][i]

    adjacency_dict = {vertex: [] for vertex in range(1, vertex_count + 1)}
    for source, target in edges:
        adjacency_dict[source].append(target)

    reachability_matrix = [[False] * vertex_count for _ in range(vertex_count)]
    for vertex in range(1, vertex_count + 1):
        dfs_depth_search(vertex, vertex, adjacency_dict, reachability_matrix)

    indirect_parent = [[False] * vertex_count for _ in range(vertex_count)]
    for i in range(vertex_count):
        for j in range(vertex_count):
            if reachability_matrix[i][j] and not direct_parent[i][j] and i != j:
                indirect_parent[i][j] = True

    indirect_child = [[False] * vertex_count for _ in range(vertex_count)]
    for i in range(vertex_count):
        for j in range(vertex_count):
            indirect_child[i][j] = indirect_parent[j][i]

    co_parent = [[False] * vertex_count for _ in range(vertex_count)]
    parent_dict = {}
    for source, target in edges:
        parent_dict[target] = source

    for i in range(1, vertex_count + 1):
        for j in range(1, vertex_count + 1):
            if (
                i != j
                and i in parent_dict
                and j in parent_dict
                and parent_dict[i] == parent_dict[j]
            ):
                co_parent[i - 1][j - 1] = True

    print("Непосредственное управление:")
    for row in direct_parent:
        print(" ".join("1" if x else "0" for x in row))
    print()

    print("Непосредственное подчинение:")
    for row in direct_child:
        print(" ".join("1" if x else "0" for x in row))
    print()

    print("Опосредованное управление:")
    for row in indirect_parent:
        print(" ".join("1" if x else "0" for x in row))
    print()

    print("Опосредованное подчинение:")
    for row in indirect_child:
        print(" ".join("1" if x else "0" for x in row))
    print()

    print("Соподчинение на одном уровне:")
    for row in co_parent:
        print(" ".join("1" if x else "0" for x in row))
    print()

    return 0.0, 0.0


def demo() -> None:
    edges_input = "1,2\n1,3\n3,4\n3,5"
    unused_param = "1"

    result = main(edges_input, unused_param)
    print(f"Возвращаемые значения: {result}")


if __name__ == "__main__":
    demo()
