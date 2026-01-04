/**
 * @param {number[]} nums
 * @return {number}
 */ 
var maximumProduct = function(nums) {
    let firts_min = null;
    let second_min = null;

    let firts_max = null;
    let second_max = null;
    let third_max = null;

    let global_max = null;

    nums.forEach(element => {

        if(element === 0){
            // reset all min and max
            let firts_min = null;
            let second_min = null;

            let firts_max = null;
            let second_max = null;
            let third_max = null;
            // check if 0 > global_max
            if(!global_max || element > global_max ){
                global_max = element;
            }
            
        }


        // Analizing three max
        if(element > firts_max || firts_max === null){
            third_max = second_max;
            second_max = firts_max;
            firts_max = element;
        }else if(element > second_max || second_max === null){
            third_max = second_max;
            second_max = element;
        }else if(element > third_max || third_max === null){
            third_max = element
        }

        // Analizing two min
        if(element < firts_min || firts_min === null){
            second_min = firts_min;
            firts_min = element;
        }else if( element < second_min || second_min === null){
            second_min = element;
        }

        


    }); 

    return Math.max(firts_min * second_min * firts_max, firts_max * second_max * third_max)

};

const nums = [1,2,3];
const nums1 = [-1,-2,-3,-4]

const res = maximumProduct(nums1);

console.log(res);