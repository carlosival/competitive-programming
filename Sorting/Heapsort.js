
// try to use DRY don't repeat yourself

class Heap {

  /**
   * @param {function} compare
   * @param {array} [array]
   * 
   */
  constructor(compare, array ) {
    if (typeof compare !== 'function') {
      throw new Error('Heap constructor expects a compare function');
    }
    this._compare = compare;
    this.array = Array.isArray(array) ? array : [];
  }

  
swap(origin, dest){
  let tmp = this.array[origin];
  this.array[origin] = this.array[dest];
  this.array[dest] = tmp;
}

size(){
  return this.array.length;
}



parent_(i){
  if(i==0){ // if index is 0 is the element root, do not have parent
    return -1;
  }
   return Math.floor((i-1)/2)

}  

leftchild(i,size){
  
  return 2*i+1 < size? 2*i+1: -1;

} 

rightchild(i,size){
  return 2*i+2 < size? 2*i+2: -1;

}




}

class PriorityQueue{}



function swap(list, origin, dest){
    tmp = list[origin];
    list[origin] = list[dest];
    list[dest] = tmp;
}

function bubleupMax(heap, index){
  let parent_index = parent_(index);
  let parent_value = heap[parent_index];
   if(parent_index < 0 || parent_value >= heap[index]){
     return 
   }
   // swap and bubleup
   swap(heap, parent_index, index )
  return bubleupMax(heap, parent_index)
}

function maximo(heap,index,left,right){
 let array = [heap[index],heap[left],heap[right]]
 let pos = array.reduce((acc,current,index,list)=>{ 
  if (current > list[acc]){
    return index
  }else{
    return acc
  } 
 }, 0)
 return pos
}

function bubledownMax(heap,size,index){
  let left = leftchild(index,size);
  let right = rightchild(index,size);
  if(left==-1 && right==-1){ // It is leaf node
    return;
  }
  
  let pos = maximo(heap,index,left,right);
  if( pos=== 0)
     return;
  if( pos === 1){
    swap(heap,index,left)
    return bubledownMax(heap,size,left) 
  }
  if( pos === 2){
    swap(heap,index,right)
    return bubledownMax(heap,size,left)
  }
  return;
}

function parent_(i){
  if(i==0){ // if index is 0 is the element root, do not have parent
    return -1;
  }
   return Math.floor((i-1)/2)

}  

function leftchild(i,size){
  
  return 2*i+1 < size? 2*i+1: -1 ;

} 

function rightchild(i,size){
  return 2*i+2 < size? 2*i+2: -1;

} 



function deleteHeap(heap,size){
  // Se cambia el primero por el ultimo
  swap(heap, 0, size-1)
  // se elimina el reduce el size de el Heap
  size-=1;
  // se procede a corregir el heap de arriba hacia abajo
  bubledownMax(heap,size,0);
  return heap[size];
}
 
/* Bottom-up */
function addHeap(heap,elem){
 
  heap.push(elem);
  bubleupMax(heap, heap.length-1);
}

function createHeap(array){
  let heap = [];
  array.forEach(element => {
    addHeap(heap,element)
  });

  return heap
}
/* Create a Heap starting from last element of array BubleDown*/
function heapify(array){
   for(let i = array.length-1; i >= 0; i--){
     bubledown(array,array.length,i)
   }

  return array
}

function deleteAllHeap(heap){
   const sorted = []
   let size = heap.length;

   while(size > 0){
    deleted = deleteHeap(heap,size)
    sorted.push(deleted);
    size--;
   }
  return sorted;
}

 
const heap = [40,50,60]
const array = [10,20,15,30,40] 
const array1 = [10,20,15,30,40]
heapify(array1) 
console.log(array1)
/* const createdheap = createHeap(array)
const sortedarray = deleteAllHeap(createdheap)
console.log(sortedarray) */
//console.log(heap[parent_(4)])
//console.log(heap[leftchild(1,3)])
//console.log(heap[rightchild(1,3)]) 

//addHeap(heap,heap.length,6)
//bubledownMax(heap, heap.length, 0);
//console.log(heap)

