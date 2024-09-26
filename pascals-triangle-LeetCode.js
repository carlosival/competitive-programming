/**
 * @param {number} numRows
 * @return {number[][]}
 */
 var generate = function(numRows) {
    
  if(numRows === 1){
    return [[1]];
  }

  if(numRows === 2){
    return [[1],[1,1]];
  }

  let result = [[1],[1,1]];
  let temp = null;
  let prev = null;
  for(i=2; i<= numRows-1; i++){
    temp = [1]
    prev = result[i-1]
    for(let j=1;j < prev.length;j++) {
      temp.push(prev[j] + prev[j-1])
    }

    temp.push(1)
    result.push(temp)
  }

  return result

};

console.log(generate(30))