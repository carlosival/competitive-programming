/**
 * @param {character[]} chars
 * @return {number}
 */
var compress = function(chars) { 
    let read = 0
    let write = read
    let count = 0;
    let length = 0;
    while( read < chars.length){
        count = 1
        
        while( read < chars.length && chars[read] === chars[read+1]){
          count++;
          read++;
        }
        if(count > 1){
          let strCount = `${chars[read]+count}`
          let i,j
          for(i = write, j = 0; j < strCount.length;i++,j++){
            chars[i]= strCount[j]
          }
          write += strCount.length
          length += strCount.length
        }else{
            chars[write] = chars[read]
            write+=1
            length += 1
        }
        read++;
    }

  return length;
};


const res = compress(["a","a","a","a","a","b"])