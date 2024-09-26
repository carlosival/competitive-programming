// Definition for double-linked list.
class ListNode {
    constructor(val,key) {
        this.val = val;
        this.key = key;
        this.next = null;
        this.prev = null;
    }
}


class DoubleLinkedList {

    constructor() {
        this.tail = null;
        this.head = null;
    }

    unshift(value,key){
      let newNode = new ListNode(value,key);
      if(this.head === null){
          this.tail = newNode;
          this.head = newNode; 
      }else{
        newNode.next = this.head;
        this.head.prev = newNode;
        this.head = newNode;    
      }
      return this.head;
    }

    

    pop(){
        if(this.tail === null){ // No Tail
          return this.tail;
        }    
        
        if(this.tail.prev === null || this.tail == this.head){ // Only one element
          let temp = this.tail;   
          this.head = null;
          this.tail = null;
          return temp
        }

        if(this.tail.prev){ // Tail has a prev element 
            let temp = this.tail; 
            this.tail = this.tail.prev;
            this.tail.next = null;
            // clean last node reference to prev
            temp.prev = null
            return temp;
        }

    }

    moveToHead(node){
        if(node === null || node.prev === null || node === this.head){ // Nothing to move The node is already a head or null
            return;
        }

        if(node.next === null && node.prev){ // tail only
         
        // If Tail the prev node is the new tail
        node.prev.next = null;
        this.tail = node.prev;
        // Put the node on the head
         node.next = this.head;
         this.head.prev = node;
         this.head = node;
         node.prev = null;   
         return;
        }

        if( node.prev && node.next ){ // middle
         let prev = node.prev;
         let next = node.next;
         // Connect the prev and next nodes
         prev.next = next;
         next.prev = prev;
         // Put node at begginer
         node.next = this.head;
         this.head.prev = node;
         // The head is the node and her prev is null
         this.head = node;
         node.prev = null;
        }

    } 
}




/**
 * @param {number} capacity
 */
class LRUCache {
    constructor(capacity) {
        this.hash = {};
        this.doubleLinkedList = new DoubleLinkedList();
        this.current_capacity = 0;
        this.CAPACITY = capacity;
        

    }
    /**
     * @param {number} key
     * @return {number}
     */
    get(key) {

        if (!this.hash[key]) {
            return -1;
        }

        let node = this.hash[key];
        this.doubleLinkedList.moveToHead(node)
        return node.val;
    }
    /**
     * @param {number} key
     * @param {number} value
     * @return {void}
     */
    put(key, value) {

        if (this.hash[key]) {
            // get node 
            let node = this.hash[key];
            // put at start of linkedList 
            this.doubleLinkedList.moveToHead(node);
            // update value if needed
           if( this.doubleLinkedList.head.val !== value){
            this.doubleLinkedList.head.val = value;
           }
            
        } else {
            // Create a New Node at begginer of a LinkedList
            let newNode = this.doubleLinkedList.unshift(value,key);
            // add new hash element
            this.hash[key] = newNode;
            
            
            if (this.current_capacity < this.CAPACITY) { // Not full capacity you don't need remove a element
                // increment current capacity by one
                this.current_capacity++;
            } else {     // Full capacity remove a elements from linkedList and Hash
              // Remove the last element  from LinkedList                               
              let deletedNode = this.doubleLinkedList.pop();
              // Delete the element from Hash
              delete this.hash[deletedNode.key]
            
            }
        }
    
}
}

let op = ["LRUCache","put","put","put","get","put","put","get","put","put","get","put","get","get","get","put","put","get","put","get"]
let values = [[10],[7,28],[7,1],[8,15],[6],[10,27],[8,10],[8],[6,29],[1,9],[6],[10,7],[1],[2],[13],[8,30],[1,5],[1],[13,2],[12]]
let lRUCache = null;
const result = []
for(let i = 0; i < op.length; i++){
    let cmd = op[i];
    let value = values[i];
    if(cmd === "LRUCache"){
        lRUCache = new LRUCache(value[0]);
    }
    if(cmd === "get"){
        result.push(lRUCache.get(value[0]))
    }
    if(cmd === "put"){
        result.push(lRUCache.put(value[0],value[1]))
    }
}


 console.log(result)



/** 
 * Your LRUCache object will be instantiated and called as such:
 * var obj = new LRUCache(capacity)
 * var param_1 = obj.get(key)
 * obj.put(key,value)
 */