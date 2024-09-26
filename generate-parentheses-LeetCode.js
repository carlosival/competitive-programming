function generate(ans,sol,open,close,limit){
 if( sol.length === limit + limit){
    ans.push(sol.join(''))
 }else{
    
    
    for(let option = 0; option < 2; option++){
        let currOpen = open;
        let currClose = close;
        let paranthesis = '';
        
        if(option === 0){
         paranthesis = '('
         currOpen+=1
        }else{
         paranthesis = ')'
         currClose+=1
        }
        if(currOpen <= limit && currClose <= limit && currClose <= currOpen){
        sol.push(paranthesis) 
        generate(ans,sol,currOpen,currClose,limit)
        sol.pop()
        }
    }
 }
}


/**
 * @param {number} n
 * @return {string[]}
 */
var generateParenthesis = function(n) {
    const ans = []
     generate(ans,["("],1,0,n) 
    return ans
};

const n = 3
const res = generateParenthesis(n)
console.log(res)