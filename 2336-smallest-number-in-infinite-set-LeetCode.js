class Heap {
    constructor(compare, array) {
      if (typeof compare !== 'function') {
        throw new Error('Heap constructor expects a compare function');
      }
      this._compare = compare;
      this.heap = Array.isArray(array) ? array : [];
      this.heapify()
    }
    //O(1)
    peek() {
      // return the head of the heap
      return this.heap[0];
    }
    //O(logn)
    add(elem) {
      // add as last leaf node 
      this.heap.push(elem);
      // bubble up
      this._bubbleUp(this.heap.length - 1);
    }
    //O(logn)
    delete() {
      if(this.heap.length === 0) return null // there is nothing to delete  
      // Swap Root with last leaf node
      this._swap(0, this.heap.length - 1)
      // detach leaf node
      let removeTopElem = this.heap.pop();
      // bubledown new root
      this._bubbleDown(0);
  
      return removeTopElem;
    }
    // O(nlogn)
    createHeap(arr) {
      this.heap = [];
      for (let elem of arr) {
        this.add(elem)
      }
    }
    // O(nlogn) Process of balance the heap from scratch Top-Bottom
    heapify() {
      for (let i = this.heap.length - 1; i > -1; i--) {
        this._bubbleDown(i)
      }
    }
  
    clear() {
  
      const sorted = []
      let size = heap.length;
  
      while (size > 0) {
        sorted.push(this.delete());
        size--;
      }
      return sorted;
    }
  
    size() {
      return this.heap.length;
    }
  
    _swap(origin, dest) {
      let tmp = this.heap[origin];
      this.heap[origin] = this.heap[dest];
      this.heap[dest] = tmp;
    }
  
  
    _parent(i) {
      if (i == 0) { // if index is 0 is the element root, do not have parent
        return -1;
      }
      return Math.floor((i - 1) / 2)
  
    }
  
    _leftchild(i) {
  
      return 2 * i + 1 < this.size() ? 2 * i + 1 : -1;
  
    }
  
    _rightchild(i) {
      return 2 * i + 2 < this.size() ? 2 * i + 2 : -1;
  
    }
  
    _bubbleUp(index_current) {
      let index_parent = this._parent(index_current);
      let parent = this.heap[index_parent];
      let current = this.heap[index_current];
      if (parent === undefined || this._compare(parent, current)) {
        return
      }
      // swap and 
      this._swap(index_parent, index_current)
      //bubleup
      this._bubbleUp(index_parent)
    }
  
    _inBounds(index) {
      return index > -1 && index < this.heap.length
    }
  
    _bubbleDown(index_current) {
      let index_left = this._leftchild(index_current);
      let index_right = this._rightchild(index_current);
      let left = this.heap[index_left];
      let right = this.heap[index_right];
      let current = this.heap[index_current]
      let largest = index_current
  
      if (this._inBounds(index_left) && this._compare(left, current)) {
        largest = index_left
      } else {
        largest = index_current
      }
  
      if (this._inBounds(index_right) && this._compare(right, this.heap[largest])) {
        largest = index_right
      }
  
      if (largest !== index_current) {
        this._swap(largest, index_current)
        this._bubbleDown(largest)
      }
  
    }
  
  }
  
  
  
  
  var SmallestInfiniteSet = function() {
      const arr = [...Array(1000)].map((_,index)=>index+1)
      this.heap = new Heap((a,b)=> a-b < 0,arr)
      this.already = new Set(arr)
  };
  
  /**
   * @return {number}
   */
  SmallestInfiniteSet.prototype.popSmallest = function() {
      const delelem = this.heap.delete()
      this.already.delete(delelem)
      return delelem === undefined? null : delelem
  };
  
  /** 
   * @param {number} num
   * @return {void}
   */
  SmallestInfiniteSet.prototype.addBack = function(num) {
      if(!this.already.has(num)){
          this.heap.add(num)
          this.already.add(num)
      }
  };
  
   
   // Your SmallestInfiniteSet object will be instantiated and called as such:
    var obj = new SmallestInfiniteSet()
    let param_1 
    param_1 = obj.popSmallest()
    param_1 = obj.popSmallest()
    obj.addBack(2)
    param_1 = obj.popSmallest()
    param_1 = obj.popSmallest()
    param_1 = obj.popSmallest()
   