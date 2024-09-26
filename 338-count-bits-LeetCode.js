/**
 * @param {number} n
 * @return {number[]}
 */
var countBits = function(n) {
    const list = [0]
    
    for(let i = 1; i <= n; i++){
       let section = Math.floor(Math.log2(i))
       let cant = Math.pow(2,section)
       let pos = i - cant
       list[i] = 1 + list[pos] 
    }
     return list
};

const n = 5;

const res = countBits(n)

console.log(res)
    