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

        var slow = head
        var fast = head

        while fast.next != nil {
            guard let newSlow = slow.next,
                  let newFast = fast.next?.next else { return false }

            slow = newSlow
            fast = newFast

            if slow === fast { return true }
        }

        return false
    }
}
