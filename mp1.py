class PaginationIterator:
    def __init__(self, items, page_size):
        self.items = items
        self.page_size = page_size
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.items):
            raise StopIteration  
        start = self.index
        end = min(self.index + self.page_size, len(self.items))
        self.index = end 
        return self.items[start:end]

    def prev(self):
        self.index = max(0, self.index - 2 * self.page_size)  # Go back one page
        return next(self)

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Webcam",
            "Headset", "Speaker"]

page_size = 2


pager = PaginationIterator(products, page_size)

print(next(pager))  
print(next(pager)) 
print(next(pager)) 
print(next(pager))
print(pager.prev())  
