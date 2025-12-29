from __future__ import annotations
from typing import List, Any
import sys


class Point2D:
    x: float
    y: float
    color: str

    def __init__(self, x: float | str, y: float | str, color: str) -> None:
        self.x = float(x)
        self.y = float(y)
        self.color = color.strip('"')

    def __str__(self) -> str:
        return f"Point2D(x={self.x}, y={self.y}, color='{self.color}')"


class Triangle:
    p1: Point2D
    p2: Point2D
    p3: Point2D

    def __init__(self, x1: float | str, y1: float | str,
                 x2: float | str, y2: float | str,
                 x3: float | str, y3: float | str, color: str) -> None:
        self.p1 = Point2D(x1, y1, color)
        self.p2 = Point2D(x2, y2, color)
        self.p3 = Point2D(x3, y3, color)

    def __str__(self) -> str:
        return (f"Triangle(x1={self.p1.x}, y1={self.p1.y}, "
                f"x2={self.p2.x}, y2={self.p2.y}, "
                f"x3={self.p3.x}, y3={self.p3.y}, color='{self.p1.color}')")


class TriangleWithArea(Triangle):
    area: float

    def __init__(self, x1: float | str, y1: float | str,
                 x2: float | str, y2: float | str,
                 x3: float | str, y3: float | str,
                 color: str, area: float | str) -> None:
        super().__init__(x1, y1, x2, y2, x3, y3, color)
        self.area = float(area)

    def __str__(self) -> str:
        return (f"TriangleWithArea(x1={self.p1.x}, y1={self.p1.y}, "
                f"x2={self.p2.x}, y2={self.p2.y}, "
                f"x3={self.p3.x}, y3={self.p3.y}, "
                f"color='{self.p1.color}', area={self.area})")


class LineWithLength:
    p1: Point2D
    p2: Point2D
    length: float

    def __init__(self, x1: float | str, y1: float | str,
                 x2: float | str, y2: float | str,
                 color: str, length: float | str) -> None:
        self.p1 = Point2D(x1, y1, color)
        self.p2 = Point2D(x2, y2, color)
        self.length = float(length)

    def __str__(self) -> str:
        return (f"LineWithLength(x1={self.p1.x}, y1={self.p1.y}, "
                f"x2={self.p2.x}, y2={self.p2.y}, "
                f"color='{self.p1.color}', length={self.length})")


def parse_line(line: str) -> Any:
    parts: List[str] = line.split()
    if not parts:
        raise ValueError("Пустая строка или только пробелы")

    obj_type: str = parts[0]
    if obj_type == "Point2D":
        if len(parts) != 4:
            raise ValueError(f"Неверное количество аргументов для отрезок: {len(parts)}")
        return Point2D(parts[1], parts[2], parts[3])

    elif obj_type == "Triangle":
        if len(parts) != 8:
            raise ValueError(f"Неверное количество аргументов для треугольник: {len(parts)}")
        return Triangle(parts[1], parts[2], parts[3], parts[4],
                        parts[5], parts[6], parts[7])

    elif obj_type == "TriangleWithArea":
        if len(parts) != 9:
            raise ValueError(f"Неверное количество аргументов для полного треугольника: {len(parts)}")
        return TriangleWithArea(parts[1], parts[2], parts[3], parts[4],
                                parts[5], parts[6], parts[7], parts[8])

    elif obj_type == "LineWithLength":
        if len(parts) != 7:
            raise ValueError(f"Неверное количество аргументов для линии: {len(parts)}")
        return LineWithLength(parts[1], parts[2], parts[3], parts[4],
                              parts[5], parts[6])

    else:
        raise ValueError(f"Неизвестный тип объекта: {obj_type}")


def parse_many_objects(text: str) -> List[Any]:
    if not text:
        raise ValueError("Передан пустой текст")

    objects: List[Any] = []
    raw_lines: List[str] = text.replace(';', '\n').split('\n')
    for raw_line in raw_lines:
        line: str = raw_line.strip()
        if line:
            obj = parse_line(line)
            objects.append(obj)

    if not objects:
        raise ValueError("Нет валидных объектов для парсинга")
    return objects


def read_file(filename: str) -> List[Any]:
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content: str = file.read()
            return parse_many_objects(content)
    except FileNotFoundError:
        print(f"Файл {filename} не найден")
        return []
    except ValueError as e:
        print(f"Ошибка парсинга файла: {e}")
        return []
    except Exception as e:
        print(f"Неожиданная ошибка при чтении файла: {e}")
        return []


if __name__ == "__main__":
    print("Введите строки с объектами:")
    input_text: str = ""
    while True:
        try:
            line: str = input()
            if line == "":
                break
            input_text += line + "\n"
        except EOFError:
            break

    if input_text.strip():
        try:
            objects: List[Any] = parse_many_objects(input_text)
            for obj in objects:
                print(obj)
        except ValueError as e:
            print(f"Ошибка парсинга ввода: {e}")

    print("\nОбъекты из файла input.txt:")
    objects_from_file: List[Any] = read_file('input.txt')
    for obj in objects_from_file:
        print(obj)
