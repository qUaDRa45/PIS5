import unittest
from main import Point2D, Triangle, TriangleWithArea, LineWithLength, parse_many_objects


class TestParsing(unittest.TestCase):
    def test_point2d_valid(self):
        objs = parse_many_objects('Point2D 1.0 2.0 "red"')
        self.assertEqual(len(objs), 1)
        self.assertIsInstance(objs[0], Point2D)
        self.assertEqual(objs[0].x, 1.0)
        self.assertEqual(objs[0].y, 2.0)
        self.assertEqual(objs[0].color, "red")

    def test_triangle_valid(self):
        objs = parse_many_objects('Triangle 0.0 0.0 1.0 1.0 2.0 2.0 "blue"')
        self.assertEqual(len(objs), 1)
        self.assertIsInstance(objs[0], Triangle)

    def test_triangle_with_area_valid(self):
        objs = parse_many_objects('TriangleWithArea 0.0 0.0 3.0 0.0 0.0 4.0 "green" 6.0')
        self.assertEqual(len(objs), 1)
        self.assertIsInstance(objs[0], TriangleWithArea)
        self.assertEqual(objs[0].area, 6.0)

    def test_line_with_length_valid(self):
        objs = parse_many_objects('LineWithLength 0.0 0.0 3.0 4.0 "red" 5.0')
        self.assertEqual(len(objs), 1)
        self.assertIsInstance(objs[0], LineWithLength)
        self.assertEqual(objs[0].length, 5.0)

    def test_multiple_objects_semicolon(self):
        text = 'Point2D 1.0 1.0 "red"; Triangle 0.0 0.0 1.0 0.0 0.0 1.0 "blue"'
        objs = parse_many_objects(text)
        self.assertEqual(len(objs), 2)

    def test_multiple_objects_newlines(self):
        text = 'Point2D 10.0 20.0 "blue"\nLineWithLength 0.0 0.0 5.0 0.0 "green" 5.0'
        objs = parse_many_objects(text)
        self.assertEqual(len(objs), 2)

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            parse_many_objects('Circle 1.0 2.0')

    def test_invalid_args_count_point(self):
        with self.assertRaises(ValueError):
            parse_many_objects('Point2D 1.0 2.0')

    def test_invalid_args_count_triangle(self):
        with self.assertRaises(ValueError):
            parse_many_objects('Triangle 0.0 0.0 1.0 1.0')

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            parse_many_objects('')

    def test_only_spaces_and_newlines(self):
        with self.assertRaises(ValueError):
            parse_many_objects('   \n   \t\n')

    def test_negative_coordinates(self):
        objs = parse_many_objects('Point2D -3.5 4.2 "green"')
        self.assertEqual(objs[0].x, -3.5)
        self.assertEqual(objs[0].y, 4.2)

    def test_extra_spaces(self):
        objs = parse_many_objects('Point2D   1.0    2.0   "blue"  ')
        self.assertEqual(len(objs), 1)
        self.assertEqual(objs[0].color, "blue")

    def test_different_colors(self):
        colors = ["red", "green", "blue"]
        for color in colors:
            with self.subTest(color=color):
                objs = parse_many_objects(f'Point2D 0.0 0.0 "{color}"')
                self.assertEqual(objs[0].color, color)


if __name__ == '__main__':
    unittest.main(verbosity=2)
