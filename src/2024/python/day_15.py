"""AoC 2024 - Day 15."""

from pathlib import Path

import aoc  # AoC helpers
from aoc.types import Coordinate, Direction, Grid

YEAR = 2024
DAY = 15


def do_movement(
    warehouse_map: Grid,
    location: Coordinate,
    move: Coordinate,
) -> Coordinate:
    """Switch tiles in warehouse map."""
    next_spot = location + move

    if next_spot not in warehouse_map:
        return location

    if warehouse_map[next_spot] == "#":
        return location

    if warehouse_map[next_spot] != ".":
        do_movement(warehouse_map, next_spot, move)

    if warehouse_map[next_spot] == "." and warehouse_map[location] in "@O":
        warehouse_map[location], warehouse_map[next_spot] = (
            warehouse_map[next_spot],
            warehouse_map[location],
        )
        location = next_spot

    return location


def part1(input_file: Path) -> int:
    """Solution 2024 / day 15 part 1."""
    warehouse_map_raw, movements_raw = aoc.Loader(input_file).blocks()
    warehouse_map = Grid.from_text(warehouse_map_raw)
    robot_movements = movements_raw.replace("\n", "")

    robot = warehouse_map.find("@")
    for robot_movement in robot_movements:
        move = Direction.from_label(robot_movement)
        robot = do_movement(warehouse_map, robot, move)

    box_locations = warehouse_map.find_all("O")
    score = sum(100 * y + x for x, y in box_locations)

    return score


def reformat_map(warehouse_map_raw: str) -> Grid:
    """Reformat the warehouse map."""
    reformatted_map = [
        line.replace("O", "[]").replace("#", "##").replace(".", "..").replace("@", "@.")
        for line in warehouse_map_raw.splitlines()
    ]
    return Grid(reformatted_map)


def get_move_list(
    box_id: int,
    direction: Direction,
    boxes: dict[int, tuple[Coordinate, Coordinate]],
    obstacles: set[Coordinate],
) -> list[tuple[int, tuple[Coordinate, Coordinate]]]:
    """List of boxes to move."""
    box = boxes[box_id]
    moved_box = box[0] + direction, box[1] + direction

    if moved_box[0] in obstacles or moved_box[1] in obstacles:
        return []

    boxes_in_way = [
        id
        for id, box in boxes.items()
        if (moved_box[0] in box or moved_box[1] in box) and id != box_id
    ]

    boxes_to_move = []
    for box_in_way in boxes_in_way:
        next_moved_box = get_move_list(box_in_way, direction, boxes, obstacles)

        if not next_moved_box:
            return []

        boxes_to_move.extend(next_moved_box)

    boxes_to_move.append((box_id, moved_box))

    return boxes_to_move


def part2(input_file: Path) -> int:
    """
    Solution 2024 / day 15 part 2.

    This was very painful...
    """
    warehouse_map_raw, movements_raw = aoc.Loader(input_file).blocks()
    warehouse_map = reformat_map(warehouse_map_raw)
    robot_movements = movements_raw.replace("\n", "")

    robot: Coordinate = warehouse_map.find("@")
    obstacles: set[Coordinate] = warehouse_map.find_all("#")
    boxes: dict[int, tuple[Coordinate, Coordinate]] = {
        ix: (box, box + Direction.RIGHT) for ix, box in enumerate(warehouse_map.find_all("["))
    }

    for robot_movement in robot_movements:
        direction = Direction.from_label(robot_movement)
        next_position = robot + direction

        if next_position in obstacles or next_position not in warehouse_map:
            continue

        box_in_way = next((box_id for box_id, box in boxes.items() if next_position in box), None)

        if box_in_way is not None:
            need_to_move = get_move_list(box_in_way, direction, boxes, obstacles)

            if need_to_move:
                for box_id, new_location in need_to_move:
                    boxes[box_id] = new_location
            else:
                continue

        robot = next_position

    score = sum(
        100 * min(box[0][1], box[1][1]) + min(box[0][0], box[1][0]) for box in boxes.values()
    )

    return score


# example_file_1: Path = aoc.DATA.example_files[(YEAR, DAY)][1]
example_file: Path = aoc.DATA.example_files[(YEAR, DAY)][2]
# example_file_3: Path = aoc.DATA.example_files[(YEAR, DAY)][3]
input_file: Path = aoc.DATA.input_files[(YEAR, DAY)]

ANSWER_EXAMPLE_PART_1 = 10092
ANSWER_EXAMPLE_PART_2 = 9021
ANSWER_INPUT_PART_1 = 1475249
ANSWER_INPUT_PART_2 = 1509724


if __name__ == "__main__":
    raise SystemExit(aoc.tools.runner.main([__file__]))
