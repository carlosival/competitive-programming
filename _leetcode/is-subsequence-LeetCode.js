/**
 * @param {string} s
 * @param {string} t
 * @return {boolean}
 */
/**
 * @param {string} s
 * @param {string} t
 * @return {boolean}
 */
var isSubsequenceIterative = function(s, t) {
    if(s.length === 0 ) return true;
    if(s.length > t.length) return false;
    
    let index = 0;
   
    for(let i =0; i < t.length && index < s.length; i++){
        if( s[index] === t[i]){
            index++;
    }
}

  return index === s.length;
}




var isSub = function(s,sindex, t,tindex) {
  if(sindex === s.length){
       return true
  }

  if(tindex === t.length){
    return false
  }

  if(s[sindex] === t[tindex]){
    return isSub(s,++sindex,t,++tindex)
  }else{
    return isSub(s,sindex,t,++tindex)
  }

}


var isSubsequenceRecursive = function(s, t) {
  return isSub(s,0,t,0)
}

/**
 * @param {string} s
 * @param {string} t
 * @return {boolean}
 */
var isSubsequenceLongSolution = function(s, t) {
  if(s.length === 0 ) return true;
  if(s.length > t.length) return false;
  const map = new Map();
  return isSubsequenceHelper(s,t,"",0,map)
}

function isSubsequenceHelper(s,t,subOfT,index,already){
if(index > t.length){
 return false
}

if(s === subOfT){
return true
} 

if(subOfT.length < s.length && s[subOfT.length-1] === subOfT[subOfT.length-1]){

let pick = already.has(`${subOfT}${t[index]}`)?  already.get(`${subOfT}${t[index]}`) : isSubsequenceHelper(s,t,`${subOfT}${t[index]}`,index+1,already) 
already.set(`${subOfT}${t[index]}`,pick)
let nopick = false

if(!pick){
  
  nopick = already.has(subOfT)? already.get(subOfT) : isSubsequenceHelper(s,t,subOfT,index+1,already) 
  already.set(`${subOfT}${t[index]}`,nopick)
}

 
return pick || nopick

}else{
  return false
}

}


const s = "rjufvjafbxnbgriwgokdgqdqewn"
const t = "mjmqqjrmzkvhxlyruonekhhofpzzslupzojfuoztvzmmqvmlhgqxehojfowtrinbatjujaxekbcydldglkbxsqbbnrkhfdnpfbuaktupfftiljwpgglkjqunvithzlzpgikixqeuimmtbiskemplcvljqgvlzvnqxgedxqnznddkiujwhdefziydtquoudzxstpjjitmiimbjfgfjikkjycwgnpdxpeppsturjwkgnifinccvqzwlbmgpdaodzptyrjjkbqmgdrftfbwgimsmjpknuqtijrsnwvtytqqvookinzmkkkrkgwafohflvuedssukjgipgmypakhlckvizmqvycvbxhlljzejcaijqnfgobuhuiahtmxfzoplmmjfxtggwwxliplntkfuxjcnzcqsaagahbbneugiocexcfpszzomumfqpaiydssmihdoewahoswhlnpctjmkyufsvjlrflfiktndubnymenlmpyrhjxfdcq"

const res = isSubsequenceRecursive(s,t)

console.log(res)