import unittest

from env.bin.bubble_sort import bubble_sort
from env.bin.selection_sort import selection_sort
from env.bin.insertion_sort import insertion_sort
from env.bin.merge_sort import merge_sort
from env.bin.quick_sort import quick_sort


class TestSortingAlgorithms(unittest.TestCase):


    def setUp(self):

        # arreglo desordenado base
        self.arr = [5, 2, 9, 1, 5, 6]

        # resultado esperado
        self.sorted_arr = sorted(self.arr)


    # Bubble
    def test_bubble_sort(self):

        result = bubble_sort(self.arr.copy())

        self.assertEqual(result, self.sorted_arr)


    # Selection
    def test_selection_sort(self):

        result = selection_sort(self.arr.copy())

        self.assertEqual(result, self.sorted_arr)


    # Insertion
    def test_insertion_sort(self):

        result = insertion_sort(self.arr.copy())

        self.assertEqual(result, self.sorted_arr)


    # Merge
    def test_merge_sort(self):

        result = merge_sort(self.arr.copy())

        self.assertEqual(result, self.sorted_arr)


    # Quick
    def test_quick_sort(self):

        result = quick_sort(self.arr.copy())

        self.assertEqual(result, self.sorted_arr)


    # Test arreglo vacío
    def test_empty(self):

        arr = []

        self.assertEqual(bubble_sort(arr.copy()), [])

        self.assertEqual(selection_sort(arr.copy()), [])

        self.assertEqual(insertion_sort(arr.copy()), [])

        self.assertEqual(merge_sort(arr.copy()), [])

        self.assertEqual(quick_sort(arr.copy()), [])


    # Test un elemento
    def test_single(self):

        arr = [10]

        self.assertEqual(bubble_sort(arr.copy()), [10])

        self.assertEqual(selection_sort(arr.copy()), [10])

        self.assertEqual(insertion_sort(arr.copy()), [10])

        self.assertEqual(merge_sort(arr.copy()), [10])

        self.assertEqual(quick_sort(arr.copy()), [10])


    # Test números negativos
    def test_negative(self):

        arr = [3, -1, -7, 4, 2]

        expected = sorted(arr)

        self.assertEqual(bubble_sort(arr.copy()), expected)

        self.assertEqual(selection_sort(arr.copy()), expected)

        self.assertEqual(insertion_sort(arr.copy()), expected)

        self.assertEqual(merge_sort(arr.copy()), expected)

        self.assertEqual(quick_sort(arr.copy()), expected)



if __name__ == '__main__':

    unittest.main()