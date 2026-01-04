/**
 * @param {string[]} strs
 * @return {number}
 */
var minDeletionSize = function(strs) {
    
    let cant_not_sorted = 0;

    for (let col = 0; col < strs[0].length; col++) {

        let parada = false;
        let row = 0;
        while(row < strs.length-1 && !parada){
            let current = strs[row][col];
            let next = strs[row+1][col]
            if(current  > next){
                parada = true;
            }
            row++;
        }

        if(parada){
            cant_not_sorted++;
        }
        
    }
    return cant_not_sorted;
};

let strs = ["cba","daf","ghi"];
let res = minDeletionSize(strs);

console.log(res)