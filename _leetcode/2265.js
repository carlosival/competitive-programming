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
var averageOfSubtree = function(root) {
    const info = averageOfSubtreeCal(root)

    return info.cant
};

var averageOfSubtreeCal = function(root){

    if(!root){
        return {cant:0, sum:0,count:0}
    }

    
    let left = averageOfSubtreeCal(root.left) 
    let right = averageOfSubtreeCal(root.right)

    let sum = left.sum + right.sum + root.val
    let count = left.count + right.count + 1
    let avg = Math.floor(sum/count)
    let cant = left.cant + right.cant
    if(avg === root.val) cant += 1
    
    
    return {
        cant,
        sum,
        count
    }
}

const arr = [4,8,5,0,1,null,6]
const binaryTree = new BinaryTree().createTreeFromArray(arr)
const res = averageOfSubtree(binaryTree)
