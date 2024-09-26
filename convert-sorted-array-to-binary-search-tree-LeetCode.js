
 // Definition for a binary tree node.
  class TreeNode {
  constructor(val, left, right) {
    this.val = (val === undefined ? 0 : val);
    this.left = (left === undefined ? null : left);
    this.right = (right === undefined ? null : right);
  }
}
 

function buildBinarySearchTree(start, end, sortedArr){
  if(start > end){ 
          return null; 
 }


  const mid = Math.floor((start+end)/2)
  let node = new TreeNode(sortedArr[mid])
  
  node.left =  buildBinarySearchTree(start,mid-1,sortedArr);
  node.right =  buildBinarySearchTree(mid+1,end,sortedArr);
  
  return node;
}

/**
 * @param {number[]} nums
 * @return {TreeNode}
 */
var sortedArrayToBST = function(nums) {
   return buildBinarySearchTree(0,nums.length-1,nums)
};


const array = [-10,-3,0,5,9];
const result = buildBinarySearchTree(0,array.length-1,array);
console.log(result)