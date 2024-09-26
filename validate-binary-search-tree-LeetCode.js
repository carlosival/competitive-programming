
 // Definition for a binary tree node.
 class TreeNode {
    constructor(val, left, right) {
        this.val = (val === undefined ? 0 : val);
        this.left = (left === undefined ? null : left);
        this.right = (right === undefined ? null : right);
    }
}

/**
 * @param {TreeNode} root
 * @return {boolean}
 */
function isValidBST(root,lower,upper) {
    
    if(root === null ){
        return true;
    }
        
    // analizo si el nodo esta en el upper and lower

    if(lower !== null && root.val <= lower.val){
        return false;
    }

    if(upper !== null && root.val >= upper.val){
        return false;
    }   


    let left  = isValidBST(root.left,lower,root)
    let right = isValidBST(root.right,root,upper)

    return left && right
 
};

function parent_(i){
    if(i==0){ // if index is 0 is the element root, do not have parent
      return -1;
    }
     return Math.floor((i-1)/2)
  
  }  
  
  function leftchild(i,size){
    
    return 2*i+1 < size? 2*i+1: -1 ;
  
  } 
  
  function rightchild(i,size){
    return 2*i+2 < size? 2*i+2: -1;
  
  } 

function createTreeFromArray(arr){
    let treenodeList =[]
    let indexl = 0;
    let indexr = 0;
    let parent = null;
    let rchild = null;
    let lchild = null;
    for(let i = 0; i<arr.length; i++){
      parent = i===0? new TreeNode(arr[i]): treenodeList[i]  
      indexr = rightchild(i, arr.length)
      indexl = leftchild(i, arr.length)
      rchild = indexr!==-1 && arr[indexr] !== null? new TreeNode(arr[indexr]) : null
      lchild = indexl!==-1 && arr[indexl] !== null?  new TreeNode(arr[indexl]) : null
      if(parent){parent.left = lchild;}
      if(parent){parent.right = rchild;}
      treenodeList[i] = parent;
      if(indexr !== -1){treenodeList[indexr] = rchild;}
      if(indexl !== -1){treenodeList[indexl] = lchild; }
      
    }

    return treenodeList[0];
    
}




function isValidRule(root,upper,lower){
  
   return (upper === null || root.val < upper.val) && (lower === null || root.val > lower.val)
}
const array6 = [2,2,2]
const array = [2,1,3]
const array2 = [5,1,4,null,null,3,6]
const array3 = [5,4,6,null,null,3,7]
const array4 = [5,4,8,3,null,2,10]
const tree = createTreeFromArray(array6)

//const resValidaty = isValidatyRule(new TreeNode(1))


const res = isValidBST(tree,null,null)

console.log(res)

