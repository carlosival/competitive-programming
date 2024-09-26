/**
 * @param {string[]} nums
 * @return {string}
 */
var findDifferentBinaryString = function(nums) {
    let max = Math.pow(2,nums[0].length)
    const set = new Set()
    
    for(let binary of nums){
        set.add(convertBinaryStringToNum(binary))
    }


    for(let i=0; i < max;i++){
      if(!set.has(i)) return convertPlusNumtoBinary(i,nums)
    }
};


function convertBinaryStringToNum(str){
 let num = 0;
 for(let i = str.length-1,pw = 0; i >-1 ; pw++,i--){
   if(Number(str[i])){
       num+= Math.pow(2,pw)
   }
 }

 return num
}

function convertPlusNumtoBinary(num, nums){
    if(num === 0) return nums.map(ele => 0).join('')
    let convert = num.toString(2)
    let preZeros = ``
    for(let i = 0; i < nums.length - convert.length;i++){
      preZeros = `${preZeros}0`
    }
    return `${preZeros}${convert}`;
}

const nums = ["00","10"]
const res = findDifferentBinaryString(nums)