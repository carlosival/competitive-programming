class TreeNode {
    constructor(val, left, right) {
        this.val = (val === undefined ? 0 : val);
        this.left = (left === undefined ? null : left);
        this.right = (right === undefined ? null : right);
    }
}

class BinaryTree {
    constructor() {
        this.root = null;
    }

    parent(i){
        if(i==0){ // if index is 0 is the element root, do not have parent
          return -1;
        }
         return Math.floor((i-1)/2)
      
      }  
      
    leftchild(i,size){
        
        return 2*i+1 < size? 2*i+1: -1 ;
      
      } 
      
    rightchild(i,size){
        return 2*i+2 < size? 2*i+2: -1;
      
      } 
    
    createTreeFromArray(arr){
        let treenodeList = []
        let indexl = 0;
        let indexr = 0;
        let parent = null;
        let rchild = null;
        let lchild = null;
        for(let i = 0; i < arr.length; i++){
          parent = i===0? new TreeNode(arr[i]): treenodeList[i]  
          indexr = this.rightchild(i, arr.length)
          indexl = this.leftchild(i, arr.length)
          rchild = indexr!==-1 && arr[indexr] !== null? new TreeNode(arr[indexr]) : null
          lchild = indexl!==-1 && arr[indexl] !== null?  new TreeNode(arr[indexl]) : null
          if(parent){parent.left = lchild;}
          if(parent){parent.right = rchild;}
          treenodeList[i] = parent;
          if(indexr !== -1){treenodeList[indexr] = rchild;}
          if(indexl !== -1){treenodeList[indexl] = lchild; }
          
        }
    
        this.root = treenodeList[0];
        return treenodeList[0];
        
    }
}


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
 * @param {number} targetSum
 * @return {number[][]}
 */
var pathSum = function(root, targetSum) {
    const sum = {sum:0};
    const path = [];
    const sol = [];
    paths(root,sol,path,targetSum,sum)
    return sol
};

function isLeaf(root){
 return root &&
        root.left === null &&
        root.right === null    
}

function paths(root,sol,path,target,sum){
    if(root === null){
         return;
    }
    
    path.push(root.val)
    sum.sum = sum.sum + root.val
    if(isLeaf(root) ){
        if(sum.sum === target) sol.push(path)
        
    }else{
        if(root.left !== null) paths(root.left,sol,path,target,sum)
        if(root.right !== null) paths(root.right,sol,path,target,sum)
    }
    let elem = path.pop();
    sum.sum = sum.sum - elem
}

const root1 = [5,4,8,11,null,13,4,7,2,null,null,5,1]
const targetSum = 22
const Btree = new BinaryTree().createTreeFromArray(root1) // Hya un bug en la funcion de crear
const res = pathSum(Btree,targetSum)