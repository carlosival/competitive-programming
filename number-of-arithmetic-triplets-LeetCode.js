/**
 * @param {number[]} nums
 * @param {number} diff
 * @return {number}
 */
var arithmeticTriplets = function(nums, diff) {
    let map = new Map(nums.map((value) => [value,value]))
    let num = 0;
    nums.forEach(elem => {
        if(map.has(elem + diff) && map.has(elem + 2*diff)){
            num++;
        }
    })

    return num
};

var arithmeticTriplets1 = function(nums, diff) {

    let map = new Map()
    let num = 0;
    nums.forEach(elem => {
        map.set(elem,elem)
        if(map.has(elem - diff) && map.has(elem - 2*diff)){
            num++;
        }
    })

    return num
};

const nums = [0,1,4,6,7,10]; const diff = 3
console.time('start')
const res = arithmeticTriplets1(nums, diff)
console.timeEnd('start')


console.log(res)