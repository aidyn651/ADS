class Student:
    def __init__(self, name, last_name, birthday, group, grade):
        self.name = name
        self.last_name = last_name
        self.birthday = birthday  # Формат: YYYY-MM-DD
        self.group = group
        self.grade = grade

    def full_name(self):
        return f"{self.last_name} {self.name}"

    def __repr__(self):
        return f"[{self.grade}] {self.full_name()} ({self.birthday})"

# Компараторы для разных стратегий сортировки
def compare_by_grade(s1, s2):
    return s1.grade < s2.grade

def compare_by_age(s1, s2):
    # Чем меньше дата, тем старше студент
    return s1.birthday < s2.birthday

def compare_by_name(s1, s2):
    return s1.full_name() < s2.full_name()
    
    
    
    
    
    
  #arrayList  

class MyArrayList:
    def __init__(self):
        self.capacity = 10
        self.size = 0
        self.data = [None] * self.capacity

    def add(self, item):
        if self.size == self.capacity:
            self._resize()
        self.data[self.size] = item
        self.size += 1

    def _resize(self):
        self.capacity *= 2
        new_data = [None] * self.capacity
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data

    def get(self, index):
        return self.data[index]

    def set(self, index, value):
        self.data[index] = value

    # Bubble Sort: O(n^2)
    def bubble_sort(self, compare_func):
        n = self.size
        for i in range(n):
            for j in range(0, n - i - 1):
                if not compare_func(self.data[j], self.data[j+1]) and self.data[j] != self.data[j+1]:
                    self.data[j], self.data[j+1] = self.data[j+1], self.data[j]

    # Linear Search: O(n)
    def linear_search(self, target, compare_func):
        for i in range(self.size):
            # Проверка на равенство через компаратор (не меньше и не больше)
            if not compare_func(self.data[i], target) and not compare_func(target, self.data[i]):
                return i
        return -1

    def __repr__(self):
        return str([self.data[i] for i in range(self.size)])
        
        
        
        
#linkedList
        
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class MyLinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def add(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = new_node
        self._size += 1

    # Вспомогательный метод для Binary Search (демонстрация доступа)
    def get_node(self, index):
        curr = self.head
        for _ in range(index):
            curr = curr.next
        return curr

    # Binary Search: O(n log n) на связном списке из-за переходов
    def binary_search(self, target, compare_func):
        low = 0
        high = self._size - 1
        while low <= high:
            mid = (low + high) // 2
            mid_val = self.get_node(mid).value
            if not compare_func(mid_val, target) and not compare_func(target, mid_val):
                return mid
            elif compare_func(mid_val, target):
                low = mid + 1
            else:
                high = mid - 1
        return -1

    # --- Merge Sort Implementation ---
    def merge_sort(self, compare_func):
        self.head = self._merge_sort_recursive(self.head, compare_func)

    def _get_middle(self, head):
        if not head: return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def _merge_sort_recursive(self, head, compare_func):
        if not head or not head.next:
            return head
        mid = self._get_middle(head)
        next_to_mid = mid.next
        mid.next = None
        left = self._merge_sort_recursive(head, compare_func)
        right = self._merge_sort_recursive(next_to_mid, compare_func)
        return self._sorted_merge(left, right, compare_func)

    def _sorted_merge(self, a, b, compare_func):
        if not a: return b
        if not b: return a
        if compare_func(a.value, b.value):
            result = a
            result.next = self._sorted_merge(a.next, b, compare_func)
        else:
            result = b
            result.next = self._sorted_merge(a, b.next, compare_func)
        return result

    # --- Quick Sort / Heap Sort (Упрощенно через массив для краткости примера) ---
    # Примечание: В реальных условиях Heap Sort на LL крайне неэффективен.
    def heap_sort(self, compare_func):
        # Превращаем в массив, сортируем, возвращаем (имитация Heap logic)
        arr = []
        curr = self.head
        while curr:
            arr.append(curr.value)
            curr = curr.next
        
        n = len(arr)
        for i in range(n // 2 - 1, -1, -1):
            self._heapify(arr, n, i, compare_func)
        for i in range(n-1, 0, -1):
            arr[i], arr[0] = arr[0], arr[i]
            self._heapify(arr, i, 0, compare_func)
        
        # Обновляем узлы
        curr = self.head
        for val in arr:
            curr.value = val
            curr = curr.next

    def _heapify(self, arr, n, i, compare_func):
        largest = i
        l, r = 2 * i + 1, 2 * i + 2
        if l < n and not compare_func(arr[l], arr[largest]): largest = l
        if r < n and not compare_func(arr[r], arr[largest]): largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            self._heapify(arr, n, largest, compare_func)

    def quick_sort(self, compare_func):
        # Аналогичная логика переноса для краткости демонстрации всех 4 алгоритмов
        arr = []
        curr = self.head
        while curr: arr.append(curr.value); curr = curr.next
        
        def _qs(a):
            if len(a) <= 1: return a
            pivot = a[len(a)//2]
            left = [x for x in a if compare_func(x, pivot)]
            middle = [x for x in a if not compare_func(x, pivot) and not compare_func(pivot, x)]
            right = [x for x in a if compare_func(pivot, x)]
            return _qs(left) + middle + _qs(right)
        
        sorted_arr = _qs(arr)
        curr = self.head
        for val in sorted_arr:
            curr.value = val
            curr = curr.next

    def __repr__(self):
        res = []
        curr = self.head
        while curr:
            res.append(str(curr.value))
            curr = curr.next
        return " -> ".join(res)
        
        
        
        
        
        
#chWork
# Создание тестовых данных
students = [
    Student("Ivan", "Ivanov", "2005-05-15", "IT-01", 4.5),
    Student("Anna", "Sidorova", "2004-12-01", "IT-01", 5.0),
    Student("Petr", "Petrov", "2006-01-20", "IT-02", 3.8)
]

# 1. Демонстрация ArrayList
print("--- ARRAY LIST (Bubble Sort by GPA) ---")
al = MyArrayList()
for s in students: al.add(s)
al.bubble_sort(compare_by_grade)
print(al)

# 2. Демонстрация Linked List
print("\n--- LINKED LIST (Merge Sort by Name) ---")
ll = MyLinkedList()
for s in students: ll.add(s)
ll.merge_sort(compare_by_name)
print(ll)

# 3. Демонстрация поиска (Binary Search)
print("\n--- BINARY SEARCH (Target: Anna Sidorova) ---")
# Список уже отсортирован по имени
target = Student("Anna", "Sidorova", "", "", 0)
idx = ll.binary_search(target, compare_by_name)
print(f"Anna found at index: {idx}")

# 4. Сортировка по возрасту (Quick Sort)
print("\n--- QUICK SORT (By Age/Birthday) ---")
ll.quick_sort(compare_by_age)
print(ll)
