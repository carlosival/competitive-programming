

function Kadane(array){

    let global_max = array[0];
    let local_max = array[0]
    for(let i = 1; i < array.length; i++){
        local_max = Math.max(array[i] + local_max, array[i])
      if(local_max > global_max){
            global_max = local_max
      } 
    }

    return global_max
}

const result = Kadane([-2,1,-3,4,-1,2,1,-5,4])
console.log(result)


