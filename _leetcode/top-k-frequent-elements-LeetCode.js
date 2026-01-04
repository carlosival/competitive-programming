/**
 * @description BucketSort Method
 * @param {number[]} nums
 * @param {number} k
 * @return {number[]}
 * @Big O(n)
 */


const topKFrequent = function (nums, k) {

    let map = new Map();

    // Counting all ocurrence O(n)
    for (const element of nums) {
        if (map.has(element)) {
            map.set(element, map.get(element) + 1)
        }else{

        map.set(element, 1)
        }
    }

    // Prepare the bucketList O(n)

    const bucklist = new Array(nums.length);

    for (let [key, value] of map) {


        if (!bucklist[value]) {
            bucklist[value] = [key]
        } else {
            bucklist[value].push(key)
        }

    }

    // Find in the bucklist top K Ocurrence O(n)

    const result = []
    let i = bucklist.length - 1

    while (result.length < k && i > -1) {

        let bucket = bucklist[i]
        
        if (bucket) {
            let j = 0;
            while (j < bucket.length && result.length < k) {
                result.push(bucket[j])
                j++;
            }
        }

        i--;
    }

    return result;

};

const nums = [1];
const k = 1;

const result = topKFrequent(nums,k)

console.log(result);