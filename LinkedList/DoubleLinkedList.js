class ListNode {
    constructor(val) {
        this.val = val;
        this.next = null;
        this.prev = null;
    }
}


class DoubleLinkedList {

    constructor() {
        this.tail = null;
        this.head = null;
    }

    unshift(value){
      let newNode = new ListNode(value);
      if(this.head === null){
          this.tail = newNode;
          this.head = newNode; 
      }

      newNode.next = this.head;
      this.head.prev = newNode;
      this.head = newNode;
      return this.head;
    }

    shift(){
     
     if(this.head !== null){
       this.head = this.head.next;
       this.head.prev = null; 
     }   

     return this.head;
    }

    push(value){
        let newNode = new ListNode(value);
        if(this.tail !== null){
            this.tail.next = newNode;
            newNode.prev = this.tail;
            this.tail = newNode;
        }else{
            this.head = newNode;
            this.tail = newNode;
        }
        return newNode;
    }

    pop(){
        if(this.tail !== null){
            this.tail = this.tail.prev;
            this.tail.next = null;
        }

       return this.tail;
    }

    
    remove(deleteNode){
        if(deleteNode === null){
          return;
        }
        if(deleteNode === this.head){ // node Head
            this.shift();
        }else if( deleteNode === this.tail){ // node Tail
            this.pop();    
        }else {
            deleteNode.prev.next = deleteNode.next;
            deleteNode.next.prev = deleteNode.prev;

            // Clear deleteNode references
            deleteNode.next = null;
            deleteNode.prev = null;    
        }   

    }

    removeIndex(index){
        let count = 0;
        let current = this.head;
        while(count < index && current !== null){
            current = current.next;
        }

        this.remove(current);
        return current;
    }

    createDoubleLinkedListFromArray(arr){
        let doubleLinkedList = new DoubleLinkedList(); 
        arr.forEach(element =>{
            doubleLinkedList.push(element)
        })

        return doubleLinkedList;
    }
    
}


const dlink = new DoubleLinkedList();

const list = dlink.createDoubleLinkedListFromArray([1,2,3,4,5]);

const oldtail = list.head;
list.unshift(0)
list.remove(oldtail);
list.shift()
list.pop()


console.log(list)