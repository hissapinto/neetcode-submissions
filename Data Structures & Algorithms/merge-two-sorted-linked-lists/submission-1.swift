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
    func mergeTwoLists(_ list1: ListNode?, _ list2: ListNode?) -> ListNode? {
        var l1 = list1
        var l2 = list2
        
        //Inicia uma um nó com valor zero
        let root = ListNode(0)
        // Cria um nó para caminhar na lista que tem root como nó inicial 
        var pAnda: ListNode? = root
        
        //enquanto nós nas duas listas
        while l1 != nil && l2 != nil {

            // Anda o pAnda para a lista com nó menor
            if l1!.val <= l2!.val {
                pAnda?.next = l1
                l1 = l1?.next
            } else {
                pAnda?.next = l2
                l2 = l2?.next
            }

            // Avança o ponteiro da nova lista
            pAnda = pAnda?.next
        }
        
        // conecta o restante da lista que sobrou
        pAnda?.next = l1 ?? l2
        
        // retorna o início, que é o seguinte de root (0)
        return root.next
    }
}
