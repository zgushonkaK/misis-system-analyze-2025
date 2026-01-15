from math import log2, log, e
from typing import List, Tuple, Dict


def dfs_depth_search(
    source_vertex: int,
    current_vertex: int,
    adjacency_dict: Dict[int, List[int]],
    reachability_matrix: List[List[bool]],
) -> None:
    for neighbor in adjacency_dict[current_vertex]:
        if not reachability_matrix[source_vertex - 1][neighbor - 1]:
            reachability_matrix[source_vertex - 1][neighbor - 1] = True
            dfs_depth_search(
                source_vertex, neighbor, adjacency_dict, reachability_matrix
            )


def build_hierarchy_matrices(edges_string: str, _: str) -> Tuple[
    List[List[bool]],
    List[List[bool]],
    List[List[bool]],
    List[List[bool]],
    List[List[bool]],
]:
    edges = [
        tuple(map(int, edge_str.split(",")))
        for edge_str in edges_string.strip().split("\n")
    ]
    vertex_count = max(max(source, target) for source, target in edges)

    direct_parents = [[False] * vertex_count for _ in range(vertex_count)]
    for source, target in edges:
        direct_parents[source - 1][target - 1] = True

    direct_children = [[False] * vertex_count for _ in range(vertex_count)]
    for i in range(vertex_count):
        for j in range(vertex_count):
            direct_children[i][j] = direct_parents[j][i]

    adjacency_dict = {vertex: [] for vertex in range(1, vertex_count + 1)}
    for source, target in edges:
        adjacency_dict[source].append(target)

    reachability_matrix = [[False] * vertex_count for _ in range(vertex_count)]
    for vertex in range(1, vertex_count + 1):
        dfs_depth_search(vertex, vertex, adjacency_dict, reachability_matrix)

    indirect_parents = [[False] * vertex_count for _ in range(vertex_count)]
    for i in range(vertex_count):
        for j in range(vertex_count):
            if reachability_matrix[i][j] and not direct_parents[i][j] and i != j:
                indirect_parents[i][j] = True

    indirect_children = [[False] * vertex_count for _ in range(vertex_count)]
    for i in range(vertex_count):
        for j in range(vertex_count):
            indirect_children[i][j] = indirect_parents[j][i]

    co_parents = [[False] * vertex_count for _ in range(vertex_count)]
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
                co_parents[i - 1][j - 1] = True

    return (
        direct_parents,
        direct_children,
        indirect_parents,
        indirect_children,
        co_parents,
    )


def compute_entropy_and_complexity(
    relations_string: str, root_vertex_string: str
) -> Tuple[float, float]:
    (
        direct_parents_matrix,
        direct_children_matrix,
        indirect_parents_matrix,
        indirect_children_matrix,
        co_parents_matrix,
    ) = build_hierarchy_matrices(relations_string, root_vertex_string)

    relation_matrices = [
        direct_parents_matrix,
        direct_children_matrix,
        indirect_parents_matrix,
        indirect_children_matrix,
        co_parents_matrix,
    ]

    vertex_count = len(direct_parents_matrix)
    relation_types_count = len(relation_matrices)

    entropy_sum = 0.0
    for vertex_index in range(vertex_count):
        for relation_matrix in relation_matrices:
            connections_count = sum(
                1 for value in relation_matrix[vertex_index] if value
            )

            if connections_count > 0:
                probability = connections_count / (vertex_count - 1)
                entropy_sum += -probability * log2(probability)

    normalization_factor = 1 / (e * log(2))
    reference_entropy = normalization_factor * vertex_count * relation_types_count

    normalized_complexity = entropy_sum / reference_entropy

    return round(entropy_sum, 1), round(normalized_complexity, 1)


def main() -> None:
    edges_data = "1,2\n1,3\n3,4\n3,5"
    root_data = "1"

    entropy_value, complexity_value = compute_entropy_and_complexity(
        edges_data, root_data
    )

    print("Энтропия иерархической структуры:", entropy_value)
    print("Нормированная сложность структуры:", complexity_value)


if __name__ == "__main__":
    main()
