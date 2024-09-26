
 // Definition for singly-linked list.
  class ListNode {
  constructor(val) {
    this.val = val;
    this.next = null;
  }
}
 
function createList(arr){
 
  let start = null
  let previous = null
  let nod = null
  arr.forEach((element,index) => {
      nod = new ListNode(element)
      if(index === 0){
        start = nod
        previous = nod
      }else{
     previous.next = nod
     previous = nod
      }
  });
   return start;
}


/**
 * @param {ListNode} head
 * @return {boolean}
 */
 var hasCycle = function(head) {
       
  if (head == null) {
    return false;
  }

    let ptrslow = head;
    let ptrfast = head && head.next;
    let stop = false;

    while(ptrslow !== null && ptrfast !== null && !stop){
      if(ptrslow === ptrfast){
        stop = true;
      }

      ptrslow = ptrslow.next;
      ptrfast = (ptrfast.next !== null)? ptrfast.next.next: null

    }

    return stop;
};


/** Middle of a LinkedLIst */

var middleLinked = function(head) {
    
  let ptrslow = head;
  let ptrfast = head;
  
  while(ptrslow !== null && ptrfast !== null){
    
    if(ptrfast.next !== null){
      ptrslow = ptrslow.next;
      ptrfast =ptrfast.next.next;
    }else{
      ptrfast = null;
    }
  }

  return ptrslow;
};



const linkedA = createList([]);
const linkedB = createList([0])
const linkresult = hasCycle(linkedB)
const middle = middleLinked(linkedB);
console.log(middle)