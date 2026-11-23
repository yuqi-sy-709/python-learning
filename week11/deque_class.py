class Node:
    def __init__(self,val):
        self.val=val
        self.prev=None
        self.next=None

class Deque:
    def __init__(self):
        self.head=Node(None)
        self.head.prev=self.head
        self.head.next=self.head
        self.size=0

    def append_right(self, val):
        node = Node(val)
        last = self.head.prev
        node.prev = last
        node.next = self.head
        last.next = node
        self.head.prev = node
        self.size += 1

    def append_left(self, val):
        node = Node(val)
        first = self.head.next
        node.prev = self.head
        node.next = first
        first.prev = node
        self.head.next = node
        self.size += 1

    def pop_right(self):
        if self.size == 0:
            return None
        node = self.head.prev
        self.head.prev = node.prev
        node.prev.next = self.head
        self.size -= 1
        return node.val

    def pop_left(self):
        if self.size == 0:
            return None
        node = self.head.next
        self.head.next = node.next
        node.next.prev = self.head
        self.size -= 1
        return node.val

    def traverse(self):
        result = []
        cur = self.head.next
        while cur is not self.head:
            result.append(cur.val)
            cur = cur.next
        return result

d = Deque()
d.append_right(2)
d.append_right(3)
d.append_left(1)
print(d.traverse())
print(d.pop_left(), d.pop_right(), d.pop_right())
print(d.traverse())