

function mayority(arr){

    let m = arr[0];
    let c = 1;

    for(let i = 1; i < arr.length; i++){
       if(m === arr[i]){
        c++;
       }else{
        c--
       } 
       if(c===0){
        c = 1;
        m = arr[i]
       }
    }

    return m;
}

function chekcMayority(arr,m){
 let count = 0;   
 arr.forEach(element => {
    if(element === m) count++;
 });   
 return count > arr.length/2;
}

function boyerMooreVoting(arr){
    let candidate = mayority(arr);
    return chekcMayority(arr, candidate)
}

const arr = [1,2,2,3,3,3]

let m = mayority(arr)
let c = chekcMayority(arr,3)
let b = boyerMooreVoting(arr)

console.log(m)
console.log(c)
console.log(b)