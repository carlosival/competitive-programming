
function fromIndexToArray(start,end,ListOrig, ListDest){
   for(let i=start; i < end; i++){
    ListDest.push(ListOrig[i]);
   }
}

/** Merge two array of same size already sorted*/

function merge(listA, listB){
    
    let i = 0;
    let j = 0;

    let mergelist = []

    while( i < listA.length && j < listB.length){
        if(listA[i] <= listB[j]){
            mergelist.push(listA[i])
            i++;
        }else{
            mergelist.push(listB[j])
            j++;
        }      
    }

    fromIndexToArray(i,listA.length,listA,mergelist)
    fromIndexToArray(j,listB.length,listB,mergelist)

    return mergelist;
}

function mergeSort(unorderedList) {
 if( unorderedList.length > 1){

 let half_number = Math.floor(unorderedList.length / 2)

 let rigth_half = []
 let left_half = []
 fromIndexToArray(0, half_number,unorderedList,left_half)
 fromIndexToArray(half_number, unorderedList.length,unorderedList,rigth_half)
  
 let a = mergeSort(left_half)
 let b = mergeSort(rigth_half)
 return merge(a, b)

}
 return unorderedList;
}

lista = [8,7,6,1,0,9,2];
let ordererlist= mergeSort(lista);
console.log(ordererlist)  

  /* console.log(merge([8], [6,7,9]))  */