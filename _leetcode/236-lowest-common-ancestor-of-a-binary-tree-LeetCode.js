import { BinaryTree, TreeNode } from "../Tree/BinaryTree.js";

/**
 * Definition for a binary tree node.
 * function TreeNode(val) {
 *     this.val = val;
 *     this.left = this.right = null;
 * }
 */
/**
 * @param {TreeNode} root
 * @param {TreeNode} p
 * @param {TreeNode} q
 * @return {TreeNode}
 */
var lowestCommonAncestor = function(root, p, q) {
    const pathtoq = []
    findNode(root,q.val,pathtoq)
    const pathtop = []
    findNode(root,p.val,pathtop)
    let lowestPos = -1

     let i = 0;
     while(pathtoq[i] === pathtop[i]){
        i++
     }
     lowestPos = i-1

     if(lowestPos === -1) return pathtoq[0]
     
     return pathtoq[lowestPos]
};

function findNode(root,val,path){

if(!root) return false;

path.push(root.val)

if(root.val === val){
    return true
}

if(findNode(root.left,val,path) || findNode(root.right,val,path)){
 return true
}else{
 path.pop()
 return false
}

}


const arr = [3,5,1,6,2,0,8,null,null,7,4]

const binaryTree = new BinaryTree().createTreeFromArray(arr)

const res = lowestCommonAncestor(binaryTree,new TreeNode(5),new TreeNode(4))