function reverseLinked(head){
    let list = head
    let prev = null
    let current = list
    let temp = null
    while(current !== null){
        temp = current.next
        current.next = prev
        prev = current
        current = temp
    }

    return prev
}

function duplicateLinked(head){
  if(!head) return null
  let current = head.next
  let list = new ListNode(head.val,head.next)
  let prev = list
  while(current){
     prev.next = new ListNode(current.val,current.next)
     prev = current
     current = current.next
  }

  return list
}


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
 * @return {number}
 */
var pairSum = function(head) {
    
   let list = duplicateLinked(head)
   let reverse = reverseLinked(head)
   let max = 0;
   let currl = list
   let currr = reverse

   while(currl && currr){
    max = Math.max(max, currl.val+currr.val)
    currl = currl.next
    currr = currr.next
   }
   return max
   
};

const head = [5,4,2,1]
let linkedList = new ListNode().fromArray(head);
const res = pairSum(linkedList); 