/**
 * @param {number[]} nums
 * @return {number}
 */
function numIdenticalPairs(nums) {
    
let cant = 0;
let map = new Map();

for(const element of nums){
    if(!map.has(element)){
        map.set(element,1)
    }else{
        cant += map.get(element);
        map.set(element, map.get(element) + 1)
    }
}

return cant;
};

const nums = [1,1,1,1]
 const res = numIdenticalPairs(nums)

 console.log(res)