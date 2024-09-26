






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
 * @param {TreeNode} root1
 * @param {TreeNode} root2
 * @return {boolean}
 */
var leafSimilar = function(root1, root2) {
    const arr1 =[]
    const arr2 =[]
    const leafList1 = leafList(arr1,root1)
    const leafList2 = leafList(arr2,root2)

     const max = Math.max(arr1.length,arr2.length)

     let i = 0
     while(i < max){
         if(arr1[i] !== arr2[i]) return false
         i++
     }
     return true
};
 
function leafList(res,node){
    if(node === null){
        return;
    }
    else if(isLeaf(node)){
        res.push(node.val)
    }else{
      leafList(res,node.left)
      leafList(res,node.right)
    }

}

function isLeaf(root){
    return root !== null && root.left === null && root.right === null
}

const root1 = [1,2]
const root2 = [2,2]
const Btree1 = new BinaryTree().createTreeFromArray(root1)
const Btree2 = new BinaryTree().createTreeFromArray(root2)
const res = leafSimilar(Btree1,Btree2)