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

//                pant, p ,pdep
 // 1 < 2 < 3 < 4 < 5 < 6
 // p -> pant
 // pant = p
 // p = pdep
 // pdep = pdep.next


class Solution {
    func reorderList(_ head: ListNode?) {
        var slow = head
        var fast = head?.next

        // Acha o meio da lista. slow vai parar no último da primeira lista
        while fast != nil && fast?.next != nil {        
            slow = slow?.next
            fast = fast?.next?.next
        }

        // Inverter o final da lista
        var second = slow?.next
        var previous: ListNode? = nil
        slow?.next = nil //fim da lista, impede ciclo

        while second != nil {
            let temp = second?.next
            second?.next = previous
            previous = second
            second = temp
        }

        // Misturar listas
        var first = head
        second = previous

        while second != nil {
            let temp1 = first?.next
            let temp2 = second?.next

            first?.next = second
            second?.next = temp1

            first = temp1
            second = temp2
        }
    }
}
