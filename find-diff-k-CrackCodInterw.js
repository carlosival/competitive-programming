/*
Given an array of distinct integer values, count the number of pairs of integers that
have difference k. For example, given the array {1, 7, 5, 9, 2, 12, 3} and the difference
k = 2, there are four pairs with difference 2: (1, 3), (3, 5), (5, 7), (7, 9) .
*/

function pair_with_diff(arrA, diff){

const  hashTable = new Map();
let count_pair_with_diff = 0;
arrA.forEach(element => {
    hashTable.set(element-diff,element)
});

arrA.forEach(element => {
    if(hashTable.has(element) ){
    count_pair_with_diff++;
    console.log("(" + element.toString() + "," + hashTable.get(element).toString() + ")")   
    }
});
 return count_pair_with_diff
}

const arrA = [1, 7, 5, 9, 2, 12, 3]
const diff = 2

const res = pair_with_diff(arrA,diff)

console.log(res)