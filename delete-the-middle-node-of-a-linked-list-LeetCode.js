function deleteNode(node,prevNode,listHead){

    if(node === listHead && prevNode === null){
       listHead = node.next
    }else if(node.next === null){
        prevNode.next = node.next
    }else{
       prevNode.next = node.next
    }

    return listHead
}

function countNodes(listHead){
    let count = 0
    let start = listHead 
    while(start !== null){
        count++
        start = start?.next
    } 
    return count
}

function findByIndex(index, listHead){
    let count = 0
    let prevNode = null
    let start = listHead
    while(start !== null && count !== index){
      count++;
      prevNode = start
      start = start.next
   
    }
    return start === null? null : {prevNode,node:start}
}


 // Definition for singly-linked list.
  class ListNode {
    constructor(val, next) {
        this.val = (val === undefined ? 0 : val)
        this.next = (next === undefined ? null : next)

    }

    fromArray(arr) {
        let prevListNode = null
        let head = null
        arr.forEach((elem, index) => {
            let current = new ListNode()
            current.val = elem
            if (index === 0) head = current
            if (prevListNode) prevListNode.next = current
            if (index === arr.length - 1) current.next = null
            prevListNode = current
        })

        return head
    }
}
 
/**
 * @param {ListNode} head
 * @return {ListNode}
 */
var deleteMiddle = function(head) {
    let middleIndex = Math.floor(countNodes(head)/2)
    let {prevNode,node} = findByIndex(middleIndex,head)

    return deleteNode(node,prevNode,head)
};


const head = [1,3,4,7,1,2,6]
const linkedList = new ListNode().fromArray(head);

deleteMiddle(linkedList)