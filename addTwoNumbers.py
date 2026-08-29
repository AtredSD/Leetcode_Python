# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(
            self, 
            l1: Optional[ListNode], 
            l2: Optional[ListNode]
        ) -> Optional[ListNode]:
        
        listToNumber1 = 0
        listToNumber2 = 0

        node = l1

        while node is not None:
            listToNumber1 *=10
            listToNumber1 += node.val
            node = node.next

        node = l2

        while node is not None:
            listToNumber2 *=10
            listToNumber2 += node.val
            node = node.next

        sortedNumber1 = 0
        sortedNumber2 = 0

        while listToNumber1 > 0:
            sortedNumber1 *= 10
            sortedNumber1 += listToNumber1 % 10
            listToNumber1 //= 10

        while listToNumber2 > 0:
            sortedNumber2 *= 10
            sortedNumber2 += listToNumber2 % 10
            listToNumber2 //= 10

        sumOfNumbers = sortedNumber1 + sortedNumber2

        sumList = []
        while sumOfNumbers > 0:
            sumList.append(sumOfNumbers % 10)
            sumOfNumbers //= 10

        if len(sumList) == 0:
            sumList.append(0)
        return(sumList)


solution = Solution();

test1List1 = [2, 4, 3]
test1List2 = [5, 6, 4]

test2List1 = [0]
test2List2 = [0]

test3List1 = [9, 9, 9, 9, 9, 9, 9]
test3List2 = [9, 9, 9, 9]

print(solution.addTwoNumbers(test1List1,test1List2))
print(solution.addTwoNumbers(test2List1,test2List2))
print(solution.addTwoNumbers(test3List1,test3List2))
