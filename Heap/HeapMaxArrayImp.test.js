import { describe, it } from "node:test"
import assert from "node:assert"
import { Heap } from "./HeapMaxArrayImp.js"

var compareMax = function(a,b) {  
  if(a-b > 0) return true;
  return false;
}

var _leftchild = function(i,size){     
  return 2*i+1 < size? 2*i+1: -1;
}; 

var _rightchild = function(i,size){
  return 2*i+2 < size? 2*i+2: -1;
};
var checkHeapMax = function(heap){

  // starting at root check condition between parent and childs
  for(let i = 0; i < heap.length; i++){
    let parent = heap[i]
    let left = heap[_leftchild(i,heap.length)]
    let right = heap[_rightchild(i,heap.length)]
    if((left && right) && (parent < left || parent < right)){ // if not condition return false
      return false;
    }
  }
  return true;
}


describe('Heap', () => {
  it('check Heap', () => {
    
  const simpleMaxheap = checkHeapMax([3,2,1])
  const simpleMaxheapEqual = checkHeapMax([3,3,3])
  const notMaxheap = checkHeapMax([2,3,1])

    assert.strictEqual(simpleMaxheap, true)
    assert.strictEqual(simpleMaxheapEqual, true)
    assert.strictEqual(notMaxheap, false)

  });

  it('check Heap Class', ()=>{
    const heap = new Heap(compareMax,[1,2,3])
    heap.heapify();
    const simpleMaxheap = checkHeapMax(heap.heap)
    assert.strictEqual(simpleMaxheap, true)
  })

  describe('Add Heap',() =>{
    it('Add To One Elment to heap')
    it('Add To Create Heap from Array')
  })

  describe('Delete',() =>{
    it('Delete One',()=>{})
    it('Delete All',()=>{})
  })

}); 
