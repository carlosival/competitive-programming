/**
 * @param {number[]} nums1
 * @param {number[]} nums2
 * @return {number[][]}
 */
var findDifference = function(nums1, nums2) {
    const setNums1 = new Set(nums1)
    const setNums2 = new Set(nums2)

    nums1.filter(elem => setNums2.has(elem))

    return [nums1.filter(elem => setNums2.has(elem)),nums2.filter(elem => setNums1.has(elem))]
};

const nums1 = [1,2,3]; 
const nums2 = [2,4,6];

const res = findDifference(nums1,nums2)

console.log(res)