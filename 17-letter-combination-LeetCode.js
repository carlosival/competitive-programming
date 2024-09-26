/**
 * @param {string} digits
 * @return {string[]}
 */
var letterCombinations = function(digits) {
    let map = new Map();
    map.set("2",["a","b","c"])
    map.set("3",["d","e","f"])
    map.set("4",["g","h","i"])
    map.set("5",["j","k","l"])
    map.set("6",["m","n","o"])
    map.set("7",["p","q","r","s"])
    map.set("8",["t","u","v"])
    map.set("9",["w","x","y","z"])
    
    const combinations = []
    letterCombinationsHelper(0,digits,map,[],combinations)
    return combinations
};


function letterCombinationsHelper(idxdigit,digits,map,combination,combinations){
 if(combination.length === digits.length){
     if(combination.length > 0){
     combinations.push(combination.join(''))
     }
     return
 }else{
     for(let i = idxdigit; i < digits.length;i++){
        let letters = map.get(digits[i])
        for(let j = 0; j < letters.length; j++){
           combination.push(letters[j])
           letterCombinationsHelper(i+1,digits,map,combination,combinations)
           combination.pop()
        }
     }
     
 }
}

const digits = "23"
const res = letterCombinations(digits)
console.log(res)