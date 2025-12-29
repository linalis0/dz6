class Counter:
    def __init__(self, max_number):
        self.max_number = max_number
    def __iter__(self):

        def generator():
            for i in range(1, self.max_number + 1):
                yield i
        return generator()
count = Counter(5)
for i in count:
    print(i)

print("Новая итерация")

for i in count:
    print(i)