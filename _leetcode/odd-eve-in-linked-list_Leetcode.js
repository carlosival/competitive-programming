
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
const oddEvenList = function(head) {
    let firtsOdd = head
    let prev = head
    let current = prev? prev.next: null
    let firstEven = current

    while(current !== null){
        prev.next = current.next
        prev = current
        current = current.next
    }
  let lastOdd = firtsOdd
    while(lastOdd && lastOdd.next !== null){
        lastOdd = lastOdd.next
    }

    if(lastOdd) lastOdd.next =  firstEven

    return head
};

const head = [1,2,3,4,5,6,7,8]

let linkedList = new ListNode().fromArray([]);
const res = oddEvenList(linkedList); 