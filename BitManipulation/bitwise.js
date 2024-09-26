import assert from "node:assert"

function countOnes(num){
    
    let count = 0;

    for( let i = 0; i < 31; i++){
        if(num & (1 << i)) count++
    }

    return count
}

function countBits(num){

    let count = 0;
    let number = num // this would give rightmost bit of num. I don't fully understand why
    

    while(number != 0){
        number &= (number-1)
        count++
    }

    return count
}

/**
 * Not aplicable to javascript bitwise operator work far away from hardware
 * 
 * @param {} num 
 * @returns 
 */
function countOneAvoidOverflow(num){
    
    let count = 0;

    for( let i = 31; i > -1; i--){
        if((num >> i) & 1 ) count++
    }

    return count
}

function printbinary(num){
   let str = num > 0? '0' : '1';
   for(let i = 30; i > -1; i--){
    if( (num >> i) & 1){
        str = `${str}${1}`;
    }else{
        str = `${str}${0}`;
    }
   }

   return str;
}
/**
 * Array length is below 32 bit overflow
 * 
 * @param {*} arr 
 * @param {*} target 
 *
 */
function existSubsetEqualTarget(arr,target){

    const n = arr.length

    for(let mask = 0; mask < (1 << n); mask++){
        let subsetSum = 0
        for(let i = 0; i < n; i++){
          if(mask & (1 << i)){ // if my mask have some bit turn on sum arr in position
           subsetSum += arr[i]
          }
        }
        if(subsetSum === target){
            console.log('YES')
            return
        }
    }
   return console.log('NO')
}

function getSum(p, q)
{
    let carry=0, result =0;
    for(let i=0; i<32; i++)
    {
        let n1 = (p & (1<<(i)))>>(i); //find the nth bit of p
        let n2 = (q & (1<<(i)))>>(i); //find the nth bit of q

        let s = n1 ^ n2 ^ carry; //sum of bits
        carry = (carry==0) ? (n1&n2): (n1 | n2); //calculate the carry for next step
        result = result | (s<<(i)); //calculate resultant bit
    }

    return result;
}


const res = countBits(1)
console.log(res)


