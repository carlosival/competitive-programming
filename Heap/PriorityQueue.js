import Heap from './HeapMaxArrayImp.js';

export class PriorityQueue {
    
    constructor(compare, array ) {
        if (typeof compare !== 'function') {
            throw new Error('Heap constructor expects a compare function');
          }
          let arr = Array.isArray(array) ? array : [];
          this.queue = new Heap(compare,arr)
          
    }

    insert(elem){
        this.queue.add(elem);
    }
    delete(){
       return this.queue.delete();
    }
} 