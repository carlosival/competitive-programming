
  
 
 
import { ListNode } from "../LinkedList/LinkedList.js";

/**
 * @param {ListNode} head
 * @param {number} k
 * @return {ListNode}
 */
var rotateRight = function(head, k) {
    if(!head || k===0 ) return head;  
    let total = 0;
    let lastNode = null;
    let start = head;
    while(start !== null){
      total++;  
      if(start.next === null) lastNode = start;
      start = start.next
    } 
  
      
   if(k % total === 0) return head;
    let steps = total - (k % total) 
  
    // Go to last
    start = head;  
    while(steps > 1){
      start = start.next  
      steps--
    }  
    lastNode.next = head
    head = start.next;
    start.next = null  
   return head;
  };

 const head = [1,2,3,4];
 const k = 1;

const linkedList = new ListNode().fromArray(head);
const res = rotateRight(linkedList, k); 