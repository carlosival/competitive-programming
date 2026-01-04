// Hpw to reverse in place with auxialiry buffer
function swap(l,r,arr){
  let tmp = arr[l];
  arr[l] = arr[r];
  arr[r] = tmp;
}
var reverseWords1 = function(s) {

    let left = 0
    let right = 0;
    let arr =[...s]
    for(let i = 0; i < arr.length; i++){
        if(arr[i] === ' ' ){
            right = i-1
            while(left < right){
                swap(left,right,arr)
                left++;
                right--;
            }
            left = i+1;
        }
    }
    // handle last word
    right = arr.length-1
            while(left < right){
                swap(left,right,arr)
                left++;
                right--;
            }

            return arr.join('')
}

/**
 * @param {string} s
 * @return {string}
 */
var reverseWords = function(s) {
    let buffer = []
    let result = []

    for(let i = 0;i < s.length;i++){
        if( s[i] !== ' '){
            buffer.push(s[i])
        }else{
            for(let j = buffer.length-1; j > -1; j--){
                result.push(buffer[j])
            }
            result.push(' ')
            buffer = []
        }
    }

    for(let j = buffer.length-1; j > -1; j--){
        result.push(buffer[j])
    }

      return  result.join('')
    
};

const s = "Let's take LeetCode contest"

const res = reverseWords1(s)

console.log(res)