import { Queue } from "../Queue/Queue.js";
import { BinaryTree } from "../Tree/BinaryTree.js";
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
 * @return {number[]}
 */
var rightSideView = function(root) {
    if(!root) return []
    const sideView = []
    const queue = new Queue()
    queue.enqueue(root)
    let process = 1
    let node = null
    while(!queue.isEmpty()){
        //Process the amount in Level
        for(let i = 1; i <= process; i++){
          node = queue.dequeue().val
          if(node.left !== null) queue.enqueue(node.left)
          if(node.right !== null) queue.enqueue(node.right)
          if(i === process) sideView.push(node.val)
        }    

        process = queue.size
    }
  return sideView
};

const arr = [1,2,3,null,5,null,4]
const binaryTree = new BinaryTree().createTreeFromArray(arr)
const res = rightSideView(binaryTree)