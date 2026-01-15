import csv
import sys


def build_adjacency_matrix(edges_data, is_directed=False):
    edges = []
    vertices = set()

    for edge_str in edges_data:
        source_str, target_str = edge_str.strip().split(",")
        source, target = int(source_str), int(target_str)
        edges.append((source, target))
        vertices.add(source)
        vertices.add(target)

    vertex_count = max(vertices)
    adjacency_matrix = [[0] * vertex_count for _ in range(vertex_count)]

    for source, target in edges:
        adjacency_matrix[source - 1][target - 1] = 1
        if not is_directed:
            adjacency_matrix[target - 1][source - 1] = 1

    return adjacency_matrix


def main():
    if len(sys.argv) < 2:
        print("Использование: python adjacency_matrix.py <файл.csv>")
        return

    input_filename = sys.argv[1]

    try:
        with open(input_filename, newline="", encoding="utf-8") as csv_file:
            csv_reader = csv.reader(csv_file)
            edges_list = [",".join(row) for row in csv_reader]

        adjacency_matrix = build_adjacency_matrix(edges_list, is_directed=False)

        for row in adjacency_matrix:
            print(row)

    except FileNotFoundError:
        print(f"Ошибка: файл '{input_filename}' не найден")
    except Exception as e:
        print(f"Ошибка при обработке файла: {e}")


if __name__ == "__main__":
    main()
