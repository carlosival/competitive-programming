/**
 * @param {number} a
 * @param {number} b
 * @param {number} c
 * @return {number}
 */
var minFlips = function(a, b, c) {
    
    let count = 0

    for(let i = 0; i < 31; i++){
        let bita =  (a & (1 << (i))) >> (i) 
        let bitb =  (b & (1 << (i))) >> (i)
        let bitc =  (c & (1 << (i))) >> (i)  

        if(bita !== bitb  && bitc === 0){
            count+=1
        }else if(bita === 1 && bita === bitb && bitc == 0){
            count+=2
        }else if(bita === 0 && bita === bitb && bitc === 1){
            count+=1
        }
    }

    
    return count
};

const a = 2; 
const b = 6; 
const c = 5;

const res = minFlips(a,b,c)

console.log(res)