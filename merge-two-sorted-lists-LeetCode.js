
  class ListNode {
  constructor(val, next) {
    this.val = (val === undefined ? 0 : val);
    this.next = (next === undefined ? null : next);
  }
}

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