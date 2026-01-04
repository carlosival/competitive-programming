function swap(l,i1,i2){
const tmp = l[i1];
l[i1] = l[i2];
l[i2] = tmp;
}

/**
 * @param {number[]} array
 * @param {number} val
 * @return {number}
 */
var removeElement = function(array, val) {
    let i = 0;
    for (const element of nums) {
        if (element !== val) {
            nums[i] = element;
            i++;
        }
    }
    return i;
};

const nums = [0,1,2,2,3,0,4,2]
const nums1 = [3,3]
const val = 2

const res=removeElement(nums1,val);
console.log(res)