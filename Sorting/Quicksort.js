/*
The key process in quickSort is a partition(). The target of partitions is, given an array and an element x of an array as the pivot, put x at its correct position in a sorted array and put all smaller elements (smaller than x) before x, and put all greater elements (greater than x) after x. All this should be done in linear time.
*/
function swap(list, origin, dest){
    tmp = list[origin];
    list[origin] = list[dest];
    list[dest] = tmp;
  }
  
  function partition(list, start, end){
    
  pivot = list[end];
  pointerpipos = start
    
    for(i= start; i < end; i++ ){
      if(list[i] < pivot){
        //swap elemnt
        swap(list, i, pointerpipos); 
        pointerpipos++;
      }
    }
    swap(list,end,pointerpipos)
    return pointerpipos;
  }
  
  function quicksort(list, start, end){
    if (start < end){
      piv = partition(list, start, end);
      quicksort(list,piv+1, end)
      quicksort(list,start, piv-1)
    }
  
  }
  
  
  lista = [8,7,6,1,0,9,2];
  quicksort(lista, 0, lista.length-1);
  console.log(lista)