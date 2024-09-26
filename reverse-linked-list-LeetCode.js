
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

/** This swap don't make sense You only need a prev a current and next you mostly swap consecutivies elements */
function swapList(nodePrevA,nodeA,nodePrevB,nodeB){
   if(!nodeA || !nodeB || !nodePrevB){ // There is not node to swap or info
      return nodeA; // Is not possible revert the list
   }
   // Intermidea swap node;
   // Validate nodePrevA = null and nodeB also null 
   
   if(nodePrevA !== null){ // nodeA is a head node
    nodePrevA.next = nodePrevAnodeB
   } 
    
    nodePrevB.next = nodeA
    let tmpNode = nodeA.next
    nodeA.next = nodeB.next
    nodeB.next = tmpNode
   
    return nodeB; // I can revert the list
}

function swapIterative(head){

let prev = null;
let current = head;
let next = null;
  
while(current !== null){

next = current.next; 
current.next = prev;
prev = current; 
current = next;

}
 
return prev;

}



function swapRecursive(prev,head){

    if(!head){
      return prev;
    }

    // swap
    let next = head.next;
    let currrent = head;
    head.next = prev

    // Call recursion with next alues
  return  swapRecursive(currrent,next);
}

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

var isPalindrome = function(head) {
    
 // find the middle 
let middle = middleLinked(head)
// reverse the middle
  let start = head;
  let rever = swapRecursive(null,middle); // no devuelve una copia es en place
  let stop = false;

// check two partes  
  while(start !== null && rever !==null && !stop){
     if(start.val !== rever.val){
      stop = true;
     }
    start = start.next;
    rever = rever.next;
  }

  return !stop;
};



const array = [5,1,2,7,2,1,5];
let list = createList(array);
const res = isPalindrome(list);
console.log(res);

//swapIterative(list)
//const reverse =swapRecursive(null, list);

console.log(reverse);