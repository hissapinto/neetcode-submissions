/**
 * Definition for singly-linked list.
 * class ListNode {
 *     var val: Int
 *     var next: ListNode?
 *     init(_ val: Int) {
 *         self.val = val
 *         self.next = nil
 *     }
 * }
 */

class Solution {
    func hasCycle(_ head: ListNode?) -> Bool {
        guard let head = head else { return false }

        var slow: ListNode? = head
        var fast: ListNode? = head.next

        while fast != nil {
            if slow === fast { return true }
            else {
                slow = slow?.next
                fast = fast?.next?.next
            }
        }

        return false
    }
}
