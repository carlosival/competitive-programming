/**
 * @param {string} s
 * @param {number} k
 * @return {string}
 */
function swap(l,r,arr){
    let tmp = arr[l];
    arr[l] = arr[r];
    arr[r] = tmp;
  }
  
  var reverseStr = function(s, k) {
      let left = 0
      let right = 0
      let arr = [...s]
      let cant = 0;
  
      for(let i = 0; i< arr.length; i++){
          left = i
          right = i
          cant = 1
          while(cant < k && right < arr.length){
              cant++;
              right++;
          }
          while(left < right){
                  swap(left,right,arr)
                  left++;
                  right--;
          }
          i=i+(2*k)-1
      }
   return arr.join('')
  };00


çḱjhgfffspconst s = "abcdefg"
const res = reverseStr(s,2)

console.log(res)