
# # # # 1.# stackkkkkkkkkkkkkkk





# # # # # # stack=[]
# # # # # # def push(x):
# # # # # #     stack.append(x)
# # # # # # def pop():
# # # # # #     if not stack:
# # # # # #         print("stack is empty")
# # # # # #     else:
# # # # # #         stack.pop()
# # # # # # def display():
# # # # # #     if not stack:
# # # # # #         print("stack is empty")
# # # # # #     else:
# # # # # #       for i in range(len(stack)-1,-1,-1):
# # # # # #         print(f"index : (i) {stack[i]}")
# # # # # # push(10)
# # # # # # push(20)
# # # # # # push(5)
# # # # # # display()
# # # # # # pop()
# # # # # # pop()
# # # # # # display()





# # # # 2.# converting to a classssssssssss





# # # # # class Stack:
# # # # #     def __init__(self):
# # # # #         self.stack = []

# # # # #     def push(self, x):
# # # # #         self.stack.append(x)

# # # # #     def pop(self):
# # # # #         if not self.stack:
# # # # #             print("stack is empty")
# # # # #         else:
# # # # #             self.stack.pop()

# # # # #     def display(self):
# # # # #         if not self.stack:
# # # # #             print("stack is empty")
# # # # #         else:
# # # # #             for i in range(len(self.stack) - 1, -1, -1):
# # # # #                 print(f"index:{i}:{self.stack[i]}")


# # # # # # Creating object of Stack class
# # # # # s = Stack()

# # # # # s.push(10)
# # # # # s.push(20)
# # # # # s.push(5)

# # # # # s.display()
# # # # # s.pop()
# # # # # s.pop()
# # # # # s.display()




# # # 3.
# # # class Node:
# # #     def __init__(self, value):
# # #         self.value = value
# # #         self.next = None

# # #     @staticmethod
# # #     def insertBegin(head, value):
# # #         new_node = Node(value)
# # #         new_node.next = head
# # #         return new_node

# # #     @staticmethod
# # #     def removeNode(head, key):
# # #         if head is None:
# # #             return head

# # #         if head.value == key:
# # #             return head.next

# # #         current = head
# # #         prev = None

# # #         while current:
# # #             if current.value == key:
# # #                 prev.next = current.next
# # #                 break
# # #             prev = current
# # #             current = current.next

# # #         return head

# # #     @staticmethod
# # #     def display(head):
# # #         current = head
# # #         while current:
# # #             print(current.value, end=" -> ")
# # #             current = current.next
# # #         print("None")


# # # node1 = Node(10)
# # # head = node1
# # # node2 = Node(20)
# # # head.next = node2

# # # Node.display(head)

# # # head = Node.insertBegin(head, 16)
# # # Node.display(head)

# # # head = Node.removeNode(head, 10)
# # # Node.display(head)


# # #implement stack using linked list(creation, deletion)
# # #include <iostream>
# # using namespace std;

# # // Node structure
# # struct Node {
# #     int data;
# #     Node* next;
# # };

# # // Top of stack
# # Node* top = NULL;

# # // Push operation
# # void push(int value) {
# #     Node* newNode = new Node();
# #     newNode->data = value;
# #     newNode->next = top;
# #     top = newNode;
# #     cout << value << " pushed into stack\n";
# # }

# # // Pop operation
# # void pop() {
# #     if (top == NULL) {
# #         cout << "Stack Underflow! Stack is empty\n";
# #         return;
# #     }
# #     Node* temp = top;
# #     cout << temp->data << " popped from stack\n";
# #     top = top->next;
# #     delete temp;
# # }

# # // Peek operation
# # void peek() {
# #     if (top == NULL) {
# #         cout << "Stack is empty\n";
# #         return;
# #     }
# #     cout << "Top element is: " << top->data << endl;
# # }

# # // Display stack
# # void display() {
# #     if (top == NULL) {
# #         cout << "Stack is empty\n";
# #         return;
# #     }
# #     Node* temp = top;
# #     cout << "Stack elements:\n";
# #     while (temp != NULL) {
# #         cout << temp->data << " -> ";
# #         temp = temp->next;
# #     }
# #     cout << "NULL\n";
# # }

# # // Main function
# # int main() {
# #     int choice, value;

# #     do {
# #         cout << "\n--- Stack Using Linked List ---\n";
# #         cout << "1. Push\n";
# #         cout << "2. Pop\n";
# #         cout << "3. Peek\n";
# #         cout << "4. Display\n";
# #         cout << "5. Exit\n";
# #         cout << "Enter your choice: ";
# #         cin >> choice;

# #         switch (choice) {
# #             case 1:
# #                 cout << "Enter value to push: ";
# #                 cin >> value;
# #                 push(value);
# #                 break;

# #             case 2:
# #                 pop();
# #                 break;

# #             case 3:
# #                 peek();
# #                 break;

# #             case 4:
# #                 display();
# #                 break;

# #             case 5:
# #                 cout << "Exiting...\n";
# #                 break;

# #             default:
# #                 cout << "Invalid choice\n";
# #         }
# #     } while (choice != 5);

# #     return 0;
# # }







#Node class
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
 
# # Stack class
# class Stack:
#     def __init__(self):
#         self.top = None

#     # PUSH operation
#     def push(self, value):
#         new_node = Node(value)
#         new_node.next = self.top
#         self.top = new_node
#         print(f"{value} pushed into stack")

#     # POP operation
#     def pop(self):
#         if self.top is None:
#             print("Stack Underflow! Stack is empty")
#             return None
        
#         popped_value = self.top.data
#         self.top = self.top.next
#         print(f"{popped_value} popped from stack")
#         return popped_value

#     # PEEK operation
#     def peek(self):
#         if self.top is None:
#             print("Stack is empty")
#             return None
#         return self.top.data

#     # DISPLAY operation
#     def display(self):
#         if self.top is None:
#             print("Stack is empty")
#             return
        
#         temp = self.top
#         print("Stack elements are:")
#         while temp:
#             print(temp.data, end=" -> ")
#             temp = temp.next
#         print("None")

# # Driver code
# s = Stack()
# s.push(10)
# s.push(20)
# s.push(30)

# s.display()

# print("Top element:", s.peek())

# s.pop()
# s.display()





class Node:
    def__init__(self,data):
      self.data=data
      self.next.None:
top=None
def 







