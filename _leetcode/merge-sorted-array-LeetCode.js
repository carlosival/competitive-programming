/**
 * @param {number[]} nums1
 * @param {number} m
 * @param {number[]} nums2
 * @param {number} n
 * @return {void} Do not return anything, modify nums1 in-place instead.
 */

/*  
Success Details 
Runtime: 73 ms, faster than 84.15% of JavaScript online submissions for Merge Sorted Array.
Memory Usage: 41 MB, less than 99.97% of JavaScript online submissions for Merge Sorted Array. 
*/




 var merge = function(nums1, m, nums2, n) {
    
    

    let i= 0;
    let j = 0; 
     while(i < m+j && j < n){
         if( nums2[j] < nums1[i]){
             nums1.splice(i,0,nums2[j])
             nums1.pop();
             j++
         }
         i++;
     }
     
     
     let start = m + j
     let end = m + n;
     for(let r = start;r < end; r++,j++){
        nums1[r] = nums2[j]
     }
 };

 let listA = [1,2,3,0,0,0]
 let m = 3
 let listB = [4,5,6]
let n = 3

merge(listA,m, listB,n)

console.log(listA)