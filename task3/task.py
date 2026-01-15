import json
from typing import List, Dict, Any


def build_preference_matrix(
    ranking_groups: List[Any], all_items: List[str]
) -> List[List[int]]:
    items_count = len(all_items)
    item_to_index = {item: idx for idx, item in enumerate(all_items)}
    preference_matrix = [[0] * items_count for _ in range(items_count)]

    for group_index, current_group in enumerate(ranking_groups):
        if not isinstance(current_group, list):
            current_group = [current_group]

        for current_item in current_group:
            current_item_idx = item_to_index[current_item]

            for other_item in all_items:
                other_item_idx = item_to_index[other_item]
                preference_matrix[current_item_idx][other_item_idx] = 1

            for previous_group in ranking_groups[:group_index]:
                if not isinstance(previous_group, list):
                    previous_group = [previous_group]

                for previous_item in previous_group:
                    previous_item_idx = item_to_index[previous_item]
                    preference_matrix[current_item_idx][previous_item_idx] = 0
                    preference_matrix[previous_item_idx][current_item_idx] = 1

    return preference_matrix


def find_preference_contradictions(
    matrix_a: List[List[int]], matrix_b: List[List[int]], items_list: List[str]
) -> List[List[str]]:
    items_count = len(items_list)
    contradictions = []

    for i in range(items_count):
        for j in range(i + 1, items_count):
            if (
                matrix_a[i][j] == 1
                and matrix_a[j][i] == 0
                and matrix_b[i][j] == 0
                and matrix_b[j][i] == 1
            ):
                contradictions.append([items_list[i], items_list[j]])

            elif (
                matrix_a[i][j] == 0
                and matrix_a[j][i] == 1
                and matrix_b[i][j] == 1
                and matrix_b[j][i] == 0
            ):
                contradictions.append([items_list[j], items_list[i]])

    return contradictions


def flatten_ranking_groups(ranking_groups: List[Any]) -> List[str]:
    flat_list = []
    for group in ranking_groups:
        if isinstance(group, list):
            flat_list.extend(group)
        else:
            flat_list.append(group)
    return flat_list


def compare_rankings(json_ranking_a: str, json_ranking_b: str) -> str:
    ranking_a = json.loads(json_ranking_a)
    ranking_b = json.loads(json_ranking_b)

    all_items_a = flatten_ranking_groups(ranking_a)
    all_items_b = flatten_ranking_groups(ranking_b)
    unique_items = sorted(set(all_items_a) | set(all_items_b))

    preference_matrix_a = build_preference_matrix(ranking_a, unique_items)
    preference_matrix_b = build_preference_matrix(ranking_b, unique_items)

    contradictions = find_preference_contradictions(
        preference_matrix_a, preference_matrix_b, unique_items
    )

    return json.dumps(contradictions, ensure_ascii=False)


def main() -> None:
    ranking_a = json.dumps([1, [2, 3], 4, [5, 6, 7], 8, 9, 10])
    ranking_b = json.dumps([[1, 2], [3, 4, 5], 6, 7, 9, [8, 10]])

    contradictions_json = compare_rankings(ranking_a, ranking_b)
    print("Противоречия между ранжированиями:")
    print(contradictions_json)


if __name__ == "__main__":
    main()
