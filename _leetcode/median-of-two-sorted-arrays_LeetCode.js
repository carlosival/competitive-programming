/**
 * @param {number[]} nums1
 * @param {number[]} nums2
 * @return {number}
 */
var findMedianSortedArrays = function(nums1, nums2) {

    if(nums1.length + nums2.length === 0) return 0;
    if(nums1.length + nums2.length === 1) return [...nums1,...nums2].pop();
    if(nums1.length + nums2.length === 2) {
        const a = [...nums1,...nums2]
        return (a[0]+a[1])/2
    }
    if(nums1.length + nums2.length === 3) {
        const a = [...nums1,...nums2].sort((a,b) => a-b);;
        return a[1];
    }

    let half = Math.floor((nums1.length + nums2.length)/2);
    let end = half
    
    let ptrnums1 = 0;
    let ptrnums2 = 0;
    let temp = []
    for(let i = 0; i <= end; i++){
        if(nums1[ptrnums1] === undefined){
            temp.push(nums2[ptrnums2])
            ptrnums2++;
        }else if(nums2[ptrnums2] === undefined){
            temp.push(nums1[ptrnums1])
            ptrnums1++;
        }
        else if(nums1[ptrnums1] < nums2[ptrnums2]){
            temp.push(nums1[ptrnums1])
            ptrnums1++;
        }else{
            temp.push(nums2[ptrnums2])
            ptrnums2++;
        }
    }

    if((nums1.length + nums2.length) % 2 === 0){
        return (temp[temp.length-1] + temp[temp.length-2])/2;
    }
     return temp[temp.length-1];
};


const nums1 = [0,0]; 
const nums2 = [0,0]

/* const nums1 = [1,2]; 
const nums2 = [3,4];
 */
const res = findMedianSortedArrays(nums1, nums2);

console.log(res);