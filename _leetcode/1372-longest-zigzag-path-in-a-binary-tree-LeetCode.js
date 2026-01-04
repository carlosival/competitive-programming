import {BinaryTree} from '../Tree/BinaryTree.js'

/**
 * Definition for a binary tree node.
 * function TreeNode(val, left, right) {
 *     this.val = (val===undefined ? 0 : val)
 *     this.left = (left===undefined ? null : left)
 *     this.right = (right===undefined ? null : right)
 * }
 */
/**
 * @param {TreeNode} root
 * @return {number}
 */
var longestZigZag = function(root) {
    const max = { 
        max:0
    }
    longestZigZagHelper(root,true,0,max)
    longestZigZagHelper(root,false,0,max)
    return max.max
};


function longestZigZagHelper(root,left,count,max){

if(!root){
    max.max = Math.max(max.max, count-1)
    return 
}
  count++ 
  
  if(left){
    longestZigZagHelper(root.left,!left,count,max)
    longestZigZagHelper(root.right,!left,0,max)
      
  }else{
    longestZigZagHelper(root.right,!left,count,max)
    longestZigZagHelper(root.left,!left,0,max)      
  }
}

const arr = [1,null,2,3,4,null,null,null,5]

const binaryTree = new BinaryTree().createTreeFromArray(arr)

const res = longestZigZag(binaryTree)