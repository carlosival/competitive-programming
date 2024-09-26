/*
Question: Given two sorted arrays, find the number of elements in common. The arrays are the same length
and each has all distinct elements.
Let's start with a good example. We'll underline the elements in common.

A: 13 27 35 40 49 55 59
B: 17 35 39 40 55 58 60
*/

function common(arrA, arrB){

const  hashTable = new Map();
let count_commons = 0;
arrA.forEach(element => {
    hashTable.set(element,0)
});

arrB.forEach(element => {
    if(hashTable.has(element) && hashTable.get(element) === 0)
    count_commons++;
    let value = hashTable.get(element) + 1
        hashTable.set(element, value)
});
 return count_commons
}

const arrA = [13, 27, 35, 40, 49, 55, 59]
const arrB = [17, 35, 39, 40, 55, 58, 60]

const c = common(arrA,arrB)

console.log(c)