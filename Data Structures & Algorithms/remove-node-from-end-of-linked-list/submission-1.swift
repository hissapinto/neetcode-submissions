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
    func removeNthFromEnd(_ head: ListNode?, _ n: Int) -> ListNode? {
        guard head?.next != nil else { return nil }

        var dummy: ListNode? = ListNode(0)
        dummy?.next = head // 0 > 1 > 2

        var l = dummy //0 | 1 > nil
        var r = head //1 | 2 | nil

        for _ in 0..<n {
            r = r?.next
        }

        while r != nil {
            l = l?.next
            r = r?.next
        }

        l?.next = l?.next?.next
        return dummy?.next
    }
}
