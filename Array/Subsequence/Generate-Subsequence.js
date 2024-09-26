
function generateSubsequence(str){

    const sol = [];
    generateSubsequenceHelper(str,0,"",sol)
    return sol
}


function generateSubsequenceHelper(str,index,subseq,sol){
 if(index === str.length){
    console.log("this is a subsequence:",subseq)
    sol.push(subseq)
    return;
 }
  
 generateSubsequenceHelper(str,index+1,`${subseq}${str[index]}`,sol)
 generateSubsequenceHelper(str,index+1,subseq,sol)

}

const str = "ABC"
const sol = generateSubsequence(str)