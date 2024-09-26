/**
 * @param {number} k
 * @param {number} n
 * @return {number[][]}
 */
var combinationSum3 = function(k, n) {
    const res = [];
    combinationHelper(1,k,n,0,[],res);
    return res;
};

function combinationHelper(idx,k,n,sum,comb,res){
 if(comb.length === k ){
    if(sum === n) res.push([...comb])
    return;
 }else{
     for(let i = idx; i < 10; i++){
        if(sum+i <= n){ 
        comb.push(i)
        combinationHelper(i+1,k,n,sum+i,comb,res)
        comb.pop()
        }else{
            return
        }
     }
 }
}

const k = 4
const n = 1
const res = combinationSum3(k,n)
console.log(res)