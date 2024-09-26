
function permutehelper(nums,permutation,res){
    if(nums.length === 0){
        res.push([...permutation])
    }else{
        for(let i = 0; i < nums.length; i++){
            // chosee a value
            let choosen = nums.splice(i,1)[0];
            // add to permutation array
            permutation.push(choosen)
            permutehelper(nums, permutation,res)
            // unchoose the selection
            let unchoosen = permutation.pop();
            nums.splice(i,0,unchoosen)

        }
    }
}



/**
 * @param {number[]} nums
 * @return {number[][]}
 */
 var permute = function(nums) {
    let res = []
    permutehelper(nums,[],res)
    return res;
};

const res = permute([1,2,3])