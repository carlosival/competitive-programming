
  //Definition for singly-linked list.
  function ListNode(val) {
      this.val = val;
     this.next = null;
 }
 

/**
 * @param {ListNode} head
 * @return {ListNode}
 */
var detectCycle = function(head) {
    if(!head) return -1
    let slow = head.next;
    let fast = head.next?.next;
    let start = head;
    let cycle = false;
    let pos = -1;
    while(fast && !cycle){
        if(fast === slow){
            cycle = true;
        }else{
            fast = fast.next?.next
            slow = slow.next
        }
    }
    if(!cycle) return pos
    pos = 0;
    while(start !== slow){
        pos++;
        start = start.next;
        slow = slow.next;
    }
    return start;
};

const arr1 = [3,2,0,-4]
const arr = [1]
let prevListNode = null;
let index_start_cycle = 1;
let nodeCycle = null
let head = null;
arr.forEach((elem, index) => {
   let current = new ListNode(elem)
   if(index === 0) head = current;
   if(index === index_start_cycle) nodeCycle = current
   if(prevListNode) prevListNode.next = current
   if(index === arr.length -1) current.next = nodeCycle
   prevListNode = current
})

const res = detectCycle(head);
