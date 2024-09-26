class ListNode {
    constructor(val) {
        this.val = val;
        this.next = null;
    }
}

class MyQueue {

    constructor() {
        this.tail = null;
        this.head = null;
        this.size = 0;
    }
    
    top(){
      return this.head;
    }

    last(){
      return this.tail
    }

    enqueue(val){
        const newElem = new ListNode(val);
        if(!this.tail){
          this.head = newElem
          this.tail = newElem
        }else{
            this.tail.next = newElem;
            this.tail = newElem;
        }
        this.size+=1     
    }

    dequeue(){
     if(this.size > 0){     
     let detach = this.head  
     this.head = this.head?.next
     detach.next = null
     this.size-=1
    }
}
}

var RecentCounter = function() {
    this.queue = new MyQueue();
};

/** 
 * @param {number} t
 * @return {number}
 */
RecentCounter.prototype.ping = function(t) {
    this.queue.enqueue(t)
    while(this.queue.top().val < t - 3000){
        this.queue.dequeue()
    }

    return this.queue.size
};

/** 
 * Your RecentCounter object will be instantiated and called as such:
 * var obj = new RecentCounter()
 * var param_1 = obj.ping(t)
 */


const obj = new RecentCounter()
const op = [[1],[100],[3001],[3002]]

for(let ping of op){
    obj.ping(ping[0])
}

