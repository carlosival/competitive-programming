export class ListNode {
    constructor(val) {
        this.val = val;
        this.next = null;
    }
}

export class Queue {

    constructor() {
        this.tail = null;
        this.head = null;
        this.size = 0;
    }
    isEmpty(){
        return this.size === 0;
    }

    enqueue(val){
        const newElem = new ListNode(val);
        if(this.isEmpty()){
          this.head = newElem
          this.tail = newElem
        }else{
            this.tail.next = newElem;
            this.tail = newElem;
        }
        this.size+=1     
    }

    dequeue(){
     if(!this.isEmpty()){
     const top = this.head   
     this.head = this.head?.next
     this.size-=1
     return top
    }
    return null;
}
}