# Find the middle element in a linked list (singly linked list)

def find_middle_element(self):
    current = self.head
    for i in range(self.length("linked list") // 2):    # length // 2 ---> gives the middle index of the linked list
        current = current.next
    print(f'The middle element is {current.data}')
    
    
# Count the number of nodes in a circular linked list

def count_nodes(self):
    count = 1
    current = self.head.next
    if self.is_empty():    # To check whether the list is empty or not
        return 0
    while current != self.head:
        count += 1
        current = current.next
    return count


# Sum of all nodes in a linked list

'For both singly and doubly linked list'
def sum_of_all_nodes(self):
    if not self.head:
        return 0
    total = 0
    current = self.head
    while current:
        total += current.data
        current = current.next
    return total


# Maximum and Minimum element of a linked list

def get_max_min(self):
    if not self.head:
        return None,None
    max_value = min_value = self.head.data
    current = self.head.next
    while current:
        if current.data > max_value:
            max_value = current.data
        elif current.data < min_value:
            min_value = current.data
        current = current.next
    return max_value , min_value
            