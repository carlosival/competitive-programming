/**
 * @param {number[]} temperatures
 * @return {number[]}
 */
var dailyTemperatures = function(temperatures) {
    return monotonicStack(temperatures)
};


function monotonicStack(arr){

const result = Array(arr.length).fill(0)
const stack = []
arr.forEach((value, index)=>{
while(stack.length > 0 && stack[stack.length-1].value < value){
    let elem = stack.pop()
    result[elem.index] = index - elem.index
}
stack.push({index,value}) 

})

return result;
}

const temperatures = [73,74,75,71,69,72,76,73]
const result = dailyTemperatures(temperatures)