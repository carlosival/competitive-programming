// https://www.tutorialspoint.com/find-all-the-subarrays-of-a-given-array-in-java

function generateSubArray(arr){
    const sol = []
    let tmp = []
 for(let i = 0; i < arr.length; i++){
    tmp = []
    for(let j = i;j < arr.length;j++){
        tmp.push(arr[j])
        // copy the array from i to j, 
        //there are several ways it can be accomplished
        //sol.push([...tmp]) 
        sol.push(JSON.parse(JSON.stringify(tmp)))   
    }
}
return sol
}


function generateSubArraySum(arr){
    const sol = []
    let tmp = []
    const PrefixSumMap = new Map()
    let subArrayPrefixSum = 0
 for(let i = 0; i < arr.length; i++){
    tmp = []
    subArraySum = 0
    for(let j = i;j < arr.length;j++){
        tmp.push(arr[j])
        subArrayPrefixSum += arr[j]
        // copy the array from i to j, 
        //there are several ways it can be accomplished
        //sol.push([...tmp]) 
        sol.push({subarray:JSON.parse(JSON.stringify(tmp)),subArraySum})   
    }
}
return sol
}

const res = generateSubArraySum([1,2,3,4]);
console.log(res)