// Generating random integer in range [x, y]
// Both values are inclusive
function getRandomInt(min, max) {
    min = Math.ceil(min);
    max = Math.floor(max);
    return Math.floor(Math.random() * (max - min + 1)) + min;
  }

  function getRandomIntArray(min, max, size) {
    let array = [];
    min = Math.ceil(min);
    max = Math.floor(max);
    while(i < size){
        array.push(Math.floor(Math.random() * (max - min + 1)) + min);
        i++;
    }
    return array
  }