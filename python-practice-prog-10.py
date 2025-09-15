class ReverseIter:
    def __init__(self, lst):
        self.lst = lst
        self.idx = len(lst)
    
    def __iter__(self):
        return self

    def __next__(self):
        if self.idx == 0:
            raise StopIteration
        else:
            self.idx -= 1
            return self.lst[self.idx]


lst = [1, 2, 3, 4, 5]
it = ReverseIter(lst)
for i in it:
    print(i)
    
