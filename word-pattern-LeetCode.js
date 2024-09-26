/**
 * @param {string} pattern
 * @param {string} s
 * @return {boolean}
 */
var wordPattern = function(pattern, s) {
    
const words = s.split(' ');
const dictPatternToWords = {};
const dictWordsToPattern = {};

if(words.length !== pattern.length){
    return false;
}

for(let i = 0; i < pattern.length; i++){

    if(!dictPatternToWords[pattern[i]] && !dictWordsToPattern[words[i]]){
        dictPatternToWords[pattern[i]] = words[i];
        dictWordsToPattern[words[i]] = pattern[i];
    }else{
        if(dictPatternToWords[pattern[i]] !== words[i] || dictWordsToPattern[words[i]] !== pattern[i]){ // If don't macth the word with partner or the word is already taken return false
            return false;
        }
    }
}
  return true;
};

const patternfalse = "abba"; 
const sfalse = "dog cat cat fish";

const patterntrue = "abba"; 
const strue = "dog cat cat dog";

const pattern ="abba"
const s = "dog dog dog dog"
const res = wordPattern(pattern, s)
console.log(res)