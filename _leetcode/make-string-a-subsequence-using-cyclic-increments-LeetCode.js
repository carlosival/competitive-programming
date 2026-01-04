/**
 * @param {string} str1
 * @param {string} str2
 * @return {boolean}
 */

var rotate = function(letter){

    return letter === 'z' ? 97 : letter.charCodeAt(0) + 1
}


var canMakeSubsequence = function(str1, str2) {
    if(str2.length === 0 ) return true;
    if(str2.length > str1.length) return false;
    
    let index = 0;
   
    for(let i =0; i < str1.length && index < str2.length; i++){
        if( str2[index] === str1[i] || str2[index].charCodeAt(0) === rotate(str1[i])){
            index++;
    }
}

  return index === str2.length;

};

const str1 = "zc"
const str2 = "ad"

const res = canMakeSubsequence(str1,str2)

console.log(res)