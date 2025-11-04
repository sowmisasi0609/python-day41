class BatchDataIterator:
    def __init__(self, data, batch_size):
        self.data = data
        self.batch_size = batch_size
        self.index = 0  

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration  # No more records available

        # Calculate the range for the current batch
        start = self.index
        end = min(self.index + self.batch_size, len(self.data))

        # Get the batch and move to the next position
        batch = self.data[start:end]
        self.index = end

        print(f" Processing batch from index {start} to {end - 1}")
        return batch


# Example dataset (could be from a file or database)
student_records = [
    "Alice", "Bob", "Charlie", "David", "Emma",
    "Frank", "Grace", "Hannah", "Ian", "Jack"
]

# Create iterator for batches of 3
batch_iterator = BatchDataIterator(student_records, batch_size=3)

# Process each batch
for batch in batch_iterator:
    print("Batch:", batch)
    print("-" * 30)
