import pytest
from lib import fibonacci, bubble_sort, eratosthenes


class TestFibonacci:
    # Классы эквивалентности и граничные значения для корректных данных
    # Граничные значения: -1, 0, 1, 2
    def test_fibonacci_negative(self):
        with pytest.raises(ValueError):
            fibonacci(-1)
    
    def test_fibonacci_zero(self):
        assert fibonacci(0) == 0
    
    def test_fibonacci_one(self):
        assert fibonacci(1) == 1
    
    def test_fibonacci_two(self):
        assert fibonacci(2) == [0, 1]
    
    def test_fibonacci_five(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]
    
    def test_fibonacci_ten(self):
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        assert fibonacci(10) == expected
    
    # Тесты на некорректные входные данные
    def test_fibonacci_float(self):
        with pytest.raises(TypeError):
            fibonacci(5.5)
    
    def test_fibonacci_string(self):
        with pytest.raises(TypeError):
            fibonacci("5")
    
    def test_fibonacci_none(self):
        with pytest.raises(TypeError):
            fibonacci(None)


class TestBubbleSort:
    # Классы эквивалентности для корректных данных
    # Граничные значения: пустой список, 1элемент, 
    def test_bubble_sort_empty(self):
        assert bubble_sort([]) == []
    
    def test_bubble_sort_single(self):
        assert bubble_sort([5]) == [5]
    
    def test_bubble_sort_sorted(self):
        assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    
    def test_bubble_sort_duplicates(self):
        assert bubble_sort([5, 2, 8, 2, 5]) == [2, 2, 5, 5, 8]

    def test_bubble_sort_mixed(self):
        assert bubble_sort([3, -1, 0, -5, 7]) == [-5, -1, 0, 3, 7]
    
    def test_bubble_sort_float(self):
        assert bubble_sort([3.5, 1.2, 4.8, 1.2]) == [1.2, 1.2, 3.5, 4.8]
    
    # Тесты на некорректные входные данные
    def test_bubble_sort_not_list(self):
        with pytest.raises(TypeError):
            bubble_sort("not a list")
    
    def test_bubble_sort_with_strings(self):
        with pytest.raises(TypeError):
            bubble_sort([1, 2, "three", 4])
    
    def test_bubble_sort_with_none(self):

        with pytest.raises(TypeError):
            bubble_sort([1, 2, None, 4])


class TestEratosthenes:
    # Классы эквивалентности и граничные значения для корректных данных
    # Граничные значения: 2
    def test_eratosthenes_small(self):
        assert eratosthenes(1) == []
        assert eratosthenes(0) == []
        assert eratosthenes(-5) == []
    
    def test_eratosthenes_two(self):
        assert eratosthenes(2) == []
    
    def test_eratosthenes_three(self):
        assert eratosthenes(3) == [2]
    
    def test_eratosthenes_twenty(self):
        assert eratosthenes(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    
    def test_eratosthenes_thirty(self):
        expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        assert eratosthenes(30) == expected
    
    # Тесты на некорректные входные данные
    def test_eratosthenes_float(self):
        with pytest.raises(TypeError):
            eratosthenes(10.5)
    
    def test_eratosthenes_string(self):
        with pytest.raises(TypeError):
            eratosthenes("10")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])