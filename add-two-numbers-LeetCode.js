
  //Definition for singly-linked list.
  class ListNode {
  constructor(val, next) {
    this.val = (val === undefined ? 0 : val);
    this.next = (next === undefined ? null : next);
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

function readList(listStart){

  let it = listStart

  while(it !== null){

     console.log(it.val)
     it = it.next;
  }

}

/**
 * @param {ListNode} l1
 * @param {ListNode} l2
 * @return {ListNode}
 */
 var addTwoNumbers = function(l1, l2) {
  let start = null; 
  let previous = null;
  let carry = 0;
  let pl1 = l1;
  let pl2 = l2
  
while(pl1 !== null || pl2 !== null){
     
    let v1 = pl1 === null ? 0 : pl1.val
    let v2 = pl2 === null ? 0 : pl2.val

    let value = v1+ v2 + carry;
    carry = Math.floor(value/10);
    let add = value % 10;

    let node = new ListNode(add)
    
    if(start == null){
      start = node;   
    }else {
      previous.next = node;
    }

    previous = node;

    pl1 = pl1 !== null ? pl1.next : null;
    pl2 = pl2 !== null ? pl2.next : null;
  }

  // if any carry left add
  if(carry !== 0){
    previous.next = new ListNode(carry);
  }

  return  start;
}; 

function moveAll(ListA, ListB){
  if (!ListB) return ListA;
  
  previous = null
   current = ListA
   ptrListB = null;
   let node = null;
   while(current !== null){
    previous = current;
     current = current.next;
   }
  
     if(previous == null){
       previous = ListB 
       ptrListB = ListB.next
       ListA = previous
     }else{
       ptrListB = ListB
     }
     
     while(ptrListB !== null){
      node = new ListNode(ptrListB.val)
      previous.next = node;
      previous = node;
      ptrListB = ptrListB.next;
     }
   return ListA;
}

/**
* @param {ListNode} list1
* @param {ListNode} list2
* @return {ListNode}
*/
var mergeTwoLists = function(list1, list2) {
   let ptl1 = list1
   let ptl2 = list2

   let listres = null
   let previus = null
   let node = null  

   while(ptl1 != null && ptl2 != null){
     node = new ListNode()
     if(ptl1.val < ptl2.val){
       node.val = ptl1.val;
       ptl1 = ptl1.next
     } else{
       node.val = ptl2.val;
       ptl2 = ptl2.next
     } 

    if(previus == null){
      previus = node;
      listres = node;
    } else{
     previus.next = node;
     previus = node
    }
    
   }

  listres = moveAll(listres,ptl1)
  return moveAll(listres,ptl2)

  
};

const linkedA = createList([]);
const linkedB = createList([0])
const linkresult = mergeTwoLists(linkedA,linkedB)
readList(linkresult);