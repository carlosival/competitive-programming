function isVowel(char){

    let obj = {
                'A':'A',
                'E':'A',
                'I':'A',
                'O':'A',
                'U':'A',
                'a':'A',
                'e':'A',
                'i':'A',
                'o':'A',
                'u':'A'
    
              }

     return obj[char] !== undefined         
}


/**
 * @param {string} s
 * @return {string}
 */
var reverseVowels = function(s) {
    let i= 0;
    let j = s.length-1
    let arr = [...s]
    while(i < j){
      if(isVowel(arr[i]) && isVowel(arr[j])){
          let temp = arr[i]
          arr[i] = arr[j]
          arr[j] = temp
          i++
          j--
      }else if(isVowel(arr[i])){
          j--
      }else if(isVowel(arr[j])){
          i++
      }else{
          i++
          j--
      }
}
 return arr.join('')
};

const s = "hello"

const res = reverseVowels(s)

console.log(res)