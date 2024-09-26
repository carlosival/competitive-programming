// Solve in LeetCode


function frecuency(arr){
    const map = new Map();
     for(elem of arr){
        if( map.has(elem)){
          map.set(elem,(map.get(elem)+1))
        }else{
          map.set(elem,1)
        }

     }

    return map
}


/**
 * @param {string} word1
 * @param {string} word2
 * @return {boolean}
 */
var closeStrings = function(word1, word2) {
    let word1frec = frecuency(word1);
    let word2frec = frecuency(word2);
    let countfrecword1 = frecuency(Array.from(word1frec.values()))
    let countfrecword2 = frecuency(Array.from(word2frec.values()))
    
     return 
    
};

const word1 = "cabbba"; 
const word2 = "abbccc";

const res = closeStrings(word1,word2)