import { Queue } from "/home/carlos/Documents/CompetitivePrograming/Queue/Queue.js";

export class TreeNode {
    constructor(val, left, right) {
        this.val = (val === undefined ? 0 : val);
        this.left = (left === undefined ? null : left);
        this.right = (right === undefined ? null : right);
    }
}

export class BinaryTree {
    constructor() {
        this.root = null;
    }

    // Cambiar la representacion del arreglo
    createTreeFromArray(arr){
       
      const queue = new Queue()
      const root = new TreeNode(arr[0])
      queue.enqueue(root)
      let left = null
      let right = null
      let node = null
       for(let i = 1; i < arr.length; i+=2){
         if(arr[i] !== null) { left = new TreeNode(arr[i])}else{ left = null}
         if(arr[i+1] !== null) { right = new TreeNode(arr[i+1])}else{ right = null}
         node = queue.dequeue()
         node.val.left = left
         node.val.right = right
         if(left) queue.enqueue(left)
         if(right) queue.enqueue(right)

      }
        
      return root
    }
}

let arr = [3,5,1,6,2,0,8,null,null,7,4]

const btree = new BinaryTree().createTreeFromArray(arr)
