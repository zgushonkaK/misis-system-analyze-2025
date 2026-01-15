import json
import numpy as np
from typing import List, Dict, Any, Set, Union


def build_preference_matrix(
    ranking_groups: List[Union[List[Any], Any]], all_items: List[Any]
) -> np.ndarray:
    items_count = len(all_items)
    item_to_index = {item: idx for idx, item in enumerate(all_items)}
    preference_matrix = np.zeros((items_count, items_count), dtype=int)

    for group_idx, current_group in enumerate(ranking_groups):
        if not isinstance(current_group, list):
            current_group = [current_group]

        for current_item in current_group:
            current_idx = item_to_index[current_item]

            for other_item in all_items:
                other_idx = item_to_index[other_item]
                preference_matrix[current_idx][other_idx] = 1

            for previous_group in ranking_groups[:group_idx]:
                if not isinstance(previous_group, list):
                    previous_group = [previous_group]

                for previous_item in previous_group:
                    previous_idx = item_to_index[previous_item]
                    preference_matrix[current_idx][previous_idx] = 0
                    preference_matrix[previous_idx][current_idx] = 1

    return preference_matrix


def find_contradictory_pairs(
    matrix_a: np.ndarray, matrix_b: np.ndarray, items_list: List[Any]
) -> List[List[Any]]:
    items_count = len(items_list)
    contradictory_pairs = []

    for i in range(items_count):
        for j in range(i + 1, items_count):
            if (
                matrix_a[i][j] == 1
                and matrix_a[j][i] == 0
                and matrix_b[i][j] == 0
                and matrix_b[j][i] == 1
            ):
                contradictory_pairs.append([items_list[i], items_list[j]])

            elif (
                matrix_a[i][j] == 0
                and matrix_a[j][i] == 1
                and matrix_b[i][j] == 1
                and matrix_b[j][i] == 0
            ):
                contradictory_pairs.append([items_list[j], items_list[i]])

    return contradictory_pairs


def flatten_ranking_structure(ranking_groups: List[Union[List[Any], Any]]) -> List[Any]:
    flattened_list = []
    for group in ranking_groups:
        if isinstance(group, list):
            flattened_list.extend(group)
        else:
            flattened_list.append(group)
    return flattened_list


def build_consensus_ranking(
    all_items: List[Any], contradictory_pairs: List[List[Any]]
) -> List[Union[List[Any], Any]]:
    contradiction_map: Dict[Any, List[Any]] = {}
    for item_a, item_b in contradictory_pairs:
        contradiction_map.setdefault(item_a, []).append(item_b)

    final_ranking = []
    processed_items: Set[Any] = set()

    for item in all_items:
        if item in processed_items:
            continue

        if item in contradiction_map:
            related_items = [item] + [
                other_item
                for other_item in contradiction_map[item]
                if other_item not in processed_items
            ]
            processed_items.update(related_items)

            if len(related_items) > 1:
                final_ranking.append(related_items)
            else:
                final_ranking.append(item)
        else:
            final_ranking.append(item)
            processed_items.add(item)

    return final_ranking


def reconcile_rankings(json_ranking_a: str, json_ranking_b: str) -> str:
    ranking_a = json.loads(json_ranking_a)
    ranking_b = json.loads(json_ranking_b)

    items_a = flatten_ranking_structure(ranking_a)
    items_b = flatten_ranking_structure(ranking_b)
    unique_items = sorted(set(items_a) | set(items_b))

    preference_matrix_a = build_preference_matrix(ranking_a, unique_items)
    preference_matrix_b = build_preference_matrix(ranking_b, unique_items)

    contradictory_pairs = find_contradictory_pairs(
        preference_matrix_a, preference_matrix_b, unique_items
    )

    consensus_ranking = build_consensus_ranking(unique_items, contradictory_pairs)

    return json.dumps(consensus_ranking, ensure_ascii=False)


def main() -> None:
    ranking_a_json = json.dumps([1, [2, 3], 4, [5, 6, 7], 8, 9, 10])
    ranking_b_json = json.dumps([[1, 2], [3, 4, 5], 6, 7, 9, [8, 10]])

    reconciled_ranking = reconcile_rankings(ranking_a_json, ranking_b_json)

    print("Согласованное ранжирование:")
    print(reconciled_ranking)


if __name__ == "__main__":
    main()
