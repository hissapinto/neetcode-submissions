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
        guard var head = head else { return false }

        while head.next != nil && head.val != 1001 {
            head.val = 1001
            guard let p = head.next else { break }
            head = p
        }

        if head.next == nil { 
            return false
        }
        return true
    }
}
