/**
 * Definition for singly-linked list.
 * function ListNode(val) {
 *     this.val = val;
 *     this.next = null;
 * }
 */

/**
 * @param {ListNode} headA
 * @param {ListNode} headB
 * @return {ListNode}
 */
 var getIntersectionNode = function(headA, headB) {
     
    let atob = headA;
    let btoa = headB;
    let cant_null_a = 0;
    let cant_null_b = 0;

    while(cant_null_a < 2 && cant_null_b < 2){
             
        if(atob === btoa){
            return atob;
        }
    
        if(atob === null){
            cant_null_a++;
            atob = headB;    
        }else{
           atob = atob.next;
        }
        
        if(btoa === null){
           cant_null_b++;
           btoa = headA; 
        }else{
           btoa = btoa.next; 
        }
    
    }    
   return null;
};