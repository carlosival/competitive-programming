export class ListNode{
        
    constructor(val, next) {
           this.val = (val===undefined ? 0 : val)
           this.next = (next===undefined ? null : next)
      }
        fromArray(arr){
            let prevListNode = null;
            let head=null;
            arr.forEach((elem, index) => {
                let current = new ListNode()
                current.val = elem;
                if(index === 0) head = current;
                if(prevListNode) prevListNode.next = current
                if(index === arr.length -1) current.next = null
                prevListNode = current
             })

             return head;
        }

    }

;    