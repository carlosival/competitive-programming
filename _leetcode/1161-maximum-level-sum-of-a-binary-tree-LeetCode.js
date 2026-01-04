import { BinaryTree } from "../Tree/BinaryTree.js"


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
var maxLevelSum = function(root) {
    const queue = []
    queue.push(root)
    let process = 1
    let node = null
    let maximun = null
    let sum = 0
    let level = 0;
    let res = {maximun,level}
    while(queue.length > 0){
        //Process the amount in Level
        sum = 0
        level++;
        for(let i = 1; i <= process; i++){
          node = queue.shift()
          sum += node.val
          if(node.left !== null) queue.push(node.left)
          if(node.right !== null) queue.push(node.right)
          
        }    
        if(res.maximun === null || res.maximun < sum){
           res.maximun = sum
           res.level = level
        }
        process = queue.length
    }
  return res.level
};

const arr = [-1,-1,1,0,0]
const binaryTree = new BinaryTree().createTreeFromArray(arr)
const res = maxLevelSum(binaryTree)