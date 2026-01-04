/**
 * @param {string} text1
 * @param {string} text2
 * @return {number}
 */
var longestCommonSubsequence = function(text1, text2) {
    const rows = text1.length;
    const columns = text2.length;
    const memo = Array.from({ length: rows }, () => 
               new Array(columns).fill(undefined));
    return longestHelper(0,0,text1,text2,memo)
};

/**
 * @param {string} text1
 * @param {string} text2
 * @return {memo[text1.length][text2.length]}
 */

function longestHelper(i,j,text1,text2,memo){

 if(i === text1.length || j === text2.length){
    return 0
 }

 if(text1[i] === text2[j]){
   if(memo[i][j] === undefined){
    memo[i][j] = 1 + longestHelper(i+1,j+1,text1,text2,memo)
   }
    return memo[i][j]
 }else{
    if(memo[i+1][j] === undefined){
        memo[i+1][j] = longestHelper(i+1,j,text1,text2,memo)
    }
    if(memo[i][j+1] === undefined){
        memo[i][j+1] = longestHelper(i,j+1,text1,text2,memo)
    }
    memo[i][j] = Math.max(memo[i+1][j],memo[i][j+1])
    return memo[i][j]
 }

}


const text1 = "abcde"
const text2 = "ace"

const res = longestCommonSubsequence(text1,text2)

console.log(res)
